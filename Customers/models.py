from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    since = models.DateField(null=True)
    wallet = models.IntegerField(null=True,default=10000)
