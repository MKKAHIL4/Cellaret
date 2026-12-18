
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),

    # Cellaret account URLs
    path("", include("accounts.urls")),

    # Django built-in authentication URLs
    path("", include("django.contrib.auth.urls")),

    # Cellar management URLs
    path("cellars/", include("cellars.urls")),
]
