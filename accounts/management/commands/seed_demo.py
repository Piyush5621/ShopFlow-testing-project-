from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from accounts.models import CustomerProfile
from inventory.models import InventoryMovement, Stock
from notifications.models import Notification
from notifications.services import create_notification
from orders.models import Order, OrderItem
from payments.models import Payment
from products.models import Product


class Command(BaseCommand):
    help = "Create safe synthetic ShopFlow demonstration data"

    def handle(self, *args, **options):
        User = get_user_model()

        customers = []
        customer_data = [
            ("alice", "1500.00"),
            ("bob", "50.00"),
            ("carol", "300.00"),
        ]
        for username, balance in customer_data:
            user, _ = User.objects.get_or_create(
                username=username,
                defaults={"email": f"{username}@example.local"},
            )
            if not user.has_usable_password():
                user.set_password("password123")
                user.save(update_fields=["password"])
            CustomerProfile.objects.update_or_create(
                user=user,
                defaults={"wallet_balance": balance},
            )
            customers.append(user)

        product_data = [
            ("Wireless Mouse", "wireless-mouse", "Wireless optical mouse", "29.99", 40),
            ("Mechanical Keyboard", "mechanical-keyboard", "Compact mechanical keyboard", "89.50", 12),
            ("USB-C Hub", "usb-c-hub", "Seven-port USB-C hub", "49.00", 3),
            ("Travel Backpack", "travel-backpack", "Lightweight laptop backpack", "59.95", 0),
        ]
        products = []
        for name, slug, description, price, quantity in product_data:
            product, _ = Product.objects.get_or_create(
                slug=slug,
                defaults={
                    "name": name,
                    "description": description,
                    "price": price,
                    "is_active": True,
                },
            )
            stock, _ = Stock.objects.get_or_create(product=product)
            stock.quantity = quantity
            stock.save(update_fields=["quantity"])
            products.append(product)

        existing_pending = Order.objects.filter(customer=customers[1], status=Order.STATUS_PENDING).exists()
        if not existing_pending:
            pending = Order.objects.create(
                customer=customers[1],
                status=Order.STATUS_PENDING,
                total="29.99",
            )
            OrderItem.objects.create(
                order=pending,
                product=products[0],
                quantity=1,
                unit_price=products[0].price,
            )

        self.stdout.write(self.style.SUCCESS("ShopFlow demo data seeded successfully."))
