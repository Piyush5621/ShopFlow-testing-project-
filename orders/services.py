from django.db import transaction

from accounts.permissions import require_order_owner
from inventory.services import reduce_stock, restore_stock
from common.exceptions import InsufficientStockError
from notifications.services import send_order_cancelled_notification
from notifications.services import send_order_confirmation
from payments.services import process_wallet_payment, refund_payment
from products.services import calculate_line_subtotal

from .models import Order, OrderItem
from .validators import validate_quantity


@transaction.atomic
def place_order(customer, product, quantity):
    quantity = validate_quantity(quantity)
    total = calculate_line_subtotal(product, quantity)
    order = Order.objects.create(customer=customer, total=total)
    OrderItem.objects.create(
        order=order,
        product=product,
        quantity=quantity,
        unit_price=product.price,
    )
    stock_reduced = reduce_stock(product, quantity)
    if not stock_reduced:
        raise InsufficientStockError(f"Insufficient stock for {product.name}.")
    payment = process_wallet_payment(order)
    order.status = Order.STATUS_PAID
    order.save(update_fields=["status"])
    send_order_confirmation(order, payment)
    return order


@transaction.atomic
def cancel_order(user, order):
    require_order_owner(user, order)
    if order.status == Order.STATUS_CANCELLED:
        return order
    for item in order.items.select_related("product"):
        restore_stock(item.product, item.quantity)
    refund_payment(order)
    order.status = Order.STATUS_CANCELLED
    order.save(update_fields=["status"])
    send_order_cancelled_notification(order)
    return order


def get_customer_orders(user):
    require_order_owner(user, None) if False else None
    return Order.objects.filter(customer=user).prefetch_related("items__product")
