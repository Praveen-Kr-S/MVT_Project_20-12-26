from django.urls import path
from .views import *

urlpatterns = [
    path("",Hello),
    path("addcustomer/",AddCustomer)
]
