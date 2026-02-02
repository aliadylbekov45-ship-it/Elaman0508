from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'sports', views.SportTypeViewSet)
router.register(r'bookings', views.BookingViewSet)

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('book/<int:sport_id>/', views.book_sport, name='book_sport'),
    path('api/', include(router.urls)),
]