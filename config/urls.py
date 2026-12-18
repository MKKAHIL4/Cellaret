
from django.contrib import admin
from django.urls import path, include


urlpatterns = [
    path("admin/", admin.site.urls),
    #language switching
    path("i18n/", include("django.conf.urls.i18n")),

    # Cellaret account URLs
    path("", include("accounts.urls")),

    # Django built-in authentication URLs
    path("", include("django.contrib.auth.urls")),
    # catalog
    path("catalog/", include("catalog.urls")),

    # Cellar management URLs
    path("cellars/", include("cellars.urls")),
]
