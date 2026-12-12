from django.urls import path

from core import views

urlpatterns = [
    path("meteo/", views.meteo, name="meteo"),
]
