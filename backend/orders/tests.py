from datetime import timedelta
from django.contrib.auth import get_user_model
from django.utils import timezone
from rest_framework.test import APITestCase
from catalog.models import Category, Product, ProductVariant
from cart.models import Cart, CartItem
from orders.models import Address, Coupon, Order, OrderItem


class CheckoutApiTests(APITestCase):
    def setUp(self):
        User = get_user_model()
        self.user = User.objects.create_user(
            username="09120001122", phone="09120001122", password="StrongPass!2026"
        )
        self.other_user = User.objects.create_user(
            username="09120001123", phone="09120001123", password="StrongPass!2026"
        )
        category = Category.objects.create(name="موبایل", slug="mobile")
        self.product = Product.objects.create(
            category=category, name="گوشی آزمایشی", slug="test-phone",
            sku="PHONE-001", price=10000000, stock_quantity=5,
        )
        self.address = Address.objects.create(
            user=self.user, recipient_name="مشتری تست", phone=self.user.phone,
            province="تهران", city="تهران", address="خیابان نمونه، پلاک ۱",
            postal_code="1234567890", is_default=True,
        )
        self.client.force_authenticate(self.user)

    def add_to_cart(self, quantity=1, variant_id=None):
        payload = {"product_slug": self.product.slug, "quantity": quantity}
        if variant_id is not None:
            payload["variant_id"] = variant_id
        return self.client.post("/api/v1/cart/", payload, format="json")

    def test_cart_is_persistent_and_user_scoped(self):
        response = self.add_to_cart(quantity=2)
        self.assertEqual(response.status_code, 201)
        cart_response = self.client.get("/api/v1/cart/")
        self.assertEqual(cart_response.data["items_count"], 2)
        self.assertEqual(cart_response.data["subtotal"], 20000000)

        self.client.force_authenticate(self.other_user)
        other_cart = self.client.get("/api/v1/cart/")
        self.assertEqual(other_cart.data["items_count"], 0)

    def test_checkout_uses_server_price_and_decrements_stock(self):
        self.add_to_cart(quantity=2)
        response = self.client.post(
            "/api/v1/orders/checkout/",
            {"address_id": self.address.pk, "idempotency_key": "checkout-test-001"},
            format="json",
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["subtotal"], 20000000)
        self.assertEqual(response.data["total"], 20000000)
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock_quantity, 3)
        self.assertEqual(OrderItem.objects.filter(order__number=response.data["number"]).count(), 1)
        self.assertEqual(self.client.get("/api/v1/cart/").data["items_count"], 0)

    def test_checkout_is_idempotent(self):
        self.add_to_cart()
        payload = {"address_id": self.address.pk, "idempotency_key": "same-request-001"}
        first = self.client.post("/api/v1/orders/checkout/", payload, format="json")
        second = self.client.post("/api/v1/orders/checkout/", payload, format="json")
        self.assertEqual(first.status_code, 201)
        self.assertEqual(second.status_code, 200)
        self.assertEqual(first.data["number"], second.data["number"])
        self.assertEqual(Order.objects.filter(user=self.user).count(), 1)
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock_quantity, 4)

    def test_checkout_rejects_another_users_address(self):
        foreign_address = Address.objects.create(
            user=self.other_user, recipient_name="کاربر دیگر", phone=self.other_user.phone,
            province="البرز", city="کرج", address="آدرس دیگر",
            postal_code="9876543210",
        )
        self.add_to_cart()
        response = self.client.post(
            "/api/v1/orders/checkout/", {"address_id": foreign_address.pk}, format="json"
        )
        self.assertEqual(response.status_code, 400)
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock_quantity, 5)

    def test_coupon_discount_is_calculated_on_server(self):
        self.add_to_cart(quantity=2)
        now = timezone.now()
        coupon = Coupon.objects.create(
            code="SAVE10", discount_type=Coupon.DiscountType.PERCENT, value=10,
            starts_at=now - timedelta(days=1), expires_at=now + timedelta(days=1),
            usage_limit=5, per_user_limit=1,
        )
        response = self.client.post(
            "/api/v1/orders/checkout/",
            {"address_id": self.address.pk, "coupon_code": "save10"},
            format="json",
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["discount_amount"], 2000000)
        self.assertEqual(response.data["total"], 18000000)
        coupon.refresh_from_db()
        self.assertEqual(coupon.used_count, 1)

    def test_insufficient_stock_does_not_create_order_or_empty_cart(self):
        self.add_to_cart(quantity=6)
        response = self.client.post(
            "/api/v1/orders/checkout/", {"address_id": self.address.pk}, format="json"
        )
        self.assertEqual(response.status_code, 400)
        self.assertEqual(Order.objects.filter(user=self.user).count(), 0)
        self.assertEqual(self.client.get("/api/v1/cart/").data["items_count"], 6)

    def test_variant_price_and_stock_are_used_at_checkout(self):
        variant = ProductVariant.objects.create(
            product=self.product, title="حافظه ۲۵۶", sku="PHONE-256",
            price=12000000, stock_quantity=2,
        )
        self.add_to_cart(quantity=1, variant_id=variant.pk)
        response = self.client.post(
            "/api/v1/orders/checkout/", {"address_id": self.address.pk}, format="json"
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["subtotal"], 12000000)
        variant.refresh_from_db()
        self.assertEqual(variant.stock_quantity, 1)


class AddressAndOrderHistoryApiTests(APITestCase):
    def setUp(self):
        User = get_user_model()
        self.user = User.objects.create_user(
            username="09127778899", phone="09127778899", password="StrongPass!2026"
        )
        self.client.force_authenticate(self.user)

    def test_customer_can_manage_own_addresses(self):
        response = self.client.post("/api/v1/orders/addresses/", {
            "title": "خانه", "recipient_name": "مشتری", "phone": self.user.phone,
            "province": "فارس", "city": "شیراز", "address": "خیابان نمونه",
            "postal_code": "1111111111", "is_default": True,
        }, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(self.client.get("/api/v1/orders/addresses/").data["results"][0]["city"], "شیراز")

    def test_order_history_requires_authentication(self):
        self.client.force_authenticate(user=None)
        response = self.client.get("/api/v1/orders/")
        self.assertIn(response.status_code, (401, 403))
