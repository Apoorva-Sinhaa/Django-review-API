from random import randint, choice
from datetime import timedelta
from django.utils import timezone

from core.models import User, Place, Review

# -------- CREATE USERS --------
users = []
for i in range(5):
    user, _ = User.objects.get_or_create(
        phone_no=f"80000000{i}",
        defaults={
            "user_name": f"SCRIPT_USER_{i}"
        }
    )
    users.append(user)

# -------- CREATE PLACES --------
places = []
for i in range(3):
    place, _ = Place.objects.get_or_create(
        name=f"SCRIPT_PLACE_{i}",
        address=f"SCRIPT_ADDRESS_{i}"
    )
    places.append(place)

# -------- CREATE REVIEWS --------
for place in places:
    used_users = set()
    for _ in range(3):
        user = choice(users)

        # ensure one review per user per place
        if user.id in used_users:
            continue

        Review.objects.get_or_create(
            user=user,
            place=place,
            defaults={
                "rating": randint(1, 5),
                "review_text": "Sample review from script",
                "created_at": timezone.now() - timedelta(days=randint(0, 20))
            }
        )
        used_users.add(user.id)

print("✅ Sample data populated successfully")
