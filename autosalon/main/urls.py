from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("brands/", views.brands, name="brands"),
    path("cars/", views.cars, name="cars"),
]


