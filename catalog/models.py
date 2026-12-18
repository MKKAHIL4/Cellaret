
from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name

class Beverage(models.Model):
    class LiquorType(models.TextChoices):
        WHISKY = "WHISKY", "Whisky"
        VODKA = "VODKA", "Vodka"
        WINE = "WINE", "Wine"
        GIN = "GIN", "Gin"
        RUM = "RUM", "Rum"
        TEQUILA = "TEQUILA", "Tequila"
        BRANDY = "BRANDY", "Brandy"
        BEER = "BEER", "Beer"
        OTHER = "OTHER", "Other"

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="beverages",
    )

    saq_code = models.CharField(
        max_length=50,
        unique=True,
        null=True,
        blank=True,
    )

    name = models.CharField(max_length=255)
    liquor_type = models.CharField(
        max_length=20,
        choices=LiquorType.choices,
        default=LiquorType.OTHER,
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
    )
    currency = models.CharField(max_length=3, default="CAD")

    alcohol_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
    )

    volume_ml = models.PositiveIntegerField(null=True, blank=True)

    country = models.CharField(max_length=100, blank=True)
    region = models.CharField(max_length=150, blank=True)
    producer = models.CharField(max_length=255, blank=True)

    color = models.CharField(max_length=100, blank=True)
    taste_profile = models.TextField(blank=True)
    description = models.TextField(blank=True)

    image_url = models.URLField(max_length=1000, blank=True)
    product_url = models.URLField(max_length=1000, blank=True)

    in_stock = models.BooleanField(default=False)

    source = models.CharField(max_length=50, default="SAQ")
    last_synced_at = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name
