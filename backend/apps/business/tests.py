from rest_framework.test import APITestCase

from apps.accounts.models import User

from .models import BusinessProfile

DATA = {"name": "Test Gas", "phone": "0700000000"}


class BusinessApiTests(APITestCase):
    def sign_in_as(self, role):
        user = User.objects.create_user(
            f"{role}@shop.co.ke", "Test-pass-123!", full_name=role, role=role
        )
        self.client.force_authenticate(user)

    def test_owner_can_create_and_update(self):
        self.sign_in_as("OWNER")
        self.assertEqual(self.client.put("/api/business/", DATA).status_code, 201)
        self.assertEqual(self.client.put("/api/business/", DATA).status_code, 200)
        self.assertEqual(BusinessProfile.objects.count(), 1)

    def test_manager_can_view_but_not_edit(self):
        BusinessProfile.objects.create(**DATA)
        self.sign_in_as("MANAGER")
        self.assertEqual(self.client.get("/api/business/").status_code, 200)
        self.assertEqual(self.client.put("/api/business/", DATA).status_code, 403)

    def test_cashier_is_blocked(self):
        self.sign_in_as("CASHIER")
        self.assertEqual(self.client.get("/api/business/").status_code, 403)

    def test_signed_out_user_is_blocked(self):
        self.assertEqual(self.client.get("/api/business/").status_code, 403)