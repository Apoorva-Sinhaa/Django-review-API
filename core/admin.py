

# Register your models here.
from django.contrib import admin
from .models import User, Place, Review

admin.site.register(User)
admin.site.register(Place)
admin.site.register(Review)