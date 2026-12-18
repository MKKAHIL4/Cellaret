
from django.conf import settings
from django.db import models


class Cellar(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="cellars",
    )
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]
        unique_together = ("owner", "name")

    def __str__(self):
        return f"{self.name} ({self.owner.username})"


class CollectionItem(models.Model):
    cellar = models.ForeignKey(
        Cellar,
        on_delete=models.CASCADE,
        related_name="items",
    )
    beverage = models.ForeignKey(
        "catalog.Beverage",
        on_delete=models.PROTECT,
        related_name="collection_items",
    )
    quantity = models.PositiveIntegerField(default=1)
    personal_notes = models.TextField(blank=True)
    added_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["beverage__name"]

    def __str__(self):
        return f"{self.beverage.name} - {self.quantity} bottle(s)"
