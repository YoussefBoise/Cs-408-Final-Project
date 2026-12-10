
from unittest.mock import patch

from django.test import TestCase
from django.urls import reverse


class HealthCheckTests(TestCase):
    """Verify health monitoring and safe failure responses."""

    def test_health_check_returns_healthy(self):
        response = self.client.get(reverse("health_check"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {"status": "healthy"},
        )

    def test_health_check_handles_cache_failure(self):
        with patch(
            "config.health.cache.get",
            return_value=None,
        ):
            response = self.client.get(
                reverse("health_check")
            )

        self.assertEqual(response.status_code, 503)
        self.assertEqual(
            response.json(),
            {"status": "unavailable"},
        )

    def test_health_check_has_request_id(self):
        response = self.client.get(reverse("health_check"))

        self.assertIn("X-Request-ID", response.headers)
        self.assertEqual(
            len(response.headers["X-Request-ID"]),
            32,
        )

    def test_health_check_rejects_post(self):
        response = self.client.post(reverse("health_check"))

        self.assertEqual(response.status_code, 405)


class LanguageSupportTests(TestCase):
    """Verify language selection and translated navigation."""

    def test_english_login_page(self):
        response = self.client.get(
            reverse("login"),
            HTTP_ACCEPT_LANGUAGE="en",
        )

        self.assertContains(response, "Log In")

    def test_spanish_login_page(self):
        response = self.client.get(
            reverse("login"),
            HTTP_ACCEPT_LANGUAGE="es",
        )

        self.assertContains(
            response,
            "Iniciar sesión",
        )

        self.assertContains(
            response,
            'lang="es"',
        )

    def test_language_switch(self):
        response = self.client.post(
            reverse("set_language"),
            {
                "language": "es",
                "next": reverse("login"),
            },
        )

        self.assertEqual(response.status_code, 302)

        response = self.client.get(reverse("login"))

        self.assertContains(
            response,
            "Iniciar sesión",
        )
