from uuid import uuid4

from django.db import transaction

from accounts.models import CustomerProfile
from common.utils import to_decimal
from payments.exceptions import InsufficientBalanceError
from payments.models import Payment
from payments.validators import validate_payment_amount


@transaction.atomic
def process_wallet_payment(order):
    amount = validate_payment_amount(order.total)
    profile = CustomerProfile.objects.select_for_update().get(user=order.customer)
    if profile.wallet_balance < amount:
        raise InsufficientBalanceError("Insufficient wallet balance.")
    profile.wallet_balance -= amount
    profile.save(update_fields=["wallet_balance"])
    payment = Payment.objects.create(
        order=order,
        customer=order.customer,
        amount=amount,
        status=Payment.STATUS_SUCCESS,
        reference=f"PAY-{uuid4().hex[:12].upper()}",
    )
    return payment


@transaction.atomic
def refund_payment(order):
    payment = getattr(order, "payment", None)
    if not payment or payment.status == Payment.STATUS_REFUNDED:
        return None
    amount = to_decimal(payment.amount)
    profile = CustomerProfile.objects.select_for_update().get(user=order.customer)
    profile.wallet_balance += amount
    profile.save(update_fields=["wallet_balance"])
    payment.status = Payment.STATUS_REFUNDED
    payment.save(update_fields=["status"])
    return payment
