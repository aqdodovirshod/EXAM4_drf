from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone


class Role(models.Model):
    ROLE_PASSENGER = "PASSENGER"
    ROLE_DRIVER = "DRIVER"

    ROLE_CHOICES = [
        (ROLE_PASSENGER, "Passenger"),
        (ROLE_DRIVER, "Driver"),
    ]

    name = models.CharField(max_length=20, choices=ROLE_CHOICES, unique=True)

    def __str__(self):
        return self.name


class User(AbstractUser):
    phone_number = models.CharField(max_length=20, unique=True)
    photo = models.ImageField(upload_to="user_photos/", blank=True, null=True)

    roles = models.ManyToManyField(Role, related_name="users", blank=True)

    def add_role(self, role_name: str):
        role, _ = Role.objects.get_or_create(name=role_name)
        self.roles.add(role)

    def remove_role(self, role_name: str):
        role = Role.objects.filter(name=role_name).first()
        if role:
            self.roles.remove(role)

    def has_role(self, role_name: str) -> bool:
        return self.roles.filter(name=role_name).exists()

    def is_driver(self) -> bool:
        return self.has_role(Role.ROLE_DRIVER)

    def is_passenger(self) -> bool:
        return self.has_role(Role.ROLE_PASSENGER)


class DriverProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="driver_profile")
    experience = models.PositiveIntegerField(help_text="Опыт вождения (лет)")
    car_license = models.CharField(max_length=50)
    car_photo = models.ImageField(upload_to="car_photos/", null=True, blank=True)
    car_model = models.CharField(max_length=100)
    car_year = models.CharField(max_length=4)
    car_id = models.CharField(max_length=50)

    is_verified = models.BooleanField(default=False)
    verified_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} - {self.car_model} ({'Verified' if self.is_verified else 'Not verified'})"


class Review(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reviews_written")
    subject = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reviews_received")
    rating = models.PositiveSmallIntegerField()
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ("author", "subject")

    def __str__(self):
        return f"Review {self.rating}/5 for {self.subject.username} by {self.author.username}"


class UserRatingAggregate(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="rating_aggregate")
    avg_rating = models.DecimalField(max_digits=3, decimal_places=2, default=0)
    ratings_count = models.PositiveIntegerField(default=0)
    last_updated = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.user.username}: {self.avg_rating} ({self.ratings_count} reviews)"