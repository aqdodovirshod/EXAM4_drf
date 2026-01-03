from rest_framework import serializers
from accounts.models import User
from .models import Trip, Booking, ChatThread, Message, Review, UserRatingAggregate


class UserShortSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'phone_number']


class TripSerializer(serializers.ModelSerializer):
    driver = UserShortSerializer(read_only=True)

    class Meta:
        model = Trip
        fields = [
            'id', 'driver', 'from_location', 'to_location',
            'price', 'seat_count', 'seats_available',
            'time_to_go', 'status'
        ]


class BookingSerializer(serializers.ModelSerializer):
    passenger = UserShortSerializer(read_only=True)
    trip = serializers.PrimaryKeyRelatedField(queryset=Trip.objects.all())

    class Meta:
        model = Booking
        fields = [
            'id', 'trip', 'passenger',
            'seat_count', 'status', 'cancel_reason', 'created_at'
        ]
        read_only_fields = ['passenger', 'status', 'cancel_reason', 'created_at']


class ChatThreadSerializer(serializers.ModelSerializer):
    driver = UserShortSerializer(read_only=True)
    passenger = UserShortSerializer(read_only=True)
    trip = TripSerializer(read_only=True)

    class Meta:
        model = ChatThread
        fields = ['id', 'trip', 'driver', 'passenger']


class MessageSerializer(serializers.ModelSerializer):
    sender = UserShortSerializer(read_only=True)
    thread = serializers.PrimaryKeyRelatedField(queryset=ChatThread.objects.all())

    class Meta:
        model = Message
        fields = ['id', 'thread', 'sender', 'message_text', 'sent_at', 'read_at']
        read_only_fields = ['sender', 'sent_at', 'read_at']


class ReviewSerializer(serializers.ModelSerializer):
    author = UserShortSerializer(read_only=True)
    subject = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())
    trip = serializers.PrimaryKeyRelatedField(queryset=Trip.objects.all())

    class Meta:
        model = Review
        fields = ['id', 'author', 'subject', 'trip', 'rating', 'comment', 'created_at']
        read_only_fields = ['author', 'created_at']
        ref_name = "ApiReviewSerializer"


class UserRatingAggregateSerializer(serializers.ModelSerializer):
    user = UserShortSerializer(read_only=True)

    class Meta:
        model = UserRatingAggregate
        fields = ['id', 'user', 'avg_rating', 'ratings_count', 'last_updated']
        ref_name = "ApiUserRatingAggregateSerializer"