from django.conf import settings
from django.db import models
from agencies.models import Agency


class Alert(models.Model):

    EMERGENCY_CHOICES = [
        ("medical", "Medical Emergency"),
        ("fire", "Fire Outbreak"),
        ("crime", "Crime / Robbery"),
        ("accident", "Road Accident"),
        ("flood", "Flood"),
        ("building", "Building Collapse"),
        ("other", "Other"),
    ]

    STATUS_CHOICES = [
    ("pending", "Pending"),
    ("accepted", "Accepted"),
    ("assigned", "Assigned"),
    ("en_route", "En Route"),
    ("resolved", "Resolved"),
    ("cancelled", "Cancelled"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )

    full_name = models.CharField(max_length=100, blank=True)

    phone = models.CharField(
    max_length=20,
    blank=True,
    help_text="Contact number for anonymous users."
    )

    emergency_type = models.CharField(
        max_length=30,
        choices=EMERGENCY_CHOICES,
        default="other",
    )

    description = models.TextField()

    location = models.CharField(
        max_length=255,
        blank=True,
    )

    latitude = models.DecimalField(
        max_digits=9,
        decimal_places=6,
        null=True,
        blank=True,
    )

    longitude = models.DecimalField(
        max_digits=9,
        decimal_places=6,
        null=True,
        blank=True,
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending",
    )

    accepted_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name="accepted_alerts",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
    )

    accepted_at = models.DateTimeField(
    null=True,
    blank=True,
    help_text="Timestamp when the alert was accepted by a responder."
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    resolved_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    SEVERITY_CHOICES = [
    ("low", "Low"),
    ("medium", "Medium"),
    ("high", "High"),
    ("critical", "Critical"),
    ]
    
    severity = models.CharField(
    max_length=20,
    choices=SEVERITY_CHOICES,
    default="medium",
    )

    assigned_agency = models.ForeignKey(
    Agency,
    on_delete=models.SET_NULL,
    null=True,
    blank=True,
    related_name="alerts",
    )

    assigned_at = models.DateTimeField(
    null=True,
    blank=True,
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        name = self.full_name or (
            self.user.username if self.user else "Anonymous"
        )
        return f"{name} - {self.get_emergency_type_display()} ({self.status})"