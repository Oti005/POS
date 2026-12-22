from django.test import TestCase

from .models import User


class UserModelTests(TestCase):
    def make_user(self, email="Jane@Shop.co.ke", **extra):
        return User.objects.create_user(
            email=email, password="Test-pass-123!", full_name="Jane", **extra
        )

    def test_new_user_is_a_cashier_without_admin_access(self):
        user = self.make_user()
        self.assertEqual(user.role, User.Role.CASHIER)
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)

    def test_email_is_saved_in_lowercase(self):
        self.assertEqual(self.make_user().email, "jane@shop.co.ke")

    def test_password_is_not_stored_as_plain_text(self):
        user = self.make_user()
        self.assertNotEqual(user.password, "Test-pass-123!")
        self.assertTrue(user.check_password("Test-pass-123!"))

    def test_superuser_is_an_owner(self):
        boss = User.objects.create_superuser(
            email="boss@shop.co.ke", password="Test-pass-123!", full_name="Boss"
        )
        self.assertEqual(boss.role, User.Role.OWNER)
        self.assertTrue(boss.is_staff)

    def test_email_is_required(self):
        with self.assertRaises(ValueError):
            self.make_user(email="")