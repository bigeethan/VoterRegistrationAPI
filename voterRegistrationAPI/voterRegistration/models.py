from django.db import models

class Voter(models.Model):
    first_name = models.CharField(max_length=100, null=True)
    last_name = models.CharField(max_length=100, null=True)
    dob = models.DateField(null=True)
    address = models.CharField(max_length=100, null=True)
    town = models.CharField(max_length=100, null=True)
    state = models.CharField(max_length=100, null=True)
    political_party = models.CharField(max_length=100, null=True)
    is_active = models.BooleanField(default=True)
