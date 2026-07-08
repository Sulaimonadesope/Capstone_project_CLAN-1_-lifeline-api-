from django.conf import settings
from django.db import models


from django.conf import settings
from django.db import models


class Alert(models.Model):

    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("accepted", "Accepted"),
        ("resolved", "Resolved"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )

    full_name = models.CharField(max_length=100, blank=True)

    phone = models.CharField(max_length=20, blank=True)

    message = models.TextField()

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

    created_at = models.DateTimeField(auto_now_add=True)

    accepted_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="accepted_alerts",
        on_delete=models.SET_NULL,
    )

    resolved_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    def __str__(self):
        if self.user:
            return f"{self.user.username} - {self.status}"
        return f"{self.full_name} - {self.status}"