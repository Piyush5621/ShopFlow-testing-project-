from common.exceptions import ValidationError


def validate_quantity(quantity):
    try:
        quantity = int(quantity)
    except (TypeError, ValueError):
        raise ValidationError("Quantity must be a whole number.")
    if quantity <= 0:
        raise ValidationError("Quantity must be greater than zero.")
    return quantity
