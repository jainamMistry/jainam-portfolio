from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "Jainam Mistry · Portfolio admin"
admin.site.site_title = "Portfolio admin"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("home.urls")),
]

handler404 = "home.views.page_not_found"
