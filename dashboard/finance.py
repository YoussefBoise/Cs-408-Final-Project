from decimal import Decimal

from django.db.models import DecimalField, F, Sum

from .models import Sale, Expense


def calculate_finances(event=None, *, business):
    """
    Calculate revenue, expenses, and profit
    for the specified business only.
    """

    sales = Sale.objects.filter(business=business)
    expenses = Expense.objects.filter(business=business)

    if event is not None:
        if event.business_id != business.pk:
            raise ValueError(
                "Event does not belong to this business."
            )

        sales = sales.filter(event=event)
        expenses = expenses.filter(event=event)

    revenue = sales.aggregate(
        total=Sum(
            F("quantity") * F("unit_price"),
            output_field=DecimalField(
                max_digits=18,
                decimal_places=2,
            ),
        )
    )["total"] or Decimal("0.00")

    total_expenses = expenses.aggregate(
        total=Sum("amount")
    )["total"] or Decimal("0.00")

    profit = revenue - total_expenses

    return {
        "revenue": revenue,
        "expenses": total_expenses,
        "profit": profit,
    }