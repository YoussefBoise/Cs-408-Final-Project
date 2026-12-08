from django.contrib.auth import get_user_model
from django.test import Client, TestCase, override_settings
from django.urls import reverse

from .models import ConsultationRequest


class Checkpoint10SupportTests(TestCase):

    def request_data(self, **overrides):
        data = {
            "request_type": "consultation",
            "name": "Test Customer",
            "email": "customer@example.com",
            "phone": "2085550100",
            "business_name": "Test Food Trailer",
            "message": "I would like help setting up the system.",
            "website": "",
        }

        data.update(overrides)
        return data

    def test_request_page_is_public(self):
        response = self.client.get(
            reverse("support_request")
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            "Request a Consultation or Quote",
        )

    def test_consultation_is_saved(self):
        response = self.client.post(
            reverse("support_request"),
            self.request_data(),
        )

        self.assertRedirects(
            response,
            reverse("support_thanks"),
        )

        self.assertEqual(
            ConsultationRequest.objects.count(),
            1,
        )

        inquiry = ConsultationRequest.objects.first()

        self.assertEqual(
            inquiry.request_type,
            "consultation",
        )

        self.assertEqual(inquiry.status, "new")

    def test_quote_is_saved(self):
        response = self.client.post(
            reverse("support_request"),
            self.request_data(request_type="quote"),
        )

        self.assertEqual(response.status_code, 302)

        self.assertEqual(
            ConsultationRequest.objects.first().request_type,
            "quote",
        )

    def test_invalid_email_is_rejected(self):
        response = self.client.post(
            reverse("support_request"),
            self.request_data(email="not-an-email"),
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            ConsultationRequest.objects.count(),
            0,
        )

    def test_short_message_is_rejected(self):
        response = self.client.post(
            reverse("support_request"),
            self.request_data(message="Hi"),
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            "at least 10 characters",
        )

    def test_honeypot_blocks_spam(self):
        response = self.client.post(
            reverse("support_request"),
            self.request_data(website="spam.example"),
        )

        self.assertEqual(response.status_code, 302)

        self.assertEqual(
            ConsultationRequest.objects.count(),
            0,
        )

    def test_repeat_submission_is_limited(self):
        first = self.client.post(
            reverse("support_request"),
            self.request_data(),
        )

        second = self.client.post(
            reverse("support_request"),
            self.request_data(
                message="I have another support question.",
            ),
        )

        self.assertEqual(first.status_code, 302)
        self.assertEqual(second.status_code, 200)

        self.assertEqual(
            ConsultationRequest.objects.count(),
            1,
        )

        self.assertContains(
            second,
            "Please wait one minute",
        )

    def test_csrf_is_required(self):
        csrf_client = Client(
            enforce_csrf_checks=True
        )

        response = csrf_client.post(
            reverse("support_request"),
            self.request_data(),
        )

        self.assertEqual(response.status_code, 403)

        self.assertEqual(
            ConsultationRequest.objects.count(),
            0,
        )

    def test_login_displays_support_link(self):
        response = self.client.get(reverse("login"))

        self.assertEqual(response.status_code, 200)

        self.assertContains(
            response,
            reverse("support_request"),
        )

    @override_settings(SUPPORT_EMAIL="help@example.com")
    def test_login_displays_support_email(self):
        response = self.client.get(reverse("login"))

        self.assertContains(
            response,
            "help@example.com",
        )

    def test_help_chat_is_available(self):
        response = self.client.get(reverse("login"))

        self.assertContains(response, "bmsHelpToggle")
        self.assertContains(response, "bmsHelpPanel")

    def test_inquiries_are_not_publicly_listed(self):
        response = self.client.get(
            reverse("admin:support_consultationrequest_changelist")
        )

        self.assertEqual(response.status_code, 302)

    def test_admin_can_review_inquiries(self):
        superuser = get_user_model().objects.create_superuser(
            username="support_admin",
            email="admin@example.com",
            password="TestingPassword123!",
        )

        ConsultationRequest.objects.create(
            request_type="quote",
            name="Example Customer",
            email="customer@example.com",
            message="I would like to request a pricing quote.",
        )

        self.client.force_login(superuser)

        response = self.client.get(
            reverse("admin:support_consultationrequest_changelist")
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Example Customer")