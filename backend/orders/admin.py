from django.contrib import admin, messages
from .models import Address, Coupon, CouponRedemption, Order, OrderItem
from .services import cancel_pending_order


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
    actions = [
        "mark_paid", "mark_processing", "mark_ready_to_ship",
        "mark_shipped", "mark_delivered", "cancel_and_restore_stock",
    ]

    def _move_status(self, request, queryset, expected, target, label):
        changed = 0
        for order in queryset:
            if order.status != expected:
                continue
            order.status = target
            order.save(update_fields=["status", "updated_at"])
            changed += 1
        if changed:
            self.message_user(request, f"وضعیت {changed} سفارش به «{label}» تغییر کرد.")
        else:
            self.message_user(request, "هیچ سفارشی در وضعیت مناسب برای این عملیات انتخاب نشده بود.", level=messages.WARNING)

    @admin.action(description="تأیید پرداخت (ثبت دستی پس از بررسی تراکنش)")
    def mark_paid(self, request, queryset):
        self._move_status(request, queryset, Order.Status.PENDING_PAYMENT, Order.Status.PAID, "پرداخت‌شده")

    @admin.action(description="شروع آماده‌سازی سفارش")
    def mark_processing(self, request, queryset):
        self._move_status(request, queryset, Order.Status.PAID, Order.Status.PROCESSING, "در حال آماده‌سازی")

    @admin.action(description="آماده ارسال")
    def mark_ready_to_ship(self, request, queryset):
        self._move_status(request, queryset, Order.Status.PROCESSING, Order.Status.READY_TO_SHIP, "آماده ارسال")

    @admin.action(description="ثبت ارسال سفارش")
    def mark_shipped(self, request, queryset):
        self._move_status(request, queryset, Order.Status.READY_TO_SHIP, Order.Status.SHIPPED, "ارسال‌شده")

    @admin.action(description="ثبت تحویل سفارش")
    def mark_delivered(self, request, queryset):
        self._move_status(request, queryset, Order.Status.SHIPPED, Order.Status.DELIVERED, "تحویل‌شده")

    @admin.action(description="لغو سفارش‌های در انتظار پرداخت و بازگرداندن موجودی")
    def cancel_and_restore_stock(self, request, queryset):
        cancelled = 0
        for order in queryset:
            try:
                cancel_pending_order(order.pk)
                cancelled += 1
            except Exception:
                self.message_user(request, f"لغو سفارش {order.number} انجام نشد؛ وضعیت آن را بررسی کنید.", level=messages.ERROR)
        if cancelled:
            self.message_user(request, f"{cancelled} سفارش لغو و موجودی آن‌ها بازگردانده شد.")

    list_display = ("number", "user", "status", "total", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("number", "user__phone", "recipient_name", "phone")
    readonly_fields = ("number", "user", "status", "subtotal", "discount_amount", "shipping_amount", "total", "coupon", "idempotency_key", "recipient_name", "phone", "province", "city", "address", "postal_code", "customer_note", "created_at", "updated_at")
    inlines = [OrderItemInline]


@admin.register(CouponRedemption)
class CouponRedemptionAdmin(admin.ModelAdmin):
    list_display = ("coupon", "user", "order", "discount_amount", "created_at")
    search_fields = ("coupon__code", "user__phone", "order__number")
    readonly_fields = ("coupon", "user", "order", "discount_amount", "created_at")
