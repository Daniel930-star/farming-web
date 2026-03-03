from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

# -------------------------------
# Sensor Data
# -------------------------------
class SensorData(models.Model):
    temperature = models.FloatField(default=0.0)
    humidity = models.FloatField(default=0.0)
    moisture = models.FloatField(default=0.0)
    light = models.FloatField(default=0.0)
    fertilizer_level = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"SensorData {self.created_at}"


# -------------------------------
# Actuator Status
# -------------------------------
class ActuatorStatus(models.Model):
    water_pump = models.BooleanField(default=False)
    mist_sprayer = models.BooleanField(default=False)
    cooling_fan = models.BooleanField(default=False)
    grow_light = models.BooleanField(default=False)
    fertilizer_pump = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Actuators updated at {self.updated_at}"


# -------------------------------
# Control Settings
# -------------------------------
class ControlSettings(models.Model):
    temperature_threshold = models.FloatField(default=30.0)
    humidity_threshold = models.FloatField(default=70.0)
    moisture_threshold = models.FloatField(default=50.0)

    def __str__(self):
        return "Control Settings"

# dashboard/models.py

from django.db import models
from django.contrib.auth.models import User

class DiseaseRecord(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='disease_images/')
    disease_name = models.CharField(max_length=100)
    severity_percentage = models.FloatField()
    temperature = models.FloatField(null=True, blank=True)
    humidity = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.disease_name}"