from django.db.models import Sum

from inventory.models import Stock
from orders.models import Order, OrderItem


def total_order_count():
    return Order.objects.count()


def calculate_revenue():
    paid_orders = Order.objects.filter(status=Order.STATUS_PAID)
    return paid_orders.aggregate(
        total=Sum("total")
    )["total"] or 0


def pending_order_count():
    return Order.objects.filter(status=Order.STATUS_PENDING).count()


def list_product_sales():
    return (
        OrderItem.objects.select_related("order", "product")
        .values("product__name")
        .annotate(quantity=Sum("quantity"), revenue=Sum("unit_price"))
        .order_by("-quantity")
    )


def list_low_stock_products():
    return Stock.objects.select_related("product").filter(quantity__lte=5)
