
"""Automated tests for Checkpoint 6."""

from decimal import Decimal

from accounts.testing import BusinessTestCase as TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Event, MenuItem, InventoryItem, Sale, Expense


class DashboardCheckpoint6Tests(TestCase):

    def setUp(self):
        super().setUp()
        today = timezone.localdate()

        self.event = Event.objects.create(
            business=self.business,
            name="Boise Summer Market",
            location="Boise",
            event_date=today,
            application_deadline=today,
            application_fee=Decimal("50.00")
        )

        self.item = MenuItem.objects.create(
            business=self.business,
            name="Corn Dog",
            category="Food",
            price=Decimal("6.00")
        )

        InventoryItem.objects.create(
            business=self.business,
            name="Flour",
            category="Ingredients",
            quantity=Decimal("1"),
            unit="lbs",
            cost=Decimal("2"),
            low_stock_amount=Decimal("3")
        )

        Sale.objects.create(
            business=self.business,
            event=self.event,
            menu_item=self.item,
            quantity=2,
            unit_price=Decimal("6.00"),
            sale_date=today
        )

        Expense.objects.create(
            business=self.business,
            event=self.event,
            description="Propane",
            category="Fuel",
            amount=Decimal("5.00"),
            date=today
        )

    def test_dashboard_shows_required_sections(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)

        for phrase in (
            "Upcoming Events",
            "Application Deadlines",
            "Low Inventory",
            "Recent Sales",
            "Recent Expenses",
            "Revenue",
            "Estimated Profit"
        ):
            self.assertContains(response, phrase)

    def test_dashboard_shows_database_values(self):
        response = self.client.get(reverse("home"))

        self.assertContains(
            response,
            "Boise Summer Market"
        )

        self.assertContains(response, "Flour")
        self.assertContains(response, "Propane")

        self.assertEqual(
            response.context["totals"]["profit"],
            Decimal("7.00")
        )

    def test_search_initially_has_no_results(self):
        response = self.client.get(reverse("search"))

        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context["results"])

    def test_search_events_by_status(self):
        response = self.client.get(
            reverse("search"),
            {
                "type": "events",
                "status": "Not Applied"
            }
        )

        self.assertContains(
            response,
            "Boise Summer Market"
        )

        self.assertEqual(
            len(response.context["results"]),
            1
        )

    def test_search_events_by_deadline(self):
        response = self.client.get(
            reverse("search"),
            {
                "type": "events",
                "deadline_from": "2099-01-01"
            }
        )

        self.assertEqual(
            len(response.context["results"]),
            0
        )

    def test_search_menu_by_name(self):
        response = self.client.get(
            reverse("search"),
            {
                "type": "menu",
                "q": "corn"
            }
        )

        self.assertContains(response, "Corn Dog")

    def test_search_inventory_by_category(self):
        response = self.client.get(
            reverse("search"),
            {
                "type": "inventory",
                "category": "ingredients"
            }
        )

        self.assertContains(response, "Flour")

    def test_search_expenses_by_category(self):
        response = self.client.get(
            reverse("search"),
            {
                "type": "expenses",
                "category": "Fuel"
            }
        )

        self.assertContains(response, "Propane")

    def test_search_rejects_invalid_date(self):
        response = self.client.get(
            reverse("search"),
            {
                "type": "events",
                "date_from": "nope"
            }
        )

        self.assertContains(response, "valid date")
        self.assertFalse(response.context["results"])

    def test_search_rejects_invalid_status(self):
        response = self.client.get(
            reverse("search"),
            {
                "type": "events",
                "status": "Fake"
            }
        )

        self.assertContains(
            response,
            "valid application status"
        )

    def test_search_requires_filter(self):
        response = self.client.get(
            reverse("search"),
            {
                "type": "menu"
            }
        )

        self.assertContains(
            response,
            "at least one search filter"
        )
