from django.db import models


class ConsultationRequest(models.Model):
    REQUEST_CHOICES = [
        ("consultation", "Consultation"),
        ("quote", "Pricing Quote"),
    ]

    STATUS_CHOICES = [
        ("new", "New"),
        ("contacted", "Contacted"),
        ("closed", "Closed"),
    ]

    request_type = models.CharField(
        max_length=20,
        choices=REQUEST_CHOICES,
    )

    name = models.CharField(max_length=100)

    email = models.EmailField()

    phone = models.CharField(
        max_length=30,
        blank=True,
    )

    business_name = models.CharField(
        max_length=150,
        blank=True,
    )

    message = models.TextField(max_length=2000)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="new",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    def __str__(self):
        return f"{self.name} - {self.get_request_type_display()}"