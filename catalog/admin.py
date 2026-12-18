
from django.contrib import admin

from .models import Beverage, Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Beverage)
class BeverageAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "liquor_type",
        "price",
        "country",
        "in_stock",
    )
    list_filter = ("liquor_type", "country", "in_stock")
    search_fields = ("name", "saq_code", "producer")
