
from rest_framework import serializers
from django.db import transaction
from .models import Event, Booking
class EventListSerializer(serializers.ModelSerializer):
    seats_available=serializers.SerializerMethodField()
    class Meta: model=Event; fields=['id','title','description','venue','start_time','end_time','capacity','price_cents','seats_available']
    def get_seats_available(self,obj): return obj.seats_available()
class BookingCreateSerializer(serializers.ModelSerializer):
    class Meta: model=Booking; fields=['id','event','full_name','email','quantity']
    def create(self,validated_data):
        with transaction.atomic():
            event=Event.objects.select_for_update().get(pk=validated_data['event'].pk)
            qty=validated_data['quantity']
            if qty>event.seats_available(): raise serializers.ValidationError('No seats left')
            return Booking.objects.create(event=event,full_name=validated_data['full_name'],email=validated_data['email'],quantity=qty,total_cents=qty*event.price_cents,status='confirmed')
class BookingSerializer(serializers.ModelSerializer):
    event=EventListSerializer(read_only=True)
    class Meta: model=Booking; fields=['id','event','full_name','email','quantity','total_cents','status','created_at']
