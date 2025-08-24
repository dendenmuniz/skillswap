from django.db import models
from user_profiles.models import UserProfile


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Skill(models.Model):
    name = models.CharField(max_length=255)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.name
    
class UserProfileSkill(models.Model):
    class TypePosting(models.TextChoices):
        OFFER = 'Offer', 'Offer'
        REQUEST = 'Request', 'Request'

    class TypeAvaliability(models.TextChoices):
        FULL_TIME = 'Full-time', 'Full-time'
        PART_TIME = 'Part-time', 'Part-time'
        WEEKENDS = 'Weekends only', 'Weekends only'
        ON_REQUEST = 'On request', 'On request'
        FLEXIBLE = 'Flexible', 'Flexible'

    profile = models.ForeignKey(
        'user_profiles.UserProfile',  
        on_delete=models.CASCADE,
        related_name='posts'
    )
    skill = models.ForeignKey(
        "posts.Skill",
        on_delete=models.CASCADE,
        related_name="posts",
    )
    description = models.CharField(max_length=500)
    type = models.CharField(choices=TypeAvaliability.choices, default=TypePosting.OFFER)
    avaliability = models.CharField(max_length=30, choices=TypeAvaliability.choices, default=TypeAvaliability.FULL_TIME)
    pitch = models.CharField(max_length=140)
    created_at = models.DateTimeField(
        auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Post"
        verbose_name_plural = "Posts"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.skill} by {self.profile}"
    
class Rating(models.Model):
    class RatingChoice(models.IntegerChoices):
        FIVE = 5
        FOUR = 4
        THREE = 3
        TWO = 2
        ONE = 1
        NONE = 0
    rating_receiver = models.ForeignKey(UserProfileSkill, related_name="rating_receiver", on_delete=models.CASCADE)
    rating = models.IntegerField(choices=RatingChoice.choices, default=RatingChoice.NONE)
    comment = models.TextField()
    rating_sender = models.ForeignKey(UserProfile, related_name="rating_sender", on_delete=models.CASCADE)
    created_at = models.DateTimeField(
        auto_now_add=True)