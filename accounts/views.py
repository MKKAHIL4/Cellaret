
from django.shortcuts import render, redirect

from .forms import RegistrationForm
from catalog.models import Beverage


def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = RegistrationForm()

    return render(request, "accounts/register.html", {"form": form})

def home(request):
    products = Beverage.objects.all()
    return render(request, "home.html", {
        "products": products,
    })

