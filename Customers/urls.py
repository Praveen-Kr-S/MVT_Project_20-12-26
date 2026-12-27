from django.urls import path
from .views import *

urlpatterns = [
    path("",AllCustomers,name="all_customers"),
    path("addcustomer/",AddCustomer,name="add_customer")
]


