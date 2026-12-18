from django.shortcuts import render
from .models import Beverage

def product_list(request):
    products = Beverage.objects.all()

    return render(request, "home.html", {
        "products": products,
    })
# Create your views here.
