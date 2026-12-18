"""Root URL configuration."""

from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "Student Task Manager — administration"
admin.site.site_title = "Student Task Manager admin"
admin.site.index_title = "Administration"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("", include("tasks.urls")),
]
