from django.db import models

class Facility(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    phone = models.CharField(max_length=11)

    def __str__(self):
        return self.name