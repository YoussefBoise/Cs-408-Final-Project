
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import ProtectedError, Q
from django.utils import timezone
from django.utils.dateparse import parse_date
from django.http import Http404

from .finance import calculate_finances
from .models import MenuItem, InventoryItem, Event, Sale, Expense
from .forms import (
    MenuItemForm,
    InventoryItemForm,
    EventForm,
    SaleForm,
    ExpenseForm,
)


# Checkpoint 6: Business Dashboard

def home(request):
    today = timezone.localdate()

    upcoming_events = Event.objects.filter(
        event_date__gte=today
    ).order_by("event_date", "name")[:5]

    application_deadlines = Event.objects.filter(
        application_status="Not Applied",
        application_deadline__gte=today
    ).order_by("application_deadline", "name")[:5]

    low_stock_items = [
        item for item in InventoryItem.objects.order_by("name")
        if item.is_low_stock
    ][:5]

    recent_sales = Sale.objects.select_related(
        "menu_item", "event"
    ).order_by("-sale_date", "-pk")[:5]

    recent_expenses = Expense.objects.select_related(
        "event"
    ).order_by("-date", "-pk")[:5]

    return render(request, "dashboard/home.html", {
        "upcoming_events": upcoming_events,
        "application_deadlines": application_deadlines,
        "low_stock_items": low_stock_items,
        "recent_sales": recent_sales,
        "recent_expenses": recent_expenses,
        "totals": calculate_finances(),
    })


# Menu Management

def menu_list(request):
    items = MenuItem.objects.all().order_by("category", "name")

    return render(request, "dashboard/menu.html", {
        "items": items
    })


def menu_detail(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)

    return render(request, "dashboard/menu_detail.html", {
        "item": item
    })


def menu_create(request):
    form = MenuItemForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        item = form.save()
        return redirect("menu_detail", pk=item.pk)

    return render(request, "dashboard/menu_form.html", {
        "form": form,
        "title": "Add Menu Item"
    })


