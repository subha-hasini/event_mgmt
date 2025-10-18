from django.db import models
from django.utils import timezone
from django.core.exceptions import ValidationError


class Event(models.Model):
title = models.CharField(max_length=200)
description = models.TextField(blank=True)
venue = models.CharField(max_length=200, blank=True)
start_time = models.DateTimeField()
end_time = models.DateTimeField()
capacity = models.PositiveIntegerField(default=100)
price_cents = models.PositiveIntegerField(default=0) # price in cents


created_at = models.DateTimeField(auto_now_add=True)
updated_at = models.DateTimeField(auto_now=True)


def __str__(self):
return f"{self.title} ({self.start_time.date()})"


@property
def price(self):
return self.price_cents / 100.0


def seats_available(self):
# sum of confirmed bookings
confirmed = self.bookings.filter(status=Booking.STATUS_CONFIRMED).aggregate(models.Sum('quantity'))['quantity__sum'] or 0
return max(self.capacity - confirmed, 0)


def clean(self):
if self.end_time <= self.start_time:
raise ValidationError("end_time must be after start_time")




class Booking(models.Model):
STATUS_PENDING = 'pending'
STATUS_CONFIRMED = 'confirmed'
STATUS_CANCELLED = 'cancelled'


STATUS_CHOICES = [
(STATUS_PENDING, 'Pending'),
(STATUS_CONFIRMED, 'Confirmed'),
(STATUS_CANCELLED, 'Cancelled'),
]


event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='bookings')
full_name = models.CharField(max_length=200)
email = models.EmailField()
quantity = models.PositiveIntegerField(default=1)
total_cents = models.PositiveIntegerField() # snapshot of price * qty
status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING)
created_at = models.DateTimeField(auto_now_add=True)


class Meta:
indexes = [models.Index(fields=['event', 'status'])]


def __str__(self):
return f"Booking {self.id} for {self.event} ({self.quantity})"