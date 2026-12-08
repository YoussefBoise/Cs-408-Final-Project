from django.contrib.auth import get_user_model
from django.test import TestCase

from .models import BusinessMembership, BusinessProfile


class BusinessTestCase(TestCase):
    def setUp(self):
        super().setUp()

        self.user = get_user_model().objects.create_user(
            username="legacy_test_owner",
            password="ExampleTestingPassword123!",
        )

        self.business = BusinessProfile.objects.create(
            name="Legacy Test Business",
            business_type="Food Trailer",
            email="test@example.com",
        )

        BusinessMembership.objects.create(
            user=self.user,
            business=self.business,
            role="owner",
        )

        self.client.force_login(self.user)