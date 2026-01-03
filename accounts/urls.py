from django.urls import path
from .views import (
    RegisterView, LoginView, LogoutView,
    UserListView, UserDetailView,
    RoleListView, RoleDetailView,
    DriverProfileDetailView,
    ReviewListCreateView, ReviewDetailView,
    UserRatingAggregateDetailView, BecomeDriverView
)

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    path('users/', UserListView.as_view(), name='user-list'),
    path('users/<int:pk>/', UserDetailView.as_view(), name='user-detail'),

    path('roles/', RoleListView.as_view(), name='role-list'),
    path('roles/<int:pk>/', RoleDetailView.as_view(), name='role-detail'),

    path('driver-profiles/<int:pk>/', DriverProfileDetailView.as_view(), name='driver-profile-detail'),

    path('reviews/', ReviewListCreateView.as_view(), name='review-list-create'),
    path('reviews/<int:pk>/', ReviewDetailView.as_view(), name='review-detail'),

    path('ratings/<int:pk>/', UserRatingAggregateDetailView.as_view(), name='rating-detail'),
    
    path('become-driver/', BecomeDriverView.as_view(), name='become-driver'),
]