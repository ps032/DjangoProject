from django.contrib import admin
from .models import Country, Trip


@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    search_fields = ["name"]


@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = ["title", "country", "date"]
    list_filter = ["country", "date"]
    search_fields = ["title", "story"]
