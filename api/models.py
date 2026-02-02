from django.db import models

class SportType(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    address = models.CharField(max_length=255)
    image_url = models.URLField(max_length=500)

    def __str__(self):
        return self.name

class Booking(models.Model):
    sport = models.ForeignKey(SportType, on_delete=models.CASCADE)
    user_name = models.CharField(max_length=100)
    booking_time = models.CharField(max_length=10)
    booked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user_name} - {self.sport.name}"