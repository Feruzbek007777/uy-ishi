from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from .models import Brand, Car


def home(request: HttpRequest):
    brands = Brand.objects.all()
    cars = Car.objects.all()

    context = {
        "brands": brands,
        "cars": cars,
        "title": "Autosalon bosh sahifa"
    }
    return render(request, "main/index.html", context)


def brands(request: HttpRequest):
    brands = Brand.objects.all()
    cars = Car.objects.all()

    context = {
        "brands": brands,
        "cars": cars,
        "title": "Barcha brendlar"
    }
    return render(request, "main/brands.html", context)


def cars(request: HttpRequest):
    brands = Brand.objects.all()
    cars = Car.objects.all()

    context = {
        "brands": brands,
        "cars": cars,
        "title": "Barcha mashinalar"
    }
    return render(request, "main/cars.html", context)


def about(request: HttpRequest):
    return HttpResponse("Bu Autosalon loyihasi haqida sahifa")


def contact(request: HttpRequest):
    return HttpResponse('<a href="https://t.me/madrah1mov">'
                        '<h1>Telegram Account</h1>'
                        '</a>')
