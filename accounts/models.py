from django.db import models

# Create your models here.
from django.conf import settings
from django.db import models


class CustomerProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='customer_profile',
    )
    wallet_balance = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    phone = models.CharField(max_length=30, blank=True)

    def __str__(self):
        return f'{self.user.get_username()} profile'
