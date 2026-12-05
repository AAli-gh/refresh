from django.urls import reverse
from rest_framework.test import APITestCase
from catalog.models import Brand, Category, Product

class CatalogApiTests(APITestCase):
    def setUp(self):
        category = Category.objects.create(name="موبایل", slug="mobile")
        brand = Brand.objects.create(name="آزمایشی", slug="sample")
        Product.objects.create(
            category=category, brand=brand, name="گوشی آزمایشی",
            slug="sample-phone", sku="SAMPLE-001", price=125000000,
            stock_quantity=3,
        )

    def test_product_list_exposes_active_products(self):
        response = self.client.get(reverse("product-list"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["results"][0]["slug"], "sample-phone")

    def test_product_detail_uses_slug(self):
        response = self.client.get(reverse("product-detail", kwargs={"slug": "sample-phone"}))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["price_toman"], 12500000)

class RepairApiTests(APITestCase):
    def test_create_and_track_repair_request(self):
        payload = {
            "customer_name": "مشتری آزمایشی",
            "phone": "09120000000",
            "device_type": "موبایل",
            "device_brand": "نمونه",
            "device_model": "مدل آزمایشی",
            "problem_description": "روشن نمی‌شود",
        }
        created = self.client.post("/api/v1/repairs/requests/", payload, format="json")
        self.assertEqual(created.status_code, 201)
        code = created.data["tracking_code"]
        tracked = self.client.get(f"/api/v1/repairs/track/{code}/")
        self.assertEqual(tracked.status_code, 200)
        self.assertEqual(tracked.data["status"], "requested")


class ProductEnhancementApiTests(APITestCase):
    def setUp(self):
        from catalog.models import ProductImage, ProductVariant, StoreBanner
        category = Category.objects.create(name="لپ‌تاپ", slug="laptop")
        self.product = Product.objects.create(
            category=category, name="لپ‌تاپ تست", slug="test-laptop",
            sku="LAP-TEST-1", price=500000000, stock_quantity=4,
            specifications={"ram": "16GB", "storage": "512GB"},
        )
        self.variant = ProductVariant.objects.create(
            product=self.product, title="رم ۳۲ گیگ", sku="LAP-TEST-32",
            price=550000000, stock_quantity=2,
        )
        ProductImage.objects.create(product=self.product, image_url="https://example.com/laptop.jpg")
        StoreBanner.objects.create(title="پیشنهاد ویژه", image_url="https://example.com/banner.jpg")

    def test_product_detail_includes_variants_and_gallery(self):
        response = self.client.get(f"/api/v1/products/{self.product.slug}/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["variants"][0]["sku"], self.variant.sku)
        self.assertEqual(response.data["gallery"][0]["image_url"], "https://example.com/laptop.jpg")

    def test_only_active_banners_are_public(self):
        response = self.client.get("/api/v1/banners/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["results"][0]["title"], "پیشنهاد ویژه")


class CompareApiTests(APITestCase):
    def setUp(self):
        category = Category.objects.create(name="قطعات", slug="parts")
        self.one = Product.objects.create(category=category, name="رم یک", slug="ram-one", sku="RAM-001", price=1000)
        self.two = Product.objects.create(category=category, name="رم دو", slug="ram-two", sku="RAM-002", price=2000)

    def test_compare_add_and_remove(self):
        added = self.client.post("/api/v1/compare/", {"slug": self.one.slug}, format="json")
        self.assertEqual(added.status_code, 200)
        listed = self.client.get("/api/v1/compare/")
        self.assertEqual(listed.data["count"], 1)
        self.assertEqual(listed.data["products"][0]["slug"], self.one.slug)

        removed = self.client.post("/api/v1/compare/", {"slug": self.one.slug}, format="json")
        self.assertFalse(removed.data["added"])
        self.assertEqual(self.client.get("/api/v1/compare/").data["count"], 0)

    def test_compare_limit_is_enforced(self):
        for index in range(4):
            product = Product.objects.create(
                category=self.one.category, name=f"کالای {index}", slug=f"item-{index}",
                sku=f"ITEM-{index}", price=1000,
            )
            response = self.client.post("/api/v1/compare/", {"slug": product.slug}, format="json")
            self.assertEqual(response.status_code, 200)
        response = self.client.post("/api/v1/compare/", {"slug": self.one.slug}, format="json")
        self.assertEqual(response.status_code, 400)
