from django.db import models

class User(models.Model):
    name = models.CharField(max_length=255)
    latitude = models.FloatField()
    longitude = models.FloatField()
    service_radius = models.FloatField()