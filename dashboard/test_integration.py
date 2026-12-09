from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from accounts.models import BusinessMembership, BusinessProfile
from accounts.testing import BusinessTestCase
from dashboard.models import MenuItem, Sale
from support.models import ConsultationRequest


class PortfolioRegistrationJourneyTests(TestCase):

    def test_registration_to_sale_and_financial_report(self):
        response = self.client.post(
            reverse("register"),
            {
                "user-username": "portfolio_owner",
                "user-email": "owner@example.com",
                "user-password1": "StrongTestingPassword2026!",
                "user-password2": "StrongTestingPassword2026!",
                "business-name": "Portfolio Food Trailer",
                "business-business_type": "Food Trailer",
                "business-email": "business@example.com",
                "business-timezone": "America/Boise",
            },
        )

        self.assertEqual(response.status_code, 302)

        business = BusinessProfile.objects.get(
            name="Portfolio Food Trailer"
        )

        self.assertTrue(
            BusinessMembership.objects.filter(
                business=business,
                user__username="portfolio_owner",
                role="owner",
            ).exists()
        )

        response = self.client.post(
            reverse("menu_create"),
            {
                "name": "Funnel Cake",
                "category": "Dessert",
                "description": "Fresh funnel cake",
                "price": "8.00",
                "available": "on",
            },
        )

        self.assertEqual(response.status_code, 302)

        item = MenuItem.objects.get(
            business=business,
            name="Funnel Cake",
        )

        response = self.client.post(
            reverse("sale_create"),
            {
                "menu_item": item.pk,
                "event": "",
                "quantity": "2",
                "unit_price": "8.00",
                "sale_date": "2026-12-08",
                "payment_method": "venmo",
            },
        )

        self.assertEqual(response.status_code, 302)

        sale = Sale.objects.get(
            business=business,
            menu_item=item,
        )

        self.assertEqual(sale.payment_method, "venmo")
        self.assertEqual(sale.quantity, 2)

        response = self.client.get(
            reverse("financial_summary")
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.context["totals"]["revenue"],
            Decimal("16.00"),
        )

    def test_public_consultation_request(self):
        response = self.client.post(
            reverse("support_request"),
            {
                "request_type": "quote",
                "name": "Potential Customer",
                "email": "customer@example.com",
                "business_name": "New Food Trailer",
                "message": "I would like a quote for the business software.",
                "website": "",
            },
        )

        self.assertEqual(response.status_code, 302)

        inquiry = ConsultationRequest.objects.get(
            email="customer@example.com"
        )

        self.assertEqual(inquiry.request_type, "quote")
        self.assertEqual(inquiry.status, "new")


class PortfolioIsolationIntegrationTests(BusinessTestCase):

    def test_business_data_and_sales_are_isolated(self):
        second_owner = get_user_model().objects.create_user(
            username="second_portfolio_owner",
            password="AnotherStrongPassword2026!",
        )

        second_business = BusinessProfile.objects.create(
            name="Second Trailer",
            business_type="Food Trailer",
            email="second@example.com",
        )

        BusinessMembership.objects.create(
            business=second_business,
            user=second_owner,
            role="owner",
        )

        MenuItem.objects.create(
            business=self.business,
            name="Owner A Product",
            category="Food",
            price=Decimal("5.00"),
        )

        other_item = MenuItem.objects.create(
            business=second_business,
            name="Private Owner B Product",
            category="Food",
            price=Decimal("10.00"),
        )

        response = self.client.get(
            reverse("menu_list")
        )

        self.assertContains(
            response,
            "Owner A Product",
        )

        self.assertNotContains(
            response,
            "Private Owner B Product",
        )

        response = self.client.get(
            reverse("menu_detail", args=[other_item.pk])
        )

        self.assertEqual(response.status_code, 404)

        response = self.client.post(
            reverse("sale_create"),
            {
                "menu_item": other_item.pk,
                "event": "",
                "quantity": "2",
                "unit_price": "10.00",
                "sale_date": "2026-12-08",
                "payment_method": "cash",
            },
        )

        self.assertEqual(response.status_code, 200)

        self.assertFalse(
            Sale.objects.filter(
                business=self.business,
            ).exists()
        )