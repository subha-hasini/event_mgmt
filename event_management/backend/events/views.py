from rest_framework import generics, status
from rest_framework.response import Response
from .models import Event, Booking
from .serializers import EventListSerializer, BookingCreateSerializer, BookingSerializer
from django.db.models import Sum


class EventListAPIView(generics.ListAPIView):
serializer_class = EventListSerializer


def get_queryset(self):
qs = Event.objects.all().order_by('start_time')
return qs


def list(self, request, *args, **kwargs):
queryset = self.get_queryset()
# annotate seats_available by computing capacity - confirmed bookings
serialized = []
for ev in queryset:
obj = EventListSerializer(ev).data
obj['seats_available'] = ev.seats_available()
serialized.append(obj)
return Response(serialized)




class EventDetailAPIView(generics.RetrieveAPIView):
queryset = Event.objects.all()
serializer_class = EventListSerializer


def retrieve(self, request, *args, **kwargs):
ev = self.get_object()
data = EventListSerializer(ev).data
data['seats_available'] = ev.seats_available()
return Response(data)




class BookingCreateAPIView(generics.CreateAPIView):
serializer_class = BookingCreateSerializer




class BookingListAPIView(generics.ListAPIView):
serializer_class = BookingSerializer


def get_queryset(self):
qs = Booking.objects.all().order_by('-created_at')
return qs