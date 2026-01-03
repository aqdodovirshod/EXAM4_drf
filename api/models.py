from django.db import models
from django.utils import timezone
from accounts.models import User


class Trip(models.Model):
    driver = models.ForeignKey(User, on_delete=models.CASCADE, related_name="trips")
    from_location = models.CharField(max_length=255)
    to_location = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    seat_count = models.PositiveIntegerField()
    seats_available = models.PositiveIntegerField()
    time_to_go = models.DateTimeField()

    STATUS_CHOICES = [
        ("DRAFT", "Draft"),
        ("PUBLISHED", "Published"),
        ("CANCELLED", "Cancelled"),
        ("COMPLETED", "Completed"),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="PUBLISHED")

    def __str__(self):
        return f"{self.from_location} → {self.to_location} ({self.driver.username})"


class Booking(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name="bookings")
    passenger = models.ForeignKey(User, on_delete=models.CASCADE, related_name="bookings")
    seat_count = models.PositiveIntegerField()

    STATUS_CHOICES = [
        ("PENDING", "Pending"),
        ("APPROVED", "Approved"),
        ("REJECTED", "Rejected"),
        ("CANCELLED_BY_PASSENGER", "Cancelled by Passenger"),
        ("CANCELLED_BY_DRIVER", "Cancelled by Driver"),
    ]
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default="PENDING")

    cancel_reason = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Booking {self.id} by {self.passenger.username} for Trip {self.trip.id}"


class ChatThread(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name="chat_threads")
    driver = models.ForeignKey(User, on_delete=models.CASCADE, related_name="chat_driver_threads")
    passenger = models.ForeignKey(User, on_delete=models.CASCADE, related_name="chat_passenger_threads")

    class Meta:
        unique_together = ("trip", "driver", "passenger")

    def __str__(self):
        return f"Chat Trip {self.trip.id} ({self.driver.username} ↔ {self.passenger.username})"


class Message(models.Model):
    thread = models.ForeignKey(ChatThread, on_delete=models.CASCADE, related_name="messages")
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name="sent_messages")
    message_text = models.TextField()
    sent_at = models.DateTimeField(default=timezone.now)
    read_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"Message {self.id} from {self.sender.username}"


class Review(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reviews_written_api")
    subject = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reviews_received_api")
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name="reviews")
    rating = models.PositiveSmallIntegerField()
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ("author", "subject", "trip")

    def __str__(self):
        return f"Review {self.rating}/5 for {self.subject.username} by {self.author.username}"


class UserRatingAggregate(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="rating_aggregate_api")
    avg_rating = models.DecimalField(max_digits=3, decimal_places=2, default=0)
    ratings_count = models.PositiveIntegerField(default=0)
    last_updated = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.user.username}: {self.avg_rating} ({self.ratings_count} reviews)"