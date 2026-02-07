from django.contrib import admin
from .models import Category, Product, ProductImage, Price, Inventory


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1


class PriceInline(admin.StackedInline):
    model = Price
    extra = 0


class InventoryInline(admin.StackedInline):
    model = Inventory
    extra = 0


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category')
    search_fields = ('name',)
    list_filter = ('category',)
    inlines = [ProductImageInline, PriceInline, InventoryInline]
