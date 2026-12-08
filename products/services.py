from decimal import Decimal

from .models import Product


def list_active_products():
    return Product.objects.filter(is_active=True)


def get_product_or_raise(product_id):
    return Product.objects.get(pk=product_id, is_active=True)


def calculate_line_subtotal(product, quantity):
    return Decimal(product.price) * Decimal(quantity)
