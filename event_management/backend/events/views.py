from rest_framework import generics
from .models import Event, Booking
from .serializers import EventListSerializer, BookingCreateSerializer, BookingSerializer
class EventListAPIView(generics.ListAPIView): queryset=Event.objects.all(); serializer_class=EventListSerializer
class EventDetailAPIView(generics.RetrieveAPIView): queryset=Event.objects.all(); serializer_class=EventListSerializer
class BookingCreateAPIView(generics.CreateAPIView): serializer_class=BookingCreateSerializer
class BookingListAPIView(generics.ListAPIView): queryset=Booking.objects.all().order_by('-created_at'); serializer_class=BookingSerializer
