from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase

User = get_user_model()

class AccountApiTests(APITestCase):
    def test_customer_can_register_with_phone(self):
        response = self.client.post("/api/v1/auth/register/", {
            "phone": "09120000000",
            "password": "StrongPass!2026",
            "password_confirm": "StrongPass!2026",
            "first_name": "کاربر",
            "last_name": "آزمایشی",
        }, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertTrue(User.objects.filter(phone="09120000000", role="customer").exists())

    def test_user_can_login_with_phone_and_get_profile(self):
        User.objects.create_user(username="09121111111", phone="09121111111", password="StrongPass!2026")
        response = self.client.post("/api/v1/auth/token/", {
            "phone": "09121111111",
            "password": "StrongPass!2026",
        }, format="json")
        self.assertEqual(response.status_code, 200)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {response.data['access']}")
        profile = self.client.get("/api/v1/auth/me/")
        self.assertEqual(profile.status_code, 200)
        self.assertEqual(profile.data["phone"], "09121111111")
