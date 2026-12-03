from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="home"),
    path("contact/", views.contact, name="contact"),
    path("resume/", views.resume_download, name="resume"),
    path("robots.txt", views.robots_txt, name="robots"),
]
