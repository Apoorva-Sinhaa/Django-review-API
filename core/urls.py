from django.urls import path
from .views import (
    RegisterUserView,
    AddReviewView,
    SearchPlacesView,
    PlaceDetailView
)

urlpatterns = [
    path("users/register/", RegisterUserView.as_view(), name="user-register"),
    path("reviews/", AddReviewView.as_view(), name="add-review"),
    path("places/search/", SearchPlacesView.as_view(), name="search-places"),
    path("places/<int:place_id>/", PlaceDetailView.as_view(), name="place-detail"),
]