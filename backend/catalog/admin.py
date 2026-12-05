from django.contrib import admin
from .models import Brand, Category, Product, ProductImage, ProductVariant, StoreBanner


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "is_active", "sort_order")
    list_filter = ("is_active",)
    search_fields = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


class ProductVariantInline(admin.TabularInline):
    model = ProductVariant
    extra = 0


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 0


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "sku", "category", "price", "stock_quantity", "is_active")
    list_filter = ("is_active", "category", "condition", "brand")
    search_fields = ("name", "sku")
    autocomplete_fields = ("category", "brand")
    inlines = [ProductVariantInline, ProductImageInline]


@admin.register(StoreBanner)
class StoreBannerAdmin(admin.ModelAdmin):
    list_display = ("title", "position", "sort_order", "is_active")
    list_filter = ("position", "is_active")
