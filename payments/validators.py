from decimal import Decimal, InvalidOperation

from .exceptions import InvalidPaymentError


def validate_payment_amount(amount):
    try:
        amount = Decimal(str(amount))
    except (InvalidOperation, TypeError, ValueError):
        raise InvalidPaymentError("Payment amount must be numeric.")
    if amount <= 0:
        raise InvalidPaymentError("Payment amount must be greater than zero.")
    return amount.quantize(Decimal("0.01"))
