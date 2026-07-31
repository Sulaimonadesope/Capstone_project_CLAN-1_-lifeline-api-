from django.db import models


class Agency(models.Model):

    class AgencyType(models.TextChoices):
        HOSPITAL = "hospital", "Hospital"
        FIRE = "fire", "Fire Service"
        POLICE = "police", "Police"
        FRSC = "frsc", "FRSC"
        NEMA = "nema", "NEMA"
        AMBULANCE = "ambulance", "Ambulance"
        COAST_GUARD = "coast_guard", "Coast Guard"
        OTHER = "other", "Other"

    name = models.CharField(max_length=150, unique=True)

    agency_type = models.CharField(
        max_length=30,
        choices=AgencyType.choices,
    )

    phone = models.CharField(max_length=20, blank=True)

    hotline = models.CharField(max_length=20, blank=True)

    email = models.EmailField(blank=True)

    address = models.CharField(max_length=255)

    city = models.CharField(max_length=100)

    state = models.CharField(max_length=100)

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

    active = models.BooleanField(default=True)

    accepts_auto_dispatch = models.BooleanField(default=True)

    priority = models.PositiveIntegerField(
        default=1,
        help_text="Lower number = higher priority"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["priority", "name"]

    def __str__(self):
        return self.name
    
    
class EmergencyRoutingRule(models.Model):
    """
    Defines which agencies should receive
    a particular emergency type.
    """

    EMERGENCY_TYPES = [
        ("medical", "Medical Emergency"),
        ("fire", "Fire Outbreak"),
        ("crime", "Crime / Robbery"),
        ("accident", "Road Accident"),
        ("flood", "Flood"),
        ("building_collapse", "Building Collapse"),
        ("violence", "Violence"),
        ("other", "Other"),
    ]

    emergency_type = models.CharField(
        max_length=50,
        choices=EMERGENCY_TYPES,
        unique=True,
    )

    agencies = models.ManyToManyField(
        Agency,
        related_name="routing_rules",
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["emergency_type"]
        verbose_name = "Emergency Routing Rule"
        verbose_name_plural = "Emergency Routing Rules"

    def __str__(self):
        return self.get_emergency_type_display()
