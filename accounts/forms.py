from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

from .models import BusinessProfile

User = get_user_model()


class OwnerRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = [
            "username",
            "email",
            "password1",
            "password2",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "An account with this email already exists."
            )

        return email


class BusinessSetupForm(forms.ModelForm):
    class Meta:
        model = BusinessProfile

        fields = [
            "name",
            "business_type",
            "email",
            "phone",
            "address",
            "logo",
            "timezone",
        ]

        widgets = {
            "address": forms.Textarea(attrs={"rows": 2}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"


class AddTeamMemberForm(forms.Form):
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(
            attrs={"class": "form-control"}
        ),
    )

    role = forms.ChoiceField(
        choices=[
            ("manager", "Manager"),
            ("employee", "Employee"),
        ],
        widget=forms.Select(
            attrs={"class": "form-select"}
        ),
    )