
import json
import re
from pathlib import Path

from babel.messages.catalog import Catalog
from babel.messages.mofile import write_mo
from babel.messages.pofile import write_po


ROOT = Path(__file__).resolve().parent.parent

TRANSLATIONS = {
    "Food Trailer Management System": "Sistema de gestión de negocios",
    "Food Trailer Management": "Gestión de negocios",
    "Skip to content": "Saltar al contenido",
    "Main navigation": "Navegación principal",
    "Toggle navigation": "Mostrar navegación",
    "Dashboard": "Panel de control",
    "Menu": "Menú",
    "Inventory": "Inventario",
    "Events": "Eventos",
    "Sales": "Ventas",
    "Expenses": "Gastos",
    "Finances": "Finanzas",
    "Search": "Buscar",
    "Language": "Idioma",
    "Apply": "Aplicar",
    "Signed in as": "Sesión iniciada como",
    "Business Settings": "Configuración del negocio",
    "Team": "Equipo",
    "Select business": "Seleccionar negocio",
    "Switch": "Cambiar",
    "Log Out": "Cerrar sesión",
    "Log In": "Iniciar sesión",
    "Log in": "Iniciar sesión",
    "Register Business": "Registrar negocio",
    "Register Your Business": "Registra tu negocio",
    "Business Dashboard": "Panel del negocio",
    "Revenue": "Ingresos",
    "Estimated Profit": "Beneficio estimado",
    "Upcoming Events": "Próximos eventos",
    "Application Deadlines": "Fechas límite de solicitud",
    "Low Inventory": "Inventario bajo",
    "Recent Sales": "Ventas recientes",
    "Recent Expenses": "Gastos recientes",
    "No upcoming events.": "No hay eventos próximos.",
    "No outstanding upcoming deadlines.": "No hay fechas límite pendientes.",
    "No low-stock items.": "No hay productos con existencias bajas.",
    "No sales recorded.": "No hay ventas registradas.",
    "No expenses recorded.": "No hay gastos registrados.",
    "Search Records": "Buscar registros",
    "Full Financial Summary": "Resumen financiero completo",
    "Aladdin's BMS Login": "Inicio de sesión de Aladdin's BMS",
    "Username": "Nombre de usuario",
    "Password": "Contraseña",
    "Invalid username or password.": "Usuario o contraseña incorrectos.",
    "Don't have an account?": "¿No tienes una cuenta?",
    "Need help getting started?": "¿Necesitas ayuda para comenzar?",
    "Request a Consultation or Quote": "Solicitar una consulta o cotización",
    "Owner Account": "Cuenta del propietario",
    "Business Information": "Información del negocio",
    "Create Business Account": "Crear cuenta de negocio",
    "Already registered?": "¿Ya estás registrado?",
    "Menu Management": "Gestión del menú",
    "Menu Items": "Productos del menú",
    "+ Add Menu Item": "+ Añadir producto",
    "Inventory Management": "Gestión del inventario",
    "Inventory Items": "Productos del inventario",
    "+ Add Inventory Item": "+ Añadir producto al inventario",
    "Event List": "Lista de eventos",
    "+ Add Event": "+ Añadir evento",
    "Sales Management": "Gestión de ventas",
    "Recorded Sales": "Ventas registradas",
    "+ Add Sale": "+ Añadir venta",
    "Expense Management": "Gestión de gastos",
    "Recorded Expenses": "Gastos registrados",
    "+ Add Expense": "+ Añadir gasto",
    "Name": "Nombre",
    "Category": "Categoría",
    "Description": "Descripción",
    "Price": "Precio",
    "Quantity": "Cantidad",
    "Unit": "Unidad",
    "Unit Cost": "Costo unitario",
    "Unit Price": "Precio unitario",
    "Total Cost": "Costo total",
    "Payment": "Pago",
    "Date": "Fecha",
    "Event": "Evento",
    "Event Date": "Fecha del evento",
    "Deadline": "Fecha límite",
    "Application Fee": "Tarifa de solicitud",
    "Location": "Ubicación",
    "Status": "Estado",
    "Availability": "Disponibilidad",
    "Actions": "Acciones",
    "Available": "Disponible",
    "Unavailable": "No disponible",
    "Low Stock": "Existencias bajas",
    "In Stock": "En existencia",
    "Edit": "Editar",
    "Delete": "Eliminar",
    "Save": "Guardar",
    "Cancel": "Cancelar",
    "Back": "Volver",
    "None": "Ninguno",
    "Back to Dashboard": "Volver al panel",
    "Search Filters": "Filtros de búsqueda",
    "Record Type": "Tipo de registro",
    "Select a Type": "Seleccionar un tipo",
    "Keyword / Name": "Palabra clave / Nombre",
    "Financial Summary": "Resumen financiero",
    "Total Revenue": "Ingresos totales",
    "Total Expenses": "Gastos totales",
    "Submit Request": "Enviar solicitud",
    "Thank You!": "¡Gracias!",
    "Back to Login": "Volver al inicio de sesión",
    "Support:": "Soporte:",
    "Store / Vendor": "Tienda / Proveedor",
    "Menu Item": "Producto del menú",
    "Rejected": "Rechazado",
    "Applied": "Solicitud enviada",
    "Manage your menu, inventory, events, sales, and expenses in one place.":
        "Gestiona tu menú, inventario, eventos, ventas y gastos en un solo lugar.",
    "Upcoming events, deadlines, inventory, and business activity.":
        "Próximos eventos, fechas límite, inventario y actividad del negocio.",
    "Manage your food, drinks, prices, and availability.":
        "Gestiona tus alimentos, bebidas, precios y disponibilidad.",
    "Track ingredients, supplies, quantities, and low-stock items.":
        "Controla ingredientes, suministros, cantidades y existencias bajas.",
    "Track food and drink sales by payment method.":
        "Registra ventas de alimentos y bebidas por método de pago.",
    "Track ingredients, supplies, fees, and other business expenses.":
        "Controla ingredientes, suministros, tarifas y otros gastos.",
}


