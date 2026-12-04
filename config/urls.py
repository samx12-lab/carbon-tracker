from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    # Use one URL configuration for authentication and application pages.
    path("", include("tracker.urls")),
]
