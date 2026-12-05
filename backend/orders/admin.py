from django.contrib import admin
from .models import Address, Coupon, CouponRedemption, Order, OrderItem


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ("user", "title", "recipient_name", "city", "is_default")
    search_fields = ("user__phone", "recipient_name", "phone", "postal_code")


@admin.register(Coupon)
class CouponAdmin(admin.ModelAdmin):
    list_display = ("code", "discount_type", "value", "used_count", "usage_limit", "is_active", "starts_at", "expires_at")
    list_filter = ("discount_type", "is_active")
    search_fields = ("code",)
    readonly_fields = ("used_count",)


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    can_delete = False
    readonly_fields = ("product", "variant", "product_name", "variant_title", "sku", "unit_price", "quantity", "line_total")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("number", "user", "status", "total", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("number", "user__phone", "recipient_name", "phone")
    readonly_fields = ("number", "user", "subtotal", "discount_amount", "shipping_amount", "total", "coupon", "idempotency_key", "recipient_name", "phone", "province", "city", "address", "postal_code", "customer_note", "created_at", "updated_at")
    inlines = [OrderItemInline]


@admin.register(CouponRedemption)
class CouponRedemptionAdmin(admin.ModelAdmin):
    list_display = ("coupon", "user", "order", "discount_amount", "created_at")
    search_fields = ("coupon__code", "user__phone", "order__number")
    readonly_fields = ("coupon", "user", "order", "discount_amount", "created_at")
