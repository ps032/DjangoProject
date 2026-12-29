from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render
from .forms import TripForm
from .models import Country, Trip


def trip_list(request):
    query = request.GET.get("q", "").strip()
    trips = Trip.objects.select_related("country")
    if query:
        trips = trips.filter(title__icontains=query)
    return render(request, "trips/trip_list.html", {"trips": trips, "query": query})


def trip_detail(request, pk):
    trip = get_object_or_404(Trip.objects.select_related("country"), pk=pk)
    return render(request, "trips/trip_detail.html", {"trip": trip})


def country_trips(request, pk):
    country = get_object_or_404(Country, pk=pk)
    trips = country.trips.all()
    return render(request, "trips/trip_list.html", {"trips": trips, "country": country})


def country_list(request):
    countries = Country.objects.annotate(trip_count=Count("trips")).order_by("name")
    return render(request, "trips/country_list.html", {"countries": countries})


def trip_add(request):
    form = TripForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        trip = form.save()
        return redirect("trip_detail", pk=trip.pk)
    return render(request, "trips/trip_form.html", {"form": form, "heading": "Добави пътуване"})


def trip_edit(request, pk):
    trip = get_object_or_404(Trip, pk=pk)
    form = TripForm(request.POST or None, instance=trip)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("trip_detail", pk=trip.pk)
    return render(request, "trips/trip_form.html", {"form": form, "heading": "Редактирай пътуване", "trip": trip})


def trip_delete(request, pk):
    trip = get_object_or_404(Trip, pk=pk)
    if request.method == "POST":
        trip.delete()
        return redirect("trip_list")
    return render(request, "trips/trip_confirm_delete.html", {"trip": trip})
