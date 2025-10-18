from celery import shared_task
from django.core.mail import send_mail
from .models import Booking
@shared_task
def send_booking_confirmation(booking_id):
    try: booking=Booking.objects.select_related('event').get(pk=booking_id)
    except Booking.DoesNotExist: return
    send_mail(f'Booking confirmed: {booking.event.title}',f'Thank you {booking.full_name}!','noreply@example.com',[booking.email])
