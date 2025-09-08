from django.db import models

class Voter(models.Model):
    id = models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")

    first_name = models.CharField(max_length=100, null=True)
    last_name = models.CharField(max_length=100, null=True)
    dob = models.CharField(max_length=100, null=True)
    address = models.CharField(max_length=100, null=True)
    town = models.CharField(max_length=100, null=True)
    state = models.CharField(max_length=100, null=True)
    political_party = models.CharField(max_length=100, null=True)
    is_active = models.BooleanField(default=True)
