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
