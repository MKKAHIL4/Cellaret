
from django.urls import path

from . import views

urlpatterns = [
    path("", views.cellar_list, name="cellar_list"),
]
