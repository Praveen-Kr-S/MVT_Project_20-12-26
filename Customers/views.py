from django.shortcuts import render

def Hello(request):
    return render(request,'home.html')


def AddCustomer(request):
     return render(request,'add_customer.html')