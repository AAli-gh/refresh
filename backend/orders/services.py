from django.db import transaction
from django.utils import timezone
from rest_framework.exceptions import ValidationError
from catalog.models import Product, ProductVariant
from cart.models import Cart
from .models import Address, Coupon, CouponRedemption, Order, OrderItem


@transaction.atomic
def create_order(*, user, address_id, coupon_code="", customer_note="", idempotency_key=None):
    if idempotency_key:
        existing = Order.objects.filter(user=user, idempotency_key=idempotency_key).first()
        if existing:
            return existing, False
    address = Address.objects.filter(pk=address_id, user=user).first()
    if not address:
        raise ValidationError({"address_id": "آدرس انتخاب‌شده متعلق به شما نیست یا وجود ندارد."})
    cart = Cart.objects.select_for_update().filter(user=user).first()
    if not cart:
        raise ValidationError({"cart": "سبد خرید شما خالی است."})
    cart_items = list(cart.items.select_related("product", "variant").order_by("id"))
    if not cart_items:
        raise ValidationError({"cart": "سبد خرید شما خالی است."})

    subtotal = 0
    lines = []
    for item in cart_items:
        if not item.product.is_active:
            raise ValidationError({"cart": f"کالای {item.product.name} دیگر قابل سفارش نیست."})
        if item.variant_id:
            variant = ProductVariant.objects.select_for_update().filter(pk=item.variant_id, product=item.product, is_active=True).first()
            if not variant:
                raise ValidationError({"cart": "تنوع انتخاب‌شده دیگر موجود نیست."})
            if variant.stock_quantity < item.quantity:
                raise ValidationError({"stock": f"موجودی {item.product.name} ({variant.title}) کافی نیست."})
            unit_price, sku, variant_title = variant.price, variant.sku, variant.title
            lines.append((item, variant, unit_price, sku, variant_title))
        else:
            product = Product.objects.select_for_update().get(pk=item.product_id)
            if product.stock_quantity < item.quantity:
                raise ValidationError({"stock": f"موجودی {product.name} کافی نیست."})
            unit_price, sku, variant_title = product.price, product.sku, ""
            lines.append((item, product, unit_price, sku, variant_title))
        subtotal += unit_price * item.quantity

    coupon = None
    discount = 0
    if coupon_code:
        coupon = Coupon.objects.select_for_update().filter(code__iexact=coupon_code.strip(), is_active=True).first()
        now = timezone.now()
        if not coupon or not (coupon.starts_at <= now <= coupon.expires_at):
            raise ValidationError({"coupon_code": "کد تخفیف معتبر یا فعال نیست."})
        if subtotal < coupon.min_order_amount:
            raise ValidationError({"coupon_code": "مبلغ سفارش به حداقل لازم برای این کد تخفیف نرسیده است."})
        if coupon.usage_limit is not None and coupon.used_count >= coupon.usage_limit:
            raise ValidationError({"coupon_code": "ظرفیت استفاده از این کد تخفیف تکمیل شده است."})
        if CouponRedemption.objects.filter(coupon=coupon, user=user).count() >= coupon.per_user_limit:
            raise ValidationError({"coupon_code": "سقف استفاده شما از این کد تخفیف تکمیل شده است."})
        if coupon.discount_type == Coupon.DiscountType.PERCENT:
            discount = subtotal * coupon.value // 100
            if coupon.max_discount is not None:
                discount = min(discount, coupon.max_discount)
        else:
            discount = coupon.value
        discount = min(discount, subtotal)

    order = Order.objects.create(
        user=user, subtotal=subtotal, discount_amount=discount, shipping_amount=0,
        total=subtotal - discount, coupon=coupon,
        idempotency_key=idempotency_key or None,
        recipient_name=address.recipient_name, phone=address.phone,
        province=address.province, city=address.city, address=address.address,
        postal_code=address.postal_code, customer_note=customer_note,
    )
    for item, stock_object, unit_price, sku, variant_title in lines:
        stock_object.stock_quantity -= item.quantity
        stock_object.save(update_fields=["stock_quantity", "updated_at"] if hasattr(stock_object, "updated_at") else ["stock_quantity"])
        OrderItem.objects.create(
            order=order, product=item.product, variant=item.variant,
            product_name=item.product.name, variant_title=variant_title, sku=sku,
            unit_price=unit_price, quantity=item.quantity, line_total=unit_price * item.quantity,
        )
    if coupon:
        coupon.used_count += 1
        coupon.save(update_fields=["used_count"])
        CouponRedemption.objects.create(coupon=coupon, user=user, order=order, discount_amount=discount)
    cart.items.all().delete()
    return order, True
