from django.db import models
from agencies.models import Agency

class DispatchRule(models.Model):

    EMERGENCY_TYPES = [
        ("medical", "Medical Emergency"),
        ("fire", "Fire Outbreak"),
        ("crime", "Crime / Robbery"),
        ("accident", "Road Accident"),
        ("flood", "Flood"),
        ("building", "Building Collapse"),
        ("violence", "Violence"),
        ("other", "Other"),
    ]

    emergency_type = models.CharField(
        max_length=30,
        choices=EMERGENCY_TYPES,
        unique=True,
    )

    primary_agency = models.ForeignKey(
        Agency,
        on_delete=models.CASCADE,
        related_name="primary_dispatch_rules",
    )

    secondary_agency = models.ForeignKey(
        Agency,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="secondary_dispatch_rules",
    )

    auto_assign = models.BooleanField(default=True)

    def __str__(self):
        return self.get_emergency_type_display()