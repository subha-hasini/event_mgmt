
from django.db import models
from django.db.models import Sum
class Event(models.Model):
    title=models.CharField(max_length=200)
    description=models.TextField(blank=True)
    venue=models.CharField(max_length=200,blank=True)
    start_time=models.DateTimeField()
    end_time=models.DateTimeField()
    capacity=models.PositiveIntegerField(default=100)
    price_cents=models.PositiveIntegerField(default=0)
    def __str__(self): return self.title
    def seats_available(self): return max(self.capacity-(self.bookings.filter(status='confirmed').aggregate(Sum('quantity'))['quantity__sum'] or 0),0)
class Booking(models.Model):
    event=models.ForeignKey(Event,on_delete=models.CASCADE,related_name='bookings')
    full_name=models.CharField(max_length=200)
    email=models.EmailField()
    quantity=models.PositiveIntegerField(default=1)
    total_cents=models.PositiveIntegerField()
    status=models.CharField(max_length=20,default='confirmed')
    created_at=models.DateTimeField(auto_now_add=True)
