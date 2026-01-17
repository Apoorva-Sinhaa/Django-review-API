from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Avg
from django.db import IntegrityError


from .models import User, Place, Review
from .serializers import UserSerializer, PlaceSerializer, ReviewSerializer

class RegisterUserView(APIView):
    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class AddReviewView(APIView):
    def post(self, request):
        user_id = request.data.get("user_id")
        place_name = request.data.get("place_name")
        address = request.data.get("address")
        rating = request.data.get("rating")
        review_text = request.data.get("review_text", "")

        if not user_id or not place_name or not address or rating is None:
            return Response(
                {"error": "user_id, place_name, address and rating are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response(
                {"error": "User not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        # Place lookup prioritizes name matching to align with task requirements
        place = Place.objects.filter(name__iexact=place_name).first()
        if not place:
            place = Place.objects.create(
                name=place_name,
                address=address
            )

        try:
            review, created = Review.objects.update_or_create(
                user=user,
                place=place,
                defaults={
                    "rating": rating,
                    "review_text": review_text
                }
            )
        except IntegrityError:
            return Response(
                {"error": "Duplicate review detected"},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            ReviewSerializer(review).data,
            status=status.HTTP_201_CREATED if created else status.HTTP_200_OK
        )


class SearchPlacesView(APIView):
    def get(self, request):
        name = request.query_params.get("name")
        min_rating = request.query_params.get("min_rating")

        places = Place.objects.annotate(
            average_rating=Avg("review__rating")
        )

        if min_rating:
            places = places.filter(average_rating__gte=min_rating)

        if name:
            exact = places.filter(name__iexact=name)
            partial = places.filter(name__icontains=name).exclude(name__iexact=name)
            places = exact | partial

        serializer = PlaceSerializer(places, many=True)
        return Response(serializer.data)


class PlaceDetailView(APIView):
    def get(self, request, place_id):
        user_id = request.query_params.get("user_id")

        try:
            place = Place.objects.annotate(
                average_rating=Avg("review__rating")
            ).get(id=place_id)
        except Place.DoesNotExist:
            return Response(
                {"error": "Place not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        reviews = Review.objects.filter(
            place=place
        ).select_related("user").order_by("-created_at")

        reviews = list(reviews)

      
        if user_id:
            user_review = next(
                (r for r in reviews if str(r.user_id) == str(user_id)),
                None
            )
            if user_review:
                reviews.remove(user_review)
                reviews.insert(0, user_review)

        review_data = []
        for review in reviews:
            review_data.append({
                "rating": review.rating,
                "review_text": review.review_text,
                "user_name": review.user.user_name,
                "created_at": review.created_at
            })

        response_data = {
            "id": place.id,
            "name": place.name,
            "address": place.address,
            "average_rating": place.average_rating,
            "reviews": review_data
        }

        return Response(response_data)
