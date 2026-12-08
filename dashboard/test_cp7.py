
"""Checkpoint 7: final styling and regression tests."""

from decimal import Decimal

from accounts.testing import BusinessTestCase as TestCase
from django.urls import reverse

from .models import MenuItem


class Checkpoint7Tests(TestCase):

    def test_shared_navigation_is_responsive(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)

        self.assertContains(
            response,
            'data-bs-target="#primaryNavigation"'
        )

        self.assertContains(
            response,
            f'href="{reverse("search")}"'
        )

    def test_all_create_forms_use_shared_layout(self):
        form_pages = [
            ("menu_create", "Save Menu Item"),
            ("inventory_create", "Save Inventory Item"),
            ("event_create", "Save Event"),
            ("sale_create", "Save Sale"),
            ("expense_create", "Save Expense"),
        ]

        for url_name, button_text in form_pages:
            with self.subTest(page=url_name):
                response = self.client.get(
                    reverse(url_name)
                )

                self.assertEqual(response.status_code, 200)

                self.assertContains(
                    response,
                    "Complete the fields below"
                )

                self.assertContains(
                    response,
                    button_text
                )

    def test_expense_form_keeps_vendor_suggestions(self):
        response = self.client.get(
            reverse("expense_create")
        )

        self.assertContains(
            response,
            'id="store-options"'
        )

        self.assertContains(
            response,
            "Optional: associate this record"
        )

    def test_invalid_menu_price_shows_error(self):
        response = self.client.post(
            reverse("menu_create"),
            {
                "name": "Test Item",
                "category": "Food",
                "description": "Test",
                "price": "-1.00",
                "available": "on",
            }
        )

        self.assertEqual(response.status_code, 200)

        self.assertContains(
            response,
            "Price cannot be negative."
        )

        self.assertEqual(MenuItem.objects.count(), 0)

    def test_search_has_clear_button_and_empty_state(self):
        response = self.client.get(
            reverse("search")
        )

        self.assertEqual(response.status_code, 200)

        self.assertContains(
            response,
            "Clear Filters"
        )

        self.assertContains(
            response,
            "No search has been run yet."
        )

    def test_search_category_filters_menu(self):
        MenuItem.objects.create(
            business=self.business,
            name="Funnel Cake",
            category="Dessert",
            price=Decimal("8.00"),
        )

        MenuItem.objects.create(
            business=self.business,
            name="Corn Dog",
            category="Food",
            price=Decimal("6.00"),
        )

        response = self.client.get(
            reverse("search"),
            {
                "type": "menu",
                "category": "Dessert",
            }
        )

        self.assertEqual(response.status_code, 200)

        self.assertContains(
            response,
            "Funnel Cake"
        )

        self.assertNotContains(
            response,
            "Corn Dog"
        )

        self.assertContains(
            response,
            "1 Results"
        )

    def test_search_no_match_is_explained(self):
        response = self.client.get(
            reverse("search"),
            {
                "type": "menu",
                "q": "DoesNotExist",
            }
        )

        self.assertEqual(response.status_code, 200)

        self.assertContains(
            response,
            "No matching records found."
        )

    def test_invalid_date_shows_validation(self):
        response = self.client.get(
            reverse("search"),
            {
                "type": "events",
                "date_from": "not-a-date",
            }
        )

        self.assertEqual(response.status_code, 200)

        self.assertContains(
            response,
            "valid date"
        )

        self.assertTrue(response.context["errors"])
