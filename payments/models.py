from django.db import models

# Create your models here.
from django.conf import settings
from django.db import models

from orders.models import Order


class Payment(models.Model):
    STATUS_SUCCESS = "success"
    STATUS_REFUNDED = "refunded"
    STATUS_FAILED = "failed"
    STATUS_CHOICES = [
        (STATUS_SUCCESS, "Success"),
        (STATUS_REFUNDED, "Refunded"),
        (STATUS_FAILED, "Failed"),
    ]
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name="payment")
    customer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES)
    reference = models.CharField(max_length=80, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
