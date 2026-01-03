from django.urls import path
from .views import (
    TripListCreateView, TripDetailView,
    BookingListCreateView, BookingDetailView,
    ChatThreadListView, ChatThreadDetailView,
    MessageListCreateView, MessageDetailView,
    ReviewListCreateView, ReviewDetailView,
    UserRatingAggregateListView, UserRatingAggregateDetailView
)

urlpatterns = [
    path('trips/', TripListCreateView.as_view(), name='trip-list-create'),
    path('trips/<int:pk>/', TripDetailView.as_view(), name='trip-detail'),

    path('bookings/', BookingListCreateView.as_view(), name='booking-list-create'),
    path('bookings/<int:pk>/', BookingDetailView.as_view(), name='booking-detail'),

    path('chat-threads/', ChatThreadListView.as_view(), name='chat-thread-list'),
    path('chat-threads/<int:pk>/', ChatThreadDetailView.as_view(), name='chat-thread-detail'),

    path('messages/', MessageListCreateView.as_view(), name='message-list-create'),
    path('messages/<int:pk>/', MessageDetailView.as_view(), name='message-detail'),

    path('reviews/', ReviewListCreateView.as_view(), name='review-list-create'),
    path('reviews/<int:pk>/', ReviewDetailView.as_view(), name='review-detail'),

    path('ratings/', UserRatingAggregateListView.as_view(), name='rating-list'),
    path('ratings/<int:pk>/', UserRatingAggregateDetailView.as_view(), name='rating-detail'),
]