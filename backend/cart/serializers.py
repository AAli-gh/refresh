from rest_framework import serializers
from catalog.models import Product, ProductVariant
from catalog.serializers import ProductSerializer, ProductVariantSerializer
from .models import CartItem


class CartItemWriteSerializer(serializers.Serializer):
    product_slug = serializers.SlugField()
    variant_id = serializers.IntegerField(required=False, allow_null=True)
    quantity = serializers.IntegerField(min_value=1, max_value=20, default=1)

    def validate(self, attrs):
        try:
            product = Product.objects.get(slug=attrs["product_slug"], is_active=True)
        except Product.DoesNotExist:
            raise serializers.ValidationError({"product_slug": "این کالا در دسترس نیست."})
        variant_id = attrs.get("variant_id")
        variant = None
        if variant_id is not None:
            try:
                variant = ProductVariant.objects.get(pk=variant_id, product=product, is_active=True)
            except ProductVariant.DoesNotExist:
                raise serializers.ValidationError({"variant_id": "تنوع انتخاب‌شده معتبر نیست."})
        attrs["product"] = product
        attrs["variant"] = variant
        return attrs


class CartItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    variant = ProductVariantSerializer(read_only=True)
    unit_price = serializers.SerializerMethodField()
    line_total = serializers.SerializerMethodField()

    class Meta:
        model = CartItem
        fields = ["id", "product", "variant", "quantity", "unit_price", "line_total", "created_at"]

    def get_unit_price(self, obj):
        return obj.variant.price if obj.variant_id else obj.product.price

    def get_line_total(self, obj):
        return self.get_unit_price(obj) * obj.quantity
