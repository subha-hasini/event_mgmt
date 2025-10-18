from django.urls import path
from .views import EventListAPIView, EventDetailAPIView, BookingCreateAPIView, BookingListAPIView
urlpatterns=[path('events/',EventListAPIView.as_view()),path('events/<int:pk>/',EventDetailAPIView.as_view()),path('bookings/',BookingCreateAPIView.as_view()),path('bookings/all/',BookingListAPIView.as_view())]
