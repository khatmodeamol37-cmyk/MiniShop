
from django.contrib import admin
from .models import Product, StoreUser, Order, OrderItem


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "price", "stock")
    search_fields = ("name",)
    list_filter = ("stock",)
    ordering = ("id",)


@admin.register(StoreUser)
class StoreUserAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "email")
    search_fields = ("name", "email")
    ordering = ("id",)
    exclude = ("password",)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "id", "user", "total_amount", "status", "created_at"
    )
    search_fields = ("id", "user__email")
    list_filter = ("status",)
    ordering = ("-created_at",)
    readonly_fields = ("user", "total_amount", "status", "created_at")


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ("id", "order", "product", "quantity", "price")
    search_fields = ("order__id", "product__name")
    readonly_fields = ("order", "product", "quantity", "price")
