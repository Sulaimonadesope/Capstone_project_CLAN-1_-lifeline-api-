from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    ROLE_CHOICES = [
        ("citizen", "Citizen"),
        ("responder", "Responder"),
        ("admin", "Super Admin"),
    ]

    ORGANIZATION_CHOICES = [
        ("", "---------"),
        ("police", "Police"),
        ("ambulance", "Ambulance"),
        ("fire_service", "Fire Service"),
        ("hospital", "Hospital"),
        ("emergency_management", "Emergency Management"),
    ]

    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=11)
    emergency_contact = models.CharField(max_length=11)

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default="citizen",
    )

    organization = models.CharField(
        max_length=50,
        choices=ORGANIZATION_CHOICES,
        blank=True,
    )

    def __str__(self):
        return self.username