LANGUAGE_FORM = """
        <form method="post"
              action="{% url 'set_language' %}"
              class="d-flex flex-wrap align-items-center gap-2">

            {% csrf_token %}

            <input type="hidden"
                   name="next"
                   value="{{ request.path }}">

            <label for="bms-language" class="small">
                {% translate "Language" %}
            </label>

            <select id="bms-language"
                    name="language"
                    class="form-select form-select-sm w-auto">

                <option value="en"
                    {% if LANGUAGE_CODE == "en" or LANGUAGE_CODE == "en-us" %}selected{% endif %}>
                    English
                </option>

                <option value="es"
                    {% if LANGUAGE_CODE == "es" %}selected{% endif %}>
                    Español
                </option>
            </select>

            <button type="submit"
                    class="btn btn-outline-primary btn-sm">
                {% translate "Apply" %}
            </button>

        </form>

"""

ACCESSIBILITY_CSS = """
        /* CP15 accessibility and responsive improvements */

        :focus-visible {
            outline: 3px solid #176b85 !important;
            outline-offset: 3px;
        }

        .navbar :focus-visible {
            outline-color: #ffffff !important;
        }

        #main-content {
            scroll-margin-top: 6rem;
        }

        .navbar-brand {
            white-space: normal;
        }

        .form-control,
        .form-select {
            max-width: 100%;
        }

        .table-responsive {
            overflow-x: auto;
        }

        @media (max-width: 575.98px) {
            .card-body {
                padding: 1rem;
            }

            .page-content {
                overflow-wrap: anywhere;
            }

            .site-footer {
                padding-bottom: 5rem !important;
            }

            #bmsHelpPanel {
                max-height: calc(100dvh - 6rem);
                overflow-y: auto;
            }
        }

        @media (prefers-reduced-motion: reduce) {
            *,
            *::before,
            *::after {
                animation-duration: 0.01ms !important;
                transition-duration: 0.01ms !important;
                scroll-behavior: auto !important;
            }
        }
"""


def translate_text(match):
    original = match.group(1)
    normalized = " ".join(original.split())

    if normalized not in TRANSLATIONS:
        return original

    leading = original[:len(original) - len(original.lstrip())]
    trailing = original[len(original.rstrip()):]

    message = json.dumps(normalized, ensure_ascii=False)

    return leading + "{% translate " + message + " %}" + trailing


def update_templates():
    for app in ("dashboard", "accounts", "support"):
        template_dir = ROOT / app / "templates"

        for path in template_dir.rglob("*.html"):
            # The existing FAQ widget remains English.
            if path.name == "_help_widget.html":
                continue

            original = path.read_text(encoding="utf-8")

            updated = re.sub(
                r"(?<=>)([^<>{}]+)(?=<)",
                translate_text,
                original,
            )

            updated = updated.replace(
                'aria-label="Main navigation"',
                'aria-label="{% translate \'Main navigation\' %}"',
            )

            updated = updated.replace(
                'aria-label="Toggle navigation"',
                'aria-label="{% translate \'Toggle navigation\' %}"',
            )

            updated = updated.replace(
                'aria-label="Select business"',
                'aria-label="{% translate \'Select business\' %}"',
            )

            if path.name == "base.html":
                updated = updated.replace(
                    '<html lang="en">',
                    '<html lang="{{ LANGUAGE_CODE }}">',
                )

                if "get_current_language as LANGUAGE_CODE" not in updated:
                    updated = (
                        "{% load i18n %}\n"
                        "{% get_current_language as LANGUAGE_CODE %}\n"
                        + updated
                    )

                if 'id="bms-language"' not in updated:
                    updated = updated.replace(
                        "{% if request.user.is_authenticated %}",
                        LANGUAGE_FORM
                        + "{% if request.user.is_authenticated %}",
                        1,
                    )

                updated = updated.replace(
                    '<main id="main-content"',
                    '<main id="main-content" tabindex="-1"',
                ) if 'tabindex="-1"' not in updated else updated

                if "CP15 accessibility" not in updated:
                    updated = updated.replace(
                        "</style>",
                        ACCESSIBILITY_CSS + "\n</style>",
                        1,
                    )

                updated = updated.replace(
                    "navbar-expand-lg",
                    "navbar-expand-xxl",
                )

            if (
                "{% load i18n %}" not in updated
                and "{% translate " in updated
            ):
                extends = re.search(
                    r"{%\s*extends.*?%}",
                    updated,
                )

                if extends:
                    end = extends.end()
                    updated = (
                        updated[:end]
                        + "\n{% load i18n %}"
                        + updated[end:]
                    )
                else:
                    updated = "{% load i18n %}\n" + updated

            if updated != original:
                path.write_text(updated, encoding="utf-8")
                print(f"Updated {path.relative_to(ROOT)}")


def create_catalog():
    directory = ROOT / "locale" / "es" / "LC_MESSAGES"
    directory.mkdir(parents=True, exist_ok=True)

    catalog = Catalog(
        locale="es",
        domain="django",
        project="Aladdin's BMS",
        charset="utf-8",
    )

    for english, spanish in TRANSLATIONS.items():
        catalog.add(english, spanish)

    with (directory / "django.po").open("wb") as output:
        write_po(output, catalog)

    with (directory / "django.mo").open("wb") as output:
        write_mo(output, catalog)

    print("Created Spanish translation catalog.")


if __name__ == "__main__":
    update_templates()
    create_catalog()
