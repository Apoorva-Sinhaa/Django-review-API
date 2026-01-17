from django.db import models

class User(models.Model):
    user_name = models.CharField(max_length=100)
    phone_no = models.CharField(max_length=13, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
  
    def __str__(self):
        return str(self.user_name)
    
class Place(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
  
    def __str__(self):
        return str(self.name)
    class Meta:
        unique_together = ('name', 'address')
    
class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    place = models.ForeignKey(Place, on_delete=models.CASCADE)
    rating = models.IntegerField()
    review_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
  
    def __str__(self):
        return f"Review by {self.user} for {self.place}"
    class Meta:
        unique_together = ('user', 'place')