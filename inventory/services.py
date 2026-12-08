from django.db import transaction

from common.exceptions import InsufficientStockError
from inventory.models import InventoryMovement, Stock
from inventory.validators import validate_quantity


@transaction.atomic
def reduce_stock(product, quantity, reason="order checkout"):
    quantity = validate_quantity(quantity)
    stock = Stock.objects.select_for_update().get(product=product)
    if stock.quantity < quantity:
        return False
    stock.quantity -= quantity
    stock.save(update_fields=["quantity"])
    InventoryMovement.objects.create(
        product=product,
        kind=InventoryMovement.OUT,
        quantity=quantity,
        reason=reason,
    )
    return True


@transaction.atomic
def restore_stock(product, quantity, reason="order cancelled"):
    quantity = validate_quantity(quantity)
    stock = Stock.objects.select_for_update().get(product=product)
    stock.quantity += quantity
    stock.save(update_fields=["quantity"])
    InventoryMovement.objects.create(
        product=product,
        kind=InventoryMovement.IN,
        quantity=quantity,
        reason=reason,
    )
