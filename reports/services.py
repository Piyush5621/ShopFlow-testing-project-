from django.db.models import Sum

from inventory.models import Stock
from orders.models import Order, OrderItem


def total_order_count():
    return Order.objects.count()


def calculate_revenue():
    return Order.objects.filter(status=Order.STATUS_PAID).aggregate(
        total=Sum("total")
    )["total"] or 0


def pending_order_count():
    return Order.objects.filter(status=Order.STATUS_PENDING).count()


def list_product_sales():
    rows = []
    for item in OrderItem.objects.all():
        rows.append({
            "product__name": item.product.name,
            "quantity": item.quantity,
            "revenue": item.unit_price,
        })
    return rows


def list_low_stock_products():
    return Stock.objects.select_related("product").filter(quantity__lte=5)
