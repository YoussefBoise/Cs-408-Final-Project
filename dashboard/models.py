from django.db import models

class BusinessOwnedModel(models.Model):
    business = models.ForeignKey(
        "accounts.BusinessProfile",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="+",
    )

    class Meta:
        abstract = True

class MenuItem(BusinessOwnedModel):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class InventoryItem(BusinessOwnedModel):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=30)
    cost = models.DecimalField(max_digits=10, decimal_places=2)
    low_stock_amount = models.DecimalField(max_digits=10, decimal_places=2)

    @property
    def is_low_stock(self):
        return self.quantity <= self.low_stock_amount


class Event(BusinessOwnedModel):
    STATUS_CHOICES = [
        ('Not Applied', 'Not Applied'),
        ('Applied', 'Applied'),
        ('Accepted', 'Accepted'),
        ('Rejected', 'Rejected'),
        ('Attending', 'Attending'),
    ]

    name = models.CharField(max_length=150)
    location = models.CharField(max_length=200)
    event_date = models.DateField()
    application_deadline = models.DateField()
    application_fee = models.DecimalField(max_digits=10, decimal_places=2)
    application_status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='Not Applied'
    )
    notes = models.TextField(blank=True)

    def __str__(self):
        return self.name

from django.db import models

class Sale(BusinessOwnedModel):
    PAYMENT_METHOD_CHOICES = [
        ("unspecified", "Unspecified (legacy)"),
        ("cash", "Cash"),
        ("venmo", "Venmo"),
        ("square", "Square"),
        ("other", "Other"),
    ]

    event = models.ForeignKey(
        Event,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    menu_item = models.ForeignKey(
        MenuItem,
        on_delete=models.PROTECT,
    )

    quantity = models.IntegerField()

    unit_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    sale_date = models.DateField()

    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_METHOD_CHOICES,
        default="unspecified",
    )

    def __str__(self):
        return f"{self.menu_item.name} - {self.get_payment_method_display()}"


class Expense(BusinessOwnedModel):
    CATEGORY_CHOICES = [
        ("Ingredients", "Food / Ingredients"),
        ("Event Fee", "Event Fee"),
        ("Supplies", "Supplies"),
        ("Fuel", "Fuel"),
        ("Equipment", "Equipment"),
        ("Repairs", "Repairs"),
        ("Permits", "Permits"),
        ("Other", "Other"),
    ]

    event = models.ForeignKey(
        Event,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    description = models.CharField(max_length=200)
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )
    store = models.CharField(
        max_length=100,
        blank=True
    )
    quantity = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=1
    )
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    date = models.DateField()
    notes = models.TextField(blank=True)

    def __str__(self):
        return self.description


