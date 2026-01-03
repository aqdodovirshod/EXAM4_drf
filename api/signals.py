from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.db.models import Sum  
from .models import Booking, Trip


@receiver([post_save, post_delete], sender=Booking)
def update_trip_seats(sender, instance, **kwargs):
    trip = instance.trip
    booked_seats = trip.bookings.filter(status="APPROVED").aggregate(Sum("seat_count"))["seat_count__sum"] or 0
    trip.seats_available = trip.seat_count - booked_seats
    trip.save(update_fields=["seats_available"])