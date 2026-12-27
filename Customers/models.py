from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    since = models.DateField(null=True)
    age = models.IntegerField(null=True,default=18)

    def __str__(self):
        return f"{self.name}    |    {self.phone}    |   {self.since}   |   {self.age}"
