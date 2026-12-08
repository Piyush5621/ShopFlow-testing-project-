from django.contrib.auth import get_user_model
from django.db import transaction

from .models import CustomerProfile


@transaction.atomic
def create_customer(username, email="", wallet_balance="0", password="password123"):
    User = get_user_model()
    user = User.objects.create_user(username=username, email=email, password=password)
    CustomerProfile.objects.create(user=user, wallet_balance=wallet_balance)
    return user


def get_wallet_balance(user):
    profile, _ = CustomerProfile.objects.get_or_create(
        user=user,
        defaults={"wallet_balance": "0.00"},
    )
    return profile.wallet_balance
