from django.db import models

class Brand(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Car(models.Model):
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name="cars", verbose_name="brend")
    name = models.CharField(max_length=100, verbose_name="nomi")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="narxi")
    year = models.IntegerField(verbose_name="yili")

    def __str__(self):
        return self.name

