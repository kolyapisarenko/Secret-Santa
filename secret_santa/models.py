from django.db import models
from django.utils import timezone

class Participant(models.Model):
    full_name = models.CharField(max_length=70)
    email = models.EmailField(max_length=254)
    gift_ideas = models.JSONField()

class PartyInfo(models.Model):
    party_name = models.CharField(max_length=100)
    party_date = models.DateField(default=timezone.now)
    party_time = models.TimeField(default=timezone.now)
    party_location = models.CharField(max_length=200)