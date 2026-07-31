from django.contrib import admin
from .models import Agency
from .models import Agency, EmergencyRoutingRule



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
    
@admin.register(EmergencyRoutingRule)
class EmergencyRoutingRuleAdmin(admin.ModelAdmin):
    list_display = (
        "emergency_type",
    )

    filter_horizontal = (
        "agencies",
    )