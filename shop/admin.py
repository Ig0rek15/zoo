from django.contrib import admin

from .models import CartItem, Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "category", "price", "stock_quantity", "available")
    list_filter = ("available", "category")
    search_fields = ("name", "description")
    list_editable = ("price", "stock_quantity", "available")


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "product", "quantity", "updated_at")
    list_filter = ("updated_at",)
    search_fields = ("user__username", "product__name")
