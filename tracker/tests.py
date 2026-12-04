from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AuthenticationTests(TestCase):
    def test_signup_page_loads(self):
        response = self.client.get(reverse("signup"))
        self.assertEqual(response.status_code, 200)

    def test_signup_creates_user(self):
        response = self.client.post(
            reverse("signup"),
            {
                "name": "Test User",
                "email": "test@example.com",
                "password": "StrongPass123!",
                "confirm_password": "StrongPass123!",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(User.objects.filter(username="test@example.com").exists())

    def test_signup_rejects_mismatched_passwords(self):
        response = self.client.post(
            reverse("signup"),
            {
                "name": "Test User",
                "email": "test@example.com",
                "password": "StrongPass123!",
                "confirm_password": "DifferentPass123!",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username="test@example.com").exists())

    def test_login_page_loads(self):
        response = self.client.get(reverse("login"))
        self.assertEqual(response.status_code, 200)


class CalculatorTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="sam@example.com",
            email="sam@example.com",
            password="StrongPass123!",
        )
        self.client.force_login(self.user)

    def test_individual_calculator_page_loads(self):
        response = self.client.get(reverse("individual"))
        self.assertEqual(response.status_code, 200)

    def test_individual_calculator_returns_emission(self):
        response = self.client.post(
            reverse("individual"),
            {
                "electricity": "100",
                "petrol": "10",
                "lpg": "5",
                "waste": "3",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("monthly_emission", response.context)
        self.assertIn("yearly_emission", response.context)

    def test_individual_calculator_rejects_negative_values(self):
        response = self.client.post(
            reverse("individual"),
            {
                "electricity": "-1",
                "petrol": "10",
                "lpg": "5",
                "waste": "3",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("error", response.context)
