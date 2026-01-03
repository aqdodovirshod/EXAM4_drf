from rest_framework import generics, permissions
from .models import Trip, Booking, ChatThread, Message, Review, UserRatingAggregate
from .serializers import (
    TripSerializer, BookingSerializer,
    ChatThreadSerializer, MessageSerializer,
    ReviewSerializer, UserRatingAggregateSerializer
)

class TripListCreateView(generics.ListCreateAPIView):
    queryset = Trip.objects.all()
    serializer_class = TripSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(driver=self.request.user)


class TripDetailView(generics.RetrieveAPIView):
    queryset = Trip.objects.all()
    serializer_class = TripSerializer
    permission_classes = [permissions.IsAuthenticated]


class BookingListCreateView(generics.ListCreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        booking = serializer.save(passenger=self.request.user, status="PENDING")
        ChatThread.objects.get_or_create(
            trip=booking.trip,
            driver=booking.trip.driver,
            passenger=booking.passenger
        )



class BookingDetailView(generics.RetrieveAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]


class ChatThreadListView(generics.ListAPIView):
    queryset = ChatThread.objects.all()
    serializer_class = ChatThreadSerializer
    permission_classes = [permissions.IsAuthenticated]


class ChatThreadDetailView(generics.RetrieveAPIView):
    queryset = ChatThread.objects.all()
    serializer_class = ChatThreadSerializer
    permission_classes = [permissions.IsAuthenticated]


class MessageListCreateView(generics.ListCreateAPIView):
    queryset = Message.objects.all()
    serializer_class = MessageSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(sender=self.request.user)


class MessageDetailView(generics.RetrieveAPIView):
    queryset = Message.objects.all()
    serializer_class = MessageSerializer
    permission_classes = [permissions.IsAuthenticated]


class ReviewListCreateView(generics.ListCreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class ReviewDetailView(generics.RetrieveAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticated]


class UserRatingAggregateListView(generics.ListAPIView):
    queryset = UserRatingAggregate.objects.all()
    serializer_class = UserRatingAggregateSerializer
    permission_classes = [permissions.IsAuthenticated]


class UserRatingAggregateDetailView(generics.RetrieveAPIView):
    queryset = UserRatingAggregate.objects.all()
    serializer_class = UserRatingAggregateSerializer
    permission_classes = [permissions.IsAuthenticated]