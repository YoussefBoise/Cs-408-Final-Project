
from django.contrib import admin
from django.urls import path, include
from dashboard import views
from config.health import health_check

urlpatterns = [
    path("health/", health_check, name="health_check"),
    path("i18n/", include("django.conf.urls.i18n")),
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("support/", include("support.urls")),
    path("", views.home, name="home"),

    # Menu
    path("menu/", views.menu_list, name="menu_list"),
    path("menu/add/", views.menu_create, name="menu_create"),
    path("menu/<int:pk>/", views.menu_detail, name="menu_detail"),
    path("menu/<int:pk>/edit/", views.menu_edit, name="menu_edit"),
    path("menu/<int:pk>/delete/", views.menu_delete, name="menu_delete"),

    # Inventory
    path("inventory/", views.inventory_list, name="inventory_list"),
    path("inventory/add/", views.inventory_create, name="inventory_create"),
    path("inventory/<int:pk>/edit/", views.inventory_edit, name="inventory_edit"),
    path("inventory/<int:pk>/delete/", views.inventory_delete, name="inventory_delete"),

    # Events
    path("events/", views.event_list, name="event_list"),
    path("events/add/", views.event_create, name="event_create"),
    path("events/<int:pk>/", views.event_detail, name="event_detail"),
    path("events/<int:pk>/edit/", views.event_edit, name="event_edit"),
    path("events/<int:pk>/delete/", views.event_delete, name="event_delete"),

    # Sales
    path("sales/", views.sale_list, name="sale_list"),
    path("sales/add/", views.sale_create, name="sale_create"),
    path("sales/<int:pk>/edit/", views.sale_edit, name="sale_edit"),
    path("sales/<int:pk>/delete/", views.sale_delete, name="sale_delete"),

    # Expenses
    path("expenses/", views.expense_list, name="expense_list"),
    path("expenses/add/", views.expense_create, name="expense_create"),
    path("expenses/<int:pk>/edit/", views.expense_edit, name="expense_edit"),
    path("expenses/<int:pk>/delete/", views.expense_delete, name="expense_delete"),

    # Finances
    path("finances/", views.financial_summary, name="financial_summary"),

    # Checkpoint 6: Search
    path("search/", views.search, name="search"),
]
