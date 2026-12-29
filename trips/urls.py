from django.urls import path
from . import views

urlpatterns = [
    path("", views.trip_list, name="trip_list"),
    path("trip/<int:pk>/", views.trip_detail, name="trip_detail"),
    path("country/<int:pk>/", views.country_trips, name="country_trips"),
    path("countries/", views.country_list, name="country_list"),
    path("add/", views.trip_add, name="trip_add"),
    path("trip/<int:pk>/edit/", views.trip_edit, name="trip_edit"),
    path("trip/<int:pk>/delete/", views.trip_delete, name="trip_delete"),
]
