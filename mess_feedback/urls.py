from django import forms
from django.shortcuts import render
from django.urls import path

from model.ratings import predict_rating


class RatingForm(forms.Form):
    food_quality = forms.IntegerField(label="Food quality", min_value=1, max_value=5)
    cleanliness = forms.IntegerField(min_value=1, max_value=5)
    quantity = forms.IntegerField(min_value=1, max_value=5)
    taste = forms.IntegerField(min_value=1, max_value=5)


def rating(request):
    form = RatingForm(request.POST if request.method == "POST" else None)
    prediction = predict_rating(form.cleaned_data) if form.is_valid() else None
    return render(request, "rating.html", {"form": form, "prediction": prediction})


urlpatterns = [path("", rating, name="rating")]
