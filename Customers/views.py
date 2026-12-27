from django.shortcuts import render,redirect
from .forms import CustomerForm
from .models import Customer

def AllCustomers(request):
    customers = Customer.objects.all()
    print(customers)
    return render(request,'all_customers.html',{"customers":customers})


def AddCustomer(request):
     if request.method == "POST":
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('all_customers')

     return render(request,'add_customer.html',{"customer_form":CustomerForm()})