from django.contrib import admin

from .models import ConsultationRequest


@admin.register(ConsultationRequest)
class ConsultationRequestAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "business_name",
        "request_type",
        "email",
        "status",
        "created_at",
    )

    list_filter = (
        "request_type",
        "status",
        "created_at",
    )

    search_fields = (
        "name",
        "business_name",
        "email",
        "message",
    )

    readonly_fields = (
        "created_at",
    )

    ordering = ("-created_at",)