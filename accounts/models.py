from django.conf import settings
from django.db import models


class BusinessProfile(models.Model):
    name = models.CharField(max_length=150)
    business_type = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    logo = models.URLField(blank=True)
    timezone = models.CharField(max_length=50, default="UTC")

    def __str__(self):
        return self.name


class BusinessMembership(models.Model):
    ROLE_CHOICES = [
        ("owner", "Owner"),
        ("manager", "Manager"),
        ("employee", "Employee"),
    ]

    business = models.ForeignKey(
        BusinessProfile,
        on_delete=models.CASCADE,
        related_name="memberships",
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="business_memberships",
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default="employee",
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["business", "user"],
                name="unique_business_user",
            )
        ]

    def __str__(self):
        return f"{self.user.username} - {self.business.name} ({self.role})"