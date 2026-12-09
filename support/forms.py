from django import forms

from .models import ConsultationRequest


class ConsultationRequestForm(forms.ModelForm):
    # A hidden field to catch basic form spam.
    website = forms.CharField(
        required=False,
        widget=forms.HiddenInput,
    )

    class Meta:
        model = ConsultationRequest

        fields = [
            "request_type",
            "name",
            "email",
            "phone",
            "business_name",
            "message",
        ]

        widgets = {
            "request_type": forms.Select(
                attrs={"class": "form-select"}
            ),
            "name": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "email": forms.EmailInput(
                attrs={"class": "form-control"}
            ),
            "phone": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "business_name": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "message": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 5,
                }
            ),
        }

    def clean_message(self):
        message = self.cleaned_data["message"].strip()

        if len(message) < 10:
            raise forms.ValidationError(
                "Please provide at least 10 characters."
            )

        return message