def menu_edit(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    form = MenuItemForm(request.POST or None, instance=item)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("menu_detail", pk=item.pk)

    return render(request, "dashboard/menu_form.html", {
        "form": form,
        "title": "Edit Menu Item"
    })


def menu_delete(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    error = None

    if request.method == "POST":
        try:
            item.delete()
            return redirect("menu_list")
        except ProtectedError:
            error = (
                "This item cannot be deleted because "
                "it is associated with recorded sales."
            )

    return render(
        request,
        "dashboard/menu_confirm_delete.html",
        {
            "item": item,
            "error": error
        }
    )


# Inventory Management

def inventory_list(request):
    items = InventoryItem.objects.all().order_by("name")

    return render(request, "dashboard/inventory.html", {
        "items": items
    })


def inventory_create(request):
    form = InventoryItemForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("inventory_list")

    return render(request, "dashboard/inventory_form.html", {
        "form": form,
        "title": "Add Inventory Item"
    })


def inventory_edit(request, pk):
    item = get_object_or_404(InventoryItem, pk=pk)
    form = InventoryItemForm(request.POST or None, instance=item)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("inventory_list")

    return render(request, "dashboard/inventory_form.html", {
        "form": form,
        "title": "Edit Inventory Item"
    })


def inventory_delete(request, pk):
    item = get_object_or_404(InventoryItem, pk=pk)

    if request.method == "POST":
        item.delete()
        return redirect("inventory_list")

    return render(
        request,
        "dashboard/inventory_confirm_delete.html",
        {"item": item}
    )


# Event Management

def event_list(request):
    events = Event.objects.all().order_by("event_date")

    return render(request, "dashboard/events.html", {
        "events": events
    })


def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk)

    return render(request, "dashboard/event_detail.html", {
        "event": event
    })


def event_create(request):
    form = EventForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        event = form.save()
        return redirect("event_detail", pk=event.pk)

    return render(request, "dashboard/event_form.html", {
        "form": form,
        "title": "Add Event"
    })


def event_edit(request, pk):
    event = get_object_or_404(Event, pk=pk)
    form = EventForm(request.POST or None, instance=event)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("event_detail", pk=event.pk)

    return render(request, "dashboard/event_form.html", {
        "form": form,
        "title": "Edit Event"
    })


def event_delete(request, pk):
    event = get_object_or_404(Event, pk=pk)

    if request.method == "POST":
        event.delete()
        return redirect("event_list")

    return render(
        request,
        "dashboard/event_confirm_delete.html",
        {"event": event}
    )


# Sales Management

def sale_list(request):
    sales = Sale.objects.select_related(
        "menu_item", "event"
    ).order_by("-sale_date", "-pk")

    return render(request, "dashboard/sales.html", {
        "sales": sales
    })


def sale_create(request):
    form = SaleForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("sale_list")

    return render(request, "dashboard/sale_form.html", {
        "form": form,
        "title": "Add Sale"
    })


def sale_edit(request, pk):
    sale = get_object_or_404(Sale, pk=pk)
    form = SaleForm(request.POST or None, instance=sale)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("sale_list")

    return render(request, "dashboard/sale_form.html", {
        "form": form,
        "title": "Edit Sale"
    })


def sale_delete(request, pk):
    sale = get_object_or_404(Sale, pk=pk)

    if request.method == "POST":
        sale.delete()
        return redirect("sale_list")

    return render(
        request,
        "dashboard/sale_confirm_delete.html",
        {"sale": sale}
    )


# Expense Management

def expense_list(request):
    expenses = Expense.objects.select_related(
        "event"
    ).order_by("-date", "-pk")

    return render(request, "dashboard/expenses.html", {
        "expenses": expenses
    })


def expense_create(request):
    form = ExpenseForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("expense_list")

    return render(request, "dashboard/expense_form.html", {
        "form": form,
        "title": "Add Expense"
    })


def expense_edit(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    form = ExpenseForm(request.POST or None, instance=expense)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("expense_list")

    return render(request, "dashboard/expense_form.html", {
        "form": form,
        "title": "Edit Expense"
    })


def expense_delete(request, pk):
    expense = get_object_or_404(Expense, pk=pk)

    if request.method == "POST":
        expense.delete()
        return redirect("expense_list")

    return render(
        request,
        "dashboard/expense_confirm_delete.html",
        {"expense": expense}
    )


# Checkpoint 5: Financial Summary

def financial_summary(request):
    events = Event.objects.all().order_by(
        "event_date", "name"
    )

    selected_event = None
    event_id = request.GET.get("event", "")

    if event_id:
        try:
            event_pk = int(event_id)
        except ValueError:
            raise Http404("Invalid event ID")

        selected_event = get_object_or_404(
            Event, pk=event_pk
        )

    totals = calculate_finances(selected_event)
    event_summaries = []

    for event in events:
        event_totals = calculate_finances(event)

        event_summaries.append({
            "event": event,
            "revenue": event_totals["revenue"],
            "expenses": event_totals["expenses"],
            "profit": event_totals["profit"],
        })

    return render(
        request,
        "dashboard/finances.html",
        {
            "events": events,
            "selected_event": selected_event,
            "totals": totals,
            "event_summaries": event_summaries,
        }
    )


# Checkpoint 6: Conditional Search

def search(request):
    fields = (
        "type", "q", "category", "status",
        "date_from", "date_to",
        "deadline_from", "deadline_to"
    )

    filters = {
        name: request.GET.get(name, "").strip()
        for name in fields
    }

    kind = filters["type"]
    submitted = "type" in request.GET
    errors = []
    results = []

    allowed = {
        "events": (
            "q", "status", "date_from", "date_to",
            "deadline_from", "deadline_to"
        ),
        "menu": ("q", "category"),
        "inventory": ("q", "category"),
        "expenses": ("q", "category", "date_from", "date_to"),
    }

    dates = {}

    if submitted:
        if kind not in allowed:
            errors.append("Choose a valid record type.")

        for field in (
            "date_from", "date_to",
            "deadline_from", "deadline_to"
        ):
            if filters[field]:
                try:
                    dates[field] = parse_date(filters[field])
                except ValueError:
                    dates[field] = None

                if dates[field] is None:
                    errors.append(
                        "Use a valid date in YYYY-MM-DD format."
                    )

        if (
            dates.get("date_from")
            and dates.get("date_to")
            and dates["date_from"] > dates["date_to"]
        ):
            errors.append("Start date must be before end date.")

        if (
            dates.get("deadline_from")
            and dates.get("deadline_to")
            and dates["deadline_from"] > dates["deadline_to"]
        ):
            errors.append(
                "Deadline start must be before deadline end."
            )

        if kind in allowed and not any(
            filters[k] for k in allowed[kind]
        ):
            errors.append("Enter at least one search filter.")

        valid_statuses = {
            key for key, _ in Event.STATUS_CHOICES
        }

        if (
            kind == "events"
            and filters["status"]
            and filters["status"] not in valid_statuses
        ):
            errors.append(
                "Choose a valid application status."
            )

        if not errors:
            term = filters["q"]

            if kind == "events":
                qs = Event.objects.all()

                if term:
                    qs = qs.filter(
                        Q(name__icontains=term)
                        | Q(location__icontains=term)
                    )

                if filters["status"]:
                    qs = qs.filter(
                        application_status=filters["status"]
                    )

                for field, lookup in (
                    ("date_from", "event_date__gte"),
                    ("date_to", "event_date__lte"),
                    ("deadline_from", "application_deadline__gte"),
                    ("deadline_to", "application_deadline__lte"),
                ):
                    if dates.get(field):
                        qs = qs.filter(
                            **{lookup: dates[field]}
                        )

                qs = qs.order_by("event_date", "name")

            elif kind == "menu":
                qs = MenuItem.objects.all()

                if term:
                    qs = qs.filter(
                        Q(name__icontains=term)
                        | Q(description__icontains=term)
                    )

                if filters["category"]:
                    qs = qs.filter(
                        category__icontains=filters["category"]
                    )

                qs = qs.order_by("name")

            elif kind == "inventory":
                qs = InventoryItem.objects.all()

                if term:
                    qs = qs.filter(name__icontains=term)

                if filters["category"]:
                    qs = qs.filter(
                        category__icontains=filters["category"]
                    )

                qs = qs.order_by("name")

            else:
                qs = Expense.objects.select_related("event")

                if term:
                    qs = qs.filter(
                        Q(description__icontains=term)
                        | Q(store__icontains=term)
                    )

                if filters["category"]:
                    qs = qs.filter(
                        category__icontains=filters["category"]
                    )

                if dates.get("date_from"):
                    qs = qs.filter(
                        date__gte=dates["date_from"]
                    )

                if dates.get("date_to"):
                    qs = qs.filter(
                        date__lte=dates["date_to"]
                    )

                qs = qs.order_by("-date", "-pk")

            results = list(qs[:100])

    return render(request, "dashboard/search.html", {
        "filters": filters,
        "search_type": kind,
        "submitted": submitted,
        "errors": errors,
        "results": results,
        "status_choices": Event.STATUS_CHOICES,
    })
