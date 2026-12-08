from django.test import TestCase

# Create your tests here.
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import ContactMessage, UserProfile

User = get_user_model()


class RegistrationAndLoginTests(TestCase):
    def registration_data(self, **overrides):
        data = {
            "name": "Test Customer",
            "email": "customer@example.com",
            "contact": "+91 9876543210",
            "gender": "Other",
            "password": "Furniture!Safe2026",
            "confirm_password": "Furniture!Safe2026",
        }
        data.update(overrides)
        return data

    def test_signup_creates_hashed_account_and_profile(self):
        response = self.client.post(reverse("signup"), self.registration_data())

        self.assertRedirects(response, reverse("login"))
        user = User.objects.get(email="customer@example.com")
        self.assertTrue(user.check_password("Furniture!Safe2026"))
        self.assertNotEqual(user.password, "Furniture!Safe2026")
        self.assertEqual(user.profile.contact, "+91 9876543210")

    def test_duplicate_email_is_rejected(self):
        User.objects.create_user(
            username="customer@example.com",
            email="customer@example.com",
            password="Existing!Password2026",
        )
        response = self.client.post(reverse("signup"), self.registration_data())

        self.assertEqual(response.status_code, 200)
        self.assertEqual(User.objects.filter(email__iexact="customer@example.com").count(), 1)

    def test_user_can_login_with_email(self):
        User.objects.create_user(
            username="customer@example.com",
            email="customer@example.com",
            password="Furniture!Safe2026",
        )
        response = self.client.post(
            reverse("login"),
            {"email": "CUSTOMER@example.com", "password": "Furniture!Safe2026"},
        )

        self.assertRedirects(response, reverse("mainpage"))
        self.assertTrue(response.wsgi_request.user.is_authenticated)


class ContactFormTests(TestCase):
    def test_contact_form_saves_message_with_post(self):
        response = self.client.post(
            reverse("contact"),
            {
                "name": "A Customer",
                "email": "customer@example.com",
                "message": "Please send me more information.",
            },
        )

        self.assertRedirects(response, reverse("contact"))
        self.assertEqual(ContactMessage.objects.count(), 1)


class StaffPermissionTests(TestCase):
    def test_anonymous_user_cannot_view_customer_list(self):
        response = self.client.get(reverse("show"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

    def test_regular_user_cannot_view_contact_messages(self):
        user = User.objects.create_user(
            username="customer@example.com",
            email="customer@example.com",
            password="Furniture!Safe2026",
        )
        self.client.force_login(user)
        response = self.client.get(reverse("showcont"))
        self.assertEqual(response.status_code, 302)

    def test_staff_user_can_view_customer_list(self):
        staff = User.objects.create_user(
            username="staff@example.com",
            email="staff@example.com",
            password="Furniture!Safe2026",
            is_staff=True,
        )
        customer = User.objects.create_user(
            username="customer@example.com",
            email="customer@example.com",
            password="Furniture!Safe2026",
        )
        UserProfile.objects.create(user=customer, contact="1234567890")
        self.client.force_login(staff)

        response = self.client.get(reverse("show"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "customer@example.com")

    def test_delete_requires_post(self):
        staff = User.objects.create_user(
            username="staff@example.com",
            email="staff@example.com",
            password="Furniture!Safe2026",
            is_staff=True,
        )
        customer = User.objects.create_user(
            username="customer@example.com",
            email="customer@example.com",
            password="Furniture!Safe2026",
        )
        profile = UserProfile.objects.create(user=customer)
        self.client.force_login(staff)

        response = self.client.get(reverse("dele", args=[profile.pk]))
        self.assertEqual(response.status_code, 405)
        self.assertTrue(User.objects.filter(pk=customer.pk).exists())
