from django.shortcuts import render, redirect
from django.shortcuts import get_object_or_404
from .forms import CustomerForm
from .models import Customer


def customers_list(request):
    customers = Customer.objects.all()
    return render(request, 'customers_list.html', {'customers': customers})






def add_customer(request):
    if request.method == "POST":
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('customers_list')
    else:
        form = CustomerForm()
    return render(request, 'add_customer.html', {'form': form})



def update_customer(request, id):
    customer = get_object_or_404(Customer, id=id)
    if request.method == "POST":
        form = CustomerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            return redirect('customers_list')
    else:
        form = CustomerForm(instance=customer)
    return render(request, 'update_customer.html', {'form': form})



def delete_customer(request, id):
    customer = get_object_or_404(Customer, id=id)
    if request.method == "POST":
        customer.delete()
        return redirect('customers_list')
    return render(request, 'delete_customer.html', {'form': customer})
