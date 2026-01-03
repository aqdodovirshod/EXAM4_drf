from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import User, Role, DriverProfile, Review, UserRatingAggregate
from .serializers import (
    UserSerializer, RegisterSerializer, LoginSerializer, LogoutSerializer,
    RoleSerializer, DriverProfileSerializer,
    ReviewSerializer, UserRatingAggregateSerializer
)
class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.validated_data, status=status.HTTP_200_OK)


class LogoutView(generics.GenericAPIView):
    serializer_class = LogoutSerializer
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"detail": "Вы успешно вышли"}, status=status.HTTP_200_OK)


class UserListView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]


class UserDetailView(generics.RetrieveAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]


class RoleListView(generics.ListAPIView):
    queryset = Role.objects.all()
    serializer_class = RoleSerializer
    permission_classes = [permissions.IsAdminUser]


class RoleDetailView(generics.RetrieveAPIView):
    queryset = Role.objects.all()
    serializer_class = RoleSerializer
    permission_classes = [permissions.IsAdminUser]


class DriverProfileDetailView(generics.RetrieveUpdateAPIView):
    queryset = DriverProfile.objects.all()
    serializer_class = DriverProfileSerializer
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


class UserRatingAggregateDetailView(generics.RetrieveAPIView):
    queryset = UserRatingAggregate.objects.all()
    serializer_class = UserRatingAggregateSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    
class BecomeDriverView(generics.GenericAPIView):
    serializer_class = DriverProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        user = request.user

        if user.roles.filter(name=Role.ROLE_DRIVER).exists():
            return Response({"detail": "Вы уже являетесь водителем"}, status=status.HTTP_400_BAD_REQUEST)

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        driver_profile = serializer.save(user=user)

        role, _ = Role.objects.get_or_create(name=Role.ROLE_DRIVER)
        user.roles.add(role)

        return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)
