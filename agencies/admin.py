from django.contrib import admin
from .models import Agency


@admin.register(Agency)
class AgencyAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "agency_type",
        "phone",
        "active",
    )

    list_filter = (
        "agency_type",
        "active",
    )

    search_fields = (
        "name",
        "phone",
        "hotline",
    )