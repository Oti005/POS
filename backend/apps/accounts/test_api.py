from django.core.cache import cache
from rest_framework.test import APIClient, APITestCase

from .models import User

PASSWORD = "Test-pass-123!"


class AuthApiTests(APITestCase):
    def setUp(self):
        cache.clear()   # reset the login limit between tests
        User.objects.create_user("jane@shop.co.ke", PASSWORD, full_name="Jane")

    def sign_in(self, password=PASSWORD):
        return self.client.post(
            "/api/auth/login/",
            {"email": "jane@shop.co.ke", "password": password},
        )

    def test_login_then_logout(self):
        self.assertEqual(self.sign_in().status_code, 200)
        self.assertEqual(self.client.get("/api/auth/me/").data["role"], "CASHIER")
        self.assertEqual(self.client.post("/api/auth/logout/").status_code, 204)
        self.assertEqual(self.client.get("/api/auth/me/").status_code, 403)

    def test_wrong_password_is_rejected(self):
        self.assertEqual(self.sign_in("wrong").status_code, 400)

    def test_login_without_csrf_token_is_blocked(self):
        self.client = APIClient(enforce_csrf_checks=True)
        self.assertEqual(self.sign_in().status_code, 403)

    def test_too_many_attempts_are_blocked(self):
        for _ in range(5):
            self.sign_in("wrong")
        self.assertEqual(self.sign_in("wrong").status_code, 429)