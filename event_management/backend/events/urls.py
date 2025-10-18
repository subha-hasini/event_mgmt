from django.urls import path
from .views import EventListAPIView, EventDetailAPIView, BookingCreateAPIView, BookingListAPIView


urlpatterns = [
path('events/', EventListAPIView.as_view(), name='event-list'),
path('events/<int:pk>/', EventDetailAPIView.as_view(), name='event-detail'),
path('bookings/', BookingCreateAPIView.as_view(), name='booking-create'),
path('bookings/all/', BookingListAPIView.as_view(), name='booking-list'),
]