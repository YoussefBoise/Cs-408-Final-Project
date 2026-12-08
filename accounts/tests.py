from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import BusinessProfile, BusinessMembership
from dashboard.models import (
    MenuItem,
    InventoryItem,
    Event,
    Sale,
    Expense,
)


class Checkpoint9Tests(TestCase):

    def setUp(self):
        User = get_user_model()

        self.owner = User.objects.create_user(
            username="owner_a",
            password="Password12345!",
        )

        self.other_owner = User.objects.create_user(
            username="owner_b",
            password="Password12345!",
        )

        self.manager = User.objects.create_user(
            username="manager_a",
            password="Password12345!",
        )

        self.employee = User.objects.create_user(
            username="employee_a",
            password="Password12345!",
        )

        self.business_a = BusinessProfile.objects.create(
            name="Business A",
            business_type="Food Trailer",
            email="a@example.com",
        )

        self.business_b = BusinessProfile.objects.create(
            name="Business B",
            business_type="Food Trailer",
            email="b@example.com",
        )

        for user, business, role in [
            (self.owner, self.business_a, "owner"),
            (self.other_owner, self.business_b, "owner"),
            (self.manager, self.business_a, "manager"),
            (self.employee, self.business_a, "employee"),
        ]:
            BusinessMembership.objects.create(
                user=user,
                business=business,
                role=role,
            )

        self.item_a = MenuItem.objects.create(
            business=self.business_a,
            name="A Corn Dog",
            category="Food",
            price="5.00",
        )

        self.item_b = MenuItem.objects.create(
            business=self.business_b,
            name="B Funnel Cake",
            category="Food",
            price="8.00",
        )

    def test_anonymous_user_redirected(self):
        response = self.client.get(reverse("menu_list"))

        self.assertEqual(response.status_code, 302)
        self.assertIn("/accounts/login/", response.url)

    def test_login_and_logout(self):
        success = self.client.login(
            username="owner_a",
            password="Password12345!",
        )

        self.assertTrue(success)

        response = self.client.get(reverse("menu_list"))
        self.assertEqual(response.status_code, 200)

        response = self.client.post(reverse("logout"))
        self.assertEqual(response.status_code, 302)

        response = self.client.get(reverse("menu_list"))
        self.assertEqual(response.status_code, 302)

    def test_registration_creates_owner(self):
        response = self.client.post(
            reverse("register"),
            {
                "user-username": "new_owner",
                "user-email": "new@example.com",
                "user-password1": "LongPassword2026!",
                "user-password2": "LongPassword2026!",
                "business-name": "Third Business",
                "business-business_type": "Food Trailer",
                "business-email": "third@example.com",
                "business-timezone": "America/Boise",
            },
        )

        self.assertEqual(response.status_code, 302)

        self.assertTrue(
            BusinessMembership.objects.filter(
                user__username="new_owner",
                business__name="Third Business",
                role="owner",
            ).exists()
        )

    def test_business_menu_isolation(self):
        self.client.force_login(self.owner)

        response = self.client.get(reverse("menu_list"))

        self.assertContains(response, "A Corn Dog")
        self.assertNotContains(response, "B Funnel Cake")

    def test_other_business_detail_is_hidden(self):
        self.client.force_login(self.owner)

        response = self.client.get(
            reverse("menu_detail", args=[self.item_b.pk])
        )

        self.assertEqual(response.status_code, 404)

    def test_other_business_edit_is_hidden(self):
        self.client.force_login(self.owner)

        response = self.client.get(
            reverse("menu_edit", args=[self.item_b.pk])
        )

        self.assertEqual(response.status_code, 404)

    def test_other_business_delete_is_hidden(self):
        self.client.force_login(self.owner)

        response = self.client.post(
            reverse("menu_delete", args=[self.item_b.pk])
        )

        self.assertEqual(response.status_code, 404)

    def test_employee_permissions(self):
        self.client.force_login(self.employee)

        self.assertEqual(
            self.client.get(reverse("menu_list")).status_code,
            200,
        )

        self.assertEqual(
            self.client.get(reverse("menu_create")).status_code,
            403,
        )

        self.assertEqual(
            self.client.get(reverse("financial_summary")).status_code,
            403,
        )

        self.assertEqual(
            self.client.get(reverse("business_settings")).status_code,
            403,
        )

    def test_manager_permissions(self):
        self.client.force_login(self.manager)

        self.assertEqual(
            self.client.get(reverse("menu_create")).status_code,
            200,
        )

        self.assertEqual(
            self.client.get(reverse("business_settings")).status_code,
            403,
        )

        self.assertEqual(
            self.client.get(reverse("team")).status_code,
            403,
        )

    def test_owner_settings(self):
        self.client.force_login(self.owner)

        response = self.client.post(
            reverse("business_settings"),
            {
                "name": "Updated Business A",
                "business_type": "Food Trailer",
                "email": "a@example.com",
                "timezone": "America/Boise",
            },
        )

        self.assertEqual(response.status_code, 302)

        self.business_a.refresh_from_db()

        self.assertEqual(
            self.business_a.name,
            "Updated Business A",
        )

    def test_owner_can_add_manager(self):
        self.client.force_login(self.owner)

        response = self.client.post(
            reverse("team"),
            {
                "username": "employee_a",
                "role": "manager",
            },
        )

        # Existing memberships cannot be duplicated.
        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            BusinessMembership.objects.filter(
                user=self.employee,
                business=self.business_a,
            ).count(),
            1,
        )

    def test_new_menu_record_has_business(self):
        self.client.force_login(self.owner)

        response = self.client.post(
            reverse("menu_create"),
            {
                "name": "New Product",
                "category": "Food",
                "description": "",
                "price": "9.00",
                "available": "on",
            },
        )

        self.assertEqual(response.status_code, 302)

        self.assertTrue(
            MenuItem.objects.filter(
                name="New Product",
                business=self.business_a,
            ).exists()
        )

    def test_cross_business_sale_rejected(self):
        self.client.force_login(self.owner)

        response = self.client.post(
            reverse("sale_create"),
            {
                "menu_item": self.item_b.pk,
                "event": "",
                "quantity": "2",
                "unit_price": "8.00",
                "sale_date": str(timezone.localdate()),
                "payment_method": "cash",
            },
        )

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            Sale.objects.filter(
                business=self.business_a
            ).count(),
            0,
        )

    def test_finances_exclude_other_business(self):
        Sale.objects.create(
            business=self.business_b,
            menu_item=self.item_b,
            quantity=2,
            unit_price="8.00",
            sale_date=timezone.localdate(),
        )

        self.client.force_login(self.owner)

        response = self.client.get(
            reverse("financial_summary")
        )

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.context["totals"]["revenue"],
            0,
        )

    def test_events_inventory_expenses_are_isolated(self):
        event = Event.objects.create(
            business=self.business_b,
            name="Private Event B",
            location="Boise",
            event_date=timezone.localdate(),
            application_deadline=timezone.localdate(),
            application_fee="50.00",
        )

        InventoryItem.objects.create(
            business=self.business_b,
            name="Private Flour B",
            category="Ingredients",
            quantity="2.00",
            unit="lbs",
            cost="3.00",
            low_stock_amount="1.00",
        )

        Expense.objects.create(
            business=self.business_b,
            event=event,
            description="Private Expense B",
            category="Fuel",
            amount="40.00",
            date=timezone.localdate(),
        )

        self.client.force_login(self.owner)

        self.assertNotContains(
            self.client.get(reverse("event_list")),
            "Private Event B",
        )

        self.assertNotContains(
            self.client.get(reverse("inventory_list")),
            "Private Flour B",
        )

        self.assertNotContains(
            self.client.get(reverse("expense_list")),
            "Private Expense B",
        )

        self.assertEqual(
            self.client.get(
                reverse("event_detail", args=[event.pk])
            ).status_code,
            404,
        )

    def test_invalid_business_switch_is_rejected(self):
        self.client.force_login(self.owner)

        response = self.client.post(
            reverse("switch_business"),
            {"business_id": self.business_b.pk},
        )

        self.assertEqual(response.status_code, 403)

    def test_unassigned_records_are_hidden(self):
        MenuItem.objects.create(
            name="Legacy Unassigned",
            category="Food",
            price="2.00",
        )

        self.client.force_login(self.owner)

        response = self.client.get(reverse("menu_list"))

        self.assertNotContains(
            response,
            "Legacy Unassigned",
        )