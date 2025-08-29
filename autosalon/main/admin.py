from django.contrib import admin
from .models import Brand, Car


class CarAdmin(admin.ModelAdmin):
    list_display = ("name", "brand", "price", "year")
    search_fields = ("name",)
    list_filter = ("brand",)
    ordering = ("-year",)


admin.site.register(Brand)
admin.site.register(Car, CarAdmin)

