from decimal import Decimal

from django.urls import reverse
from django.utils import timezone

from accounts.testing import BusinessTestCase
from accounts.models import BusinessProfile
from .models import MenuItem, Sale


class Checkpoint10PaymentTests(BusinessTestCase):

    def setUp(self):
        super().setUp()

        self.item = MenuItem.objects.create(
            business=self.business,
            name="Funnel Cake",
            category="Dessert",
            price=Decimal("8.00"),
        )

    def sale_data(self, method="cash"):
        return {
            "menu_item": self.item.pk,
            "event": "",
            "quantity": "2",
            "unit_price": "8.00",
            "sale_date": str(timezone.localdate()),
            "payment_method": method,
        }

    def test_payment_methods_available(self):
        response = self.client.get(
            reverse("sale_create")
        )

        self.assertEqual(response.status_code, 200)

        for label in ("Cash", "Venmo", "Square", "Other"):
            self.assertContains(response, label)

    def test_all_payment_methods_can_be_saved(self):
        for method in ("cash", "venmo", "square", "other"):
            with self.subTest(method=method):
                response = self.client.post(
                    reverse("sale_create"),
                    self.sale_data(method),
                )

                self.assertEqual(response.status_code, 302)

                sale = Sale.objects.latest("pk")

                self.assertEqual(sale.payment_method, method)
                self.assertEqual(sale.business, self.business)

    def test_payment_method_required(self):
        data = self.sale_data()
        data.pop("payment_method")

        response = self.client.post(
            reverse("sale_create"),
            data,
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Sale.objects.count(), 0)

        self.assertIn(
            "payment_method",
            response.context["form"].errors,
        )

    def test_unknown_payment_method_rejected(self):
        response = self.client.post(
            reverse("sale_create"),
            self.sale_data("paypal"),
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Sale.objects.count(), 0)

    def test_new_sale_cannot_use_legacy_method(self):
        response = self.client.post(
            reverse("sale_create"),
            self.sale_data("unspecified"),
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Sale.objects.count(), 0)

    def test_legacy_sales_preserve_unknown_method(self):
        sale = Sale.objects.create(
            business=self.business,
            menu_item=self.item,
            quantity=2,
            unit_price=Decimal("8.00"),
            sale_date=timezone.localdate(),
        )

        self.assertEqual(
            sale.payment_method,
            "unspecified",
        )

        response = self.client.post(
            reverse("sale_edit", args=[sale.pk]),
            self.sale_data("unspecified"),
        )

        self.assertEqual(response.status_code, 302)

        sale.refresh_from_db()

        self.assertEqual(sale.payment_method, "unspecified")
        self.assertEqual(sale.quantity, 2)
        self.assertEqual(sale.unit_price, Decimal("8.00"))

    def test_payment_method_displayed_in_sales_list(self):
        Sale.objects.create(
            business=self.business,
            menu_item=self.item,
            quantity=1,
            unit_price=Decimal("8.00"),
            sale_date=timezone.localdate(),
            payment_method="venmo",
        )

        response = self.client.get(reverse("sale_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Venmo")

    def test_other_business_sale_item_rejected(self):
        other_business = BusinessProfile.objects.create(
            name="Another Business",
            business_type="Food Trailer",
            email="other@example.com",
        )

        other_item = MenuItem.objects.create(
            business=other_business,
            name="Private Product",
            category="Food",
            price=Decimal("10.00"),
        )

        data = self.sale_data("cash")
        data["menu_item"] = other_item.pk

        response = self.client.post(
            reverse("sale_create"),
            data,
        )

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            Sale.objects.filter(business=self.business).count(),
            0,
        )

        self.assertIn(
            "menu_item",
            response.context["form"].errors,
        )