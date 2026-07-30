from django.db import models

class Facility(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    phone = models.CharField(max_length=11)

    email = models.EmailField(blank=True)

    facility_type = models.CharField(
        max_length=30,
        choices=[
            ("hospital", "Hospital"),
            ("clinic", "Clinic"), 
            ("pharmacy", "Pharmacy"),
            ("ambulance", "Ambulance Station"),
            ("police", "Police Station"),
            ("fire", "Fire Service"),
            ("rescue", "Rescue Service"),
        ],
        default="hospital",
    )

    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)

    is_available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    


# class Facility(models.Model):
#     name = models.CharField(max_length=100)
#     address = models.TextField()
#     phone = models.CharField(max_length=11)

#     def __str__(self):
#         return self.name