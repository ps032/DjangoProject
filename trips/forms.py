from django import forms
from .models import Trip


class TripForm(forms.ModelForm):
    class Meta:
        model = Trip
        fields = ["title", "date", "story", "country"]
        widgets = {"date": forms.DateInput(attrs={"type": "date"})}
