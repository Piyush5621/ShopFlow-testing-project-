from django.db import models

# Create your models here.
from django.db import models

from products.models import Product


class Stock(models.Model):
    product = models.OneToOneField(Product, on_delete=models.CASCADE, related_name="stock")
    quantity = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.product.name}: {self.quantity}"


class InventoryMovement(models.Model):
    IN = "in"
    OUT = "out"
    ADJUSTMENT = "adjustment"
    KIND_CHOICES = [
        (IN, "In"),
        (OUT, "Out"),
        (ADJUSTMENT, "Adjustment"),
    ]
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="movements")
    kind = models.CharField(max_length=12, choices=KIND_CHOICES)
    quantity = models.PositiveIntegerField()
    reason = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
