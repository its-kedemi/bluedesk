
from django.contrib import admin
from .models import Inquiry


@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = (
        "full_name",
        "company_name",
        "business_email",
        "service",
        "created_at",
        "is_contacted",
    )

    list_filter = ("service", "is_contacted", "created_at")

    search_fields = (
        "full_name",
        "company_name",
        "business_email",
        "phone",
    )

    list_editable = ("is_contacted",)

    readonly_fields = ("created_at",)

    ordering = ("-created_at",)
