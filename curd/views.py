from django.shortcuts import render,redirect,get_object_or_404

from .models import product
from .forms import productform

# Create your views here.

def home(request):
    products = product.objects.all()
    return render(request, 'home.html', {'products': products})


# CREATE
def create_product(request):
    form = productform()

    if request.method == 'POST':
        form = productform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')

    return render(request, 'create.html', {'form': form})


# UPDATE


def update_product(request, id):
    
    product1 = get_object_or_404(product, id=id)

    form = productform(instance=product1)

    if request.method == 'POST':
        form = productform(request.POST, instance=product1)
        if form.is_valid():
            form.save()
            return redirect('home')

    return render(request, 'update.html', {'form': form})

# DELETE
def delete_product(request, id):
    product1 = get_object_or_404(product, id=id)

    if request.method == 'POST':
        product1.delete()
        return redirect('home')

    return render(request, 'delete.html', {'product': product1})
