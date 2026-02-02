from rest_framework import serializers
from .models import SportType, Booking


class SportTypeSerializer(serializers.ModelSerializer):
    """Сериализатор вида спорта (площадки)."""

    class Meta:
        model = SportType
        fields = ('id', 'name', 'price', 'address', 'image_url')


class BookingSerializer(serializers.ModelSerializer):
    """Сериализатор бронирования. sport_name — только для чтения."""

    sport_name = serializers.CharField(source='sport.name', read_only=True)

    class Meta:
        model = Booking
        fields = ('id', 'sport', 'sport_name', 'user_name', 'booking_time', 'booked_at')