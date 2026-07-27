from django.db import models


class Agency(models.Model):

    AGENCY_TYPES = [
        ("hospital", "Hospital"),
        ("fire", "Fire Service"),
        ("police", "Police"),
        ("frsc", "FRSC"),
        ("nema", "NEMA"),
        ("ambulance", "Ambulance"),
        ("other", "Other"),
    ]

    name = models.CharField(max_length=150)

    agency_type = models.CharField(
        max_length=30,
        choices=AGENCY_TYPES,
    )

    phone = models.CharField(max_length=20, blank=True)

    hotline = models.CharField(
        max_length=20,
        blank=True,
    )

    email = models.EmailField(blank=True)

    address = models.CharField(
        max_length=255,
        blank=True,
    )

    active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name