
from django import forms
from .models import MenuItem, InventoryItem, Event, Sale, Expense


class MenuItemForm(forms.ModelForm):
    class Meta:
        model = MenuItem

        fields = [
            "name",
            "category",
            "description",
            "price",
            "available",
        ]

        widgets = {
            "name": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "category": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "description": forms.Textarea(
                attrs={"class": "form-control", "rows": 3}
            ),
            "price": forms.NumberInput(
                attrs={"class": "form-control", "step": "0.01"}
            ),
            "available": forms.CheckboxInput(
                attrs={"class": "form-check-input"}
            ),
        }

    def clean_price(self):
        price = self.cleaned_data["price"]

        if price < 0:
            raise forms.ValidationError(
                "Price cannot be negative."
            )

        return price


class InventoryItemForm(forms.ModelForm):
    class Meta:
        model = InventoryItem

        fields = [
            "name",
            "category",
            "quantity",
            "unit",
            "cost",
            "low_stock_amount",
        ]

        widgets = {
            "name": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "category": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "quantity": forms.NumberInput(
                attrs={"class": "form-control", "step": "0.01"}
            ),
            "unit": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "cost": forms.NumberInput(
                attrs={"class": "form-control", "step": "0.01"}
            ),
            "low_stock_amount": forms.NumberInput(
                attrs={"class": "form-control", "step": "0.01"}
            ),
        }

    def clean_quantity(self):
        quantity = self.cleaned_data["quantity"]

        if quantity < 0:
            raise forms.ValidationError(
                "Quantity cannot be negative."
            )

        return quantity

    def clean_cost(self):
        cost = self.cleaned_data["cost"]

        if cost < 0:
            raise forms.ValidationError(
                "Cost cannot be negative."
            )

        return cost

    def clean_low_stock_amount(self):
        amount = self.cleaned_data["low_stock_amount"]

        if amount < 0:
            raise forms.ValidationError(
                "Low-stock threshold cannot be negative."
            )

        return amount


class EventForm(forms.ModelForm):
    class Meta:
        model = Event

        fields = [
            "name",
            "location",
            "event_date",
            "application_deadline",
            "application_fee",
            "application_status",
            "notes",
        ]

        widgets = {
            "name": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "location": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "event_date": forms.DateInput(
                attrs={"class": "form-control", "type": "date"},
                format="%Y-%m-%d"
            ),
            "application_deadline": forms.DateInput(
                attrs={"class": "form-control", "type": "date"},
                format="%Y-%m-%d"
            ),
            "application_fee": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.01",
                    "min": "0"
                }
            ),
            "application_status": forms.Select(
                attrs={"class": "form-select"}
            ),
            "notes": forms.Textarea(
                attrs={"class": "form-control", "rows": 3}
            ),
        }

    def clean_application_fee(self):
        fee = self.cleaned_data["application_fee"]

        if fee < 0:
            raise forms.ValidationError(
                "Application fee cannot be negative."
            )

        return fee


class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale

        fields = [
            "menu_item",
            "event",
            "quantity",
            "unit_price",
            "sale_date",
            "payment_method",
        ]

        widgets = {
            "menu_item": forms.Select(
                attrs={"class": "form-select"}
            ),
            "event": forms.Select(
                attrs={"class": "form-select"}
            ),
            "quantity": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": "1",
                    "step": "1",
                }
            ),
            "unit_price": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.01",
                    "min": "0",
                }
            ),
            "sale_date": forms.DateInput(
                attrs={"class": "form-control", "type": "date"},
                format="%Y-%m-%d",
            ),
            "payment_method": forms.Select(
                attrs={"class": "form-select"}
            ),
        }

    def __init__(self, *args, business=None, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["menu_item"].queryset = (
            MenuItem.objects.filter(business=business)
        )

        self.fields["event"].queryset = (
            Event.objects.filter(business=business)
        )

        choices = [
            ("", "Select payment method"),
        ]

        choices += [
            (value, label)
            for value, label in Sale.PAYMENT_METHOD_CHOICES
            if value != "unspecified"
        ]

        if (
            self.instance.pk
            and self.instance.payment_method == "unspecified"
        ):
            choices.insert(
                1,
                ("unspecified", "Unspecified (legacy)"),
            )
        elif not self.instance.pk:
            self.initial["payment_method"] = ""

        self.fields["payment_method"].choices = choices

    def clean_quantity(self):
        quantity = self.cleaned_data["quantity"]

        if quantity <= 0:
            raise forms.ValidationError(
                "Quantity must be greater than zero."
            )

        return quantity

    def clean_unit_price(self):
        price = self.cleaned_data["unit_price"]

        if price < 0:
            raise forms.ValidationError(
                "Unit price cannot be negative."
            )

        return price

class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense

        fields = [
            "description",
            "category",
            "store",
            "quantity",
            "amount",
            "date",
            "event",
            "notes",
        ]

        labels = {
            "description": "Item / Description",
            "store": "Store / Vendor",
            "amount": "Total Amount",
        }

        widgets = {
            "description": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "category": forms.Select(
                attrs={"class": "form-select"}
            ),
            "store": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "list": "store-options",
                    "placeholder": "WinCo, Walmart, US CHEF'STORE, etc."
                }
            ),
            "quantity": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.01",
                    "min": "0.01"
                }
            ),
            "amount": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.01",
                    "min": "0"
                }
            ),
            "date": forms.DateInput(
                attrs={"class": "form-control", "type": "date"},
                format="%Y-%m-%d"
            ),
            "event": forms.Select(
                attrs={"class": "form-select"}
            ),
            "notes": forms.Textarea(
                attrs={"class": "form-control", "rows": 3}
            ),
        }
    def __init__(self, *args, business=None, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["event"].queryset = (
            Event.objects.filter(business=business)
        )

    def clean_quantity(self):
        quantity = self.cleaned_data["quantity"]

        if quantity <= 0:
            raise forms.ValidationError(
                "Quantity must be greater than zero."
            )

        return quantity

    def clean_amount(self):
        amount = self.cleaned_data["amount"]

        if amount < 0:
            raise forms.ValidationError(
                "Expense amount cannot be negative."
            )

        return amount
