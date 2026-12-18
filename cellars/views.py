
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Cellar


@login_required
def cellar_list(request):
    cellars = Cellar.objects.filter(owner=request.user)

    return render(
        request,
        "cellars/cellar_list.html",
        {"cellars": cellars},
    )
