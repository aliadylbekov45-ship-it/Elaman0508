from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from rest_framework import viewsets
from drf_spectacular.utils import extend_schema, extend_schema_view
from .models import SportType, Booking
from .serializers import SportTypeSerializer, BookingSerializer

ALL_TIMES = [
    "09:00", "10:00", "11:00", "12:00", "13:00", "14:00", "15:00",
    "16:00", "17:00", "18:00", "19:00", "20:00", "21:00",
]

SPORTS_SEED = [
    {"name": "ФУТБОЛ", "price": 3500, "address": "Жибек Жолу",
     "img": "https://images.unsplash.com/photo-1574629810360-7efbbe195018?w=800"},
    {"name": "ВОЛЕЙБОЛ", "price": 1500, "address": "Ахунбаева 155",
     "img": "https://images.unsplash.com/photo-1592656094267-764a4515957e?w=800"},
    {"name": "БАСКЕТБОЛ", "price": 1200, "address": "Ахунбаева 56",
     "img": "https://images.unsplash.com/photo-1546519638-68e109498ffc?w=800"},
]


def _ensure_sports_seed():
    """Создаёт виды спорта в БД только если их ещё нет."""
    if SportType.objects.exists():
        return
    for item in SPORTS_SEED:
        SportType.objects.create(
            name=item["name"],
            price=item["price"],
            address=item["address"],
            image_url=item["img"],
        )


def about(request):
    """Страница «О проекте»."""
    return render(request, 'about.html')


def home(request):
    _ensure_sports_seed()
    sports = list(SportType.objects.all())
    for sport in sports:
        booked = set(Booking.objects.filter(sport=sport).values_list('booking_time', flat=True))
        sport.available_times = [t for t in ALL_TIMES if t not in booked]
    return render(request, 'index.html', {'sports': sports})


def book_sport(request, sport_id):
    if request.method != "POST":
        return redirect('home')
    sport = get_object_or_404(SportType, id=sport_id)
    u_name = (request.POST.get('user_name') or '').strip()
    b_time = request.POST.get('booking_time')
    if not u_name or not b_time:
        messages.error(request, 'Укажите имя и время.')
        return redirect('home')
    if b_time not in ALL_TIMES:
        messages.error(request, 'Недопустимое время.')
        return redirect('home')
    if Booking.objects.filter(sport=sport, booking_time=b_time).exists():
        messages.error(request, f'Время {b_time} уже занято. Выберите другое.')
        return redirect('home')
    Booking.objects.create(sport=sport, user_name=u_name, booking_time=b_time)
    messages.success(request, f'Бронирование на {sport.name} в {b_time} создано. Спасибо, {u_name}!')
    return redirect('home')


@extend_schema_view(
    list=extend_schema(summary='Список видов спорта', description='Все спортивные площадки'),
    retrieve=extend_schema(summary='Один вид спорта по id'),
    create=extend_schema(summary='Создать вид спорта'),
    update=extend_schema(summary='Обновить вид спорта'),
    partial_update=extend_schema(summary='Частично обновить'),
    destroy=extend_schema(summary='Удалить вид спорта'),
)
class SportTypeViewSet(viewsets.ModelViewSet):
    """CRUD для видов спорта (площадок)."""
    queryset = SportType.objects.all()
    serializer_class = SportTypeSerializer


@extend_schema_view(
    list=extend_schema(summary='Список бронирований'),
    retrieve=extend_schema(summary='Одно бронирование по id'),
    create=extend_schema(summary='Создать бронирование'),
    update=extend_schema(summary='Обновить бронирование'),
    partial_update=extend_schema(summary='Частично обновить'),
    destroy=extend_schema(summary='Отменить бронирование'),
)
class BookingViewSet(viewsets.ModelViewSet):
    """CRUD для бронирований."""
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer