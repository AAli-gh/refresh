from rest_framework import serializers
from .models import Brand, Category, Product, ProductImage, ProductVariant, StoreBanner


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "slug", "description"]


class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = ["id", "name", "slug", "logo_url"]


class ProductVariantSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductVariant
        fields = ["id", "title", "sku", "price", "compare_at_price", "stock_quantity", "image_url"]


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ["id", "image_url", "alt_text", "sort_order"]


class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    brand = BrandSerializer(read_only=True)
    price_toman = serializers.SerializerMethodField()
    variants = ProductVariantSerializer(many=True, read_only=True)
    gallery = ProductImageSerializer(many=True, read_only=True)

    class Meta:
        model = Product
        fields = [
            "id", "name", "slug", "sku", "short_description", "description",
            "price", "price_toman", "compare_at_price", "stock_quantity",
            "condition", "image_url", "gallery", "variants", "specifications",
            "category", "brand", "is_featured", "created_at",
        ]

    def get_price_toman(self, obj):
        return obj.price // 10


class StoreBannerSerializer(serializers.ModelSerializer):
    class Meta:
        model = StoreBanner
        fields = ["id", "title", "subtitle", "image_url", "target_url", "position"]
