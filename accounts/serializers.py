from rest_framework import serializers
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Role, User, DriverProfile, Review, UserRatingAggregate


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    roles = serializers.ListField(
        child=serializers.CharField(),
        write_only=True,
        required=False,
        help_text="Список ролей: PASSENGER или DRIVER"
    )

    class Meta:
        model = User
        fields = [
            'username', 'email', 'first_name', 'last_name',
            'phone_number', 'photo', 'password', 'roles'
        ]

    def create(self, validated_data):
        roles_data = validated_data.pop('roles', [])
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email'),
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', ''),
            phone_number=validated_data['phone_number'],
            photo=validated_data.get('photo'),
            password=validated_data['password']
        )

        # назначаем роли
        if roles_data:
            for role_name in roles_data:
                role, _ = Role.objects.get_or_create(name=role_name)
                user.roles.add(role)
        else:
            # по умолчанию PASSENGER
            role, _ = Role.objects.get_or_create(name=Role.ROLE_PASSENGER)
            user.roles.add(role)

        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(username=data['username'], password=data['password'])
        if not user:
            raise serializers.ValidationError("Неверные учетные данные")
        if not user.is_active:
            raise serializers.ValidationError("Аккаунт деактивирован")

        refresh = RefreshToken.for_user(user)
        return {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "phone_number": user.phone_number,
            "roles": [role.name for role in user.roles.all()],
            "access": str(refresh.access_token),
            "refresh": str(refresh),
        }


class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()

    def validate(self, attrs):
        self.token = attrs['refresh']
        return attrs

    def save(self, **kwargs):
        try:
            token = RefreshToken(self.token)
            token.blacklist()
        except Exception:
            self.fail("bad_token")


class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = ['id', 'name']


class DriverProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = DriverProfile
        fields = [
            'id', 'experience', 'car_license', 'car_photo',
            'car_model', 'car_year', 'car_id',
            'is_verified', 'verified_at'
        ]


class UserRatingAggregateSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserRatingAggregate
        fields = ['avg_rating', 'ratings_count', 'last_updated']
        ref_name = "AccountsUserRatingAggregateSerializer"


class ReviewSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField(read_only=True)
    subject = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Review
        fields = ['id', 'author', 'subject', 'rating', 'comment', 'created_at']
        ref_name = "AccountsReviewSerializer"


class UserSerializer(serializers.ModelSerializer):
    roles = RoleSerializer(many=True, read_only=True)
    driver_profile = DriverProfileSerializer(read_only=True)
    rating_aggregate = UserRatingAggregateSerializer(read_only=True)

    class Meta:
        model = User
        fields = [
            'id', 'username', 'email', 'first_name', 'last_name',
            'phone_number', 'photo', 'roles',
            'driver_profile', 'rating_aggregate'
        ]