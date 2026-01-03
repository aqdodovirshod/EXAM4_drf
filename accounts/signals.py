from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.utils import timezone
from django.db.models import Avg  
from .models import Review, UserRatingAggregate


@receiver([post_save, post_delete], sender=Review)
def update_user_rating(sender, instance, **kwargs):
    user = instance.subject
    reviews = Review.objects.filter(subject=user)
    ratings_count = reviews.count()
    avg_rating = reviews.aggregate(Avg("rating"))["rating__avg"] or 0

    aggregate, _ = UserRatingAggregate.objects.get_or_create(user=user)
    aggregate.avg_rating = avg_rating
    aggregate.ratings_count = ratings_count
    aggregate.last_updated = timezone.now()
    aggregate.save()