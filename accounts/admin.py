from django.contrib import admin
from .models import Role, User, DriverProfile, Review, UserRatingAggregate

admin.site.register(Role)
admin.site.register(User)
admin.site.register(DriverProfile)
admin.site.register(Review)
admin.site.register(UserRatingAggregate)
