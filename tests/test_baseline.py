from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase

from accounts.models import CustomerProfile
from common.exceptions import InsufficientStockError
from inventory.models import Stock
from inventory.services import reduce_stock, restore_stock
from notifications.models import Notification
from orders.models import Order
from orders.services import place_order
from payments.exceptions import InsufficientBalanceError
from payments.models import Payment
from products.models import Product


class ShopFlowBaselineTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.customer = User.objects.create_user(
            username="buyer",
            password="password123",
            email="buyer@example.local",
        )
        CustomerProfile.objects.create(
            user=self.customer,
            wallet_balance=Decimal("500.00"),
        )
        self.product = Product.objects.create(
            name="Test Product",
            slug="test-product",
            description="Test item",
            price=Decimal("25.00"),
        )
        Stock.objects.create(product=self.product, quantity=10)

    def test_inventory_reduction_and_restoration(self):
        reduce_stock(self.product, 3)
        self.assertEqual(Stock.objects.get(product=self.product).quantity, 7)
        restore_stock(self.product, 3)
        self.assertEqual(Stock.objects.get(product=self.product).quantity, 10)

    def test_insufficient_stock_is_rejected(self):
        reduced = reduce_stock(self.product, 11)
        self.assertFalse(reduced)
        self.assertEqual(Stock.objects.get(product=self.product).quantity, 10)

    def test_successful_checkout_creates_paid_order_and_notification(self):
        order = place_order(self.customer, self.product, 2)
        self.assertEqual(order.status, Order.STATUS_PAID)
        self.assertEqual(order.total, Decimal("50.00"))
        self.assertTrue(Payment.objects.filter(order=order, status=Payment.STATUS_SUCCESS).exists())
        self.assertTrue(Notification.objects.filter(recipient=self.customer).exists())

    def test_insufficient_wallet_balance_rolls_back_inventory(self):
        profile = CustomerProfile.objects.get(user=self.customer)
        profile.wallet_balance = Decimal("10.00")
        profile.save(update_fields=["wallet_balance"])

        with self.assertRaises(InsufficientBalanceError):
            place_order(self.customer, self.product, 2)

        self.assertEqual(Stock.objects.get(product=self.product).quantity, 10)
        self.assertEqual(Order.objects.filter(customer=self.customer).count(), 0)
        self.assertEqual(Payment.objects.filter(customer=self.customer).count(), 0)
