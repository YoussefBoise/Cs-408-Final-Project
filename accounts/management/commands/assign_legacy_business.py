from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from accounts.models import BusinessMembership
from dashboard.models import (
    MenuItem,
    InventoryItem,
    Event,
    Sale,
    Expense,
)


class Command(BaseCommand):
    help = "Assign unassigned legacy records to a business."

    def add_arguments(self, parser):
        parser.add_argument("--username", required=True)
        parser.add_argument(
            "--apply",
            action="store_true",
            help="Actually assign the records",
        )

    def handle(self, *args, **options):
        username = options["username"]

        user = get_user_model().objects.filter(
            username=username
        ).first()

        if user is None:
            raise CommandError("User not found.")

        memberships = BusinessMembership.objects.filter(
            user=user,
            role="owner",
        )

        if memberships.count() != 1:
            raise CommandError(
                "User must own exactly one business."
            )

        business = memberships.first().business

        self.stdout.write(
            f"Selected business: {business.name} (ID {business.pk})"
        )

        models = [
            MenuItem,
            InventoryItem,
            Event,
            Sale,
            Expense,
        ]

        with transaction.atomic():
            for model in models:
                records = model.objects.filter(
                    business__isnull=True
                )

                count = records.count()

                self.stdout.write(
                    f"{model.__name__}: {count} unassigned records"
                )

                if options["apply"]:
                    records.update(business=business)

        if options["apply"]:
            self.stdout.write(
                self.style.SUCCESS("Records assigned successfully.")
            )
        else:
            self.stdout.write(
                "Preview only. Nothing was changed."
            )