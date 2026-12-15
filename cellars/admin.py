
from django.contrib import admin
from .models import Cellar, CollectionItem


@admin.register(Cellar)
class CellarAdmin(admin.ModelAdmin):
    list_display = ("name", "owner", "created_at")
    search_fields = ("name", "owner__username")
    list_filter = ("created_at",)


@admin.register(CollectionItem)
class CollectionItemAdmin(admin.ModelAdmin):
    list_display = ("beverage", "cellar", "quantity", "added_at")
    search_fields = (
        "beverage__name",
        "cellar__name",
        "cellar__owner__username",
    )
    list_filter = ("added_at",)
