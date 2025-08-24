from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    picture = models.ImageField(
        upload_to='userprofile_pics/', blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    skills = models.ManyToManyField(
        "posts.Skill",
        through="posts.UserProfileSkill",
        related_name="profiles",
        blank=True,
    )
    profile_picture = models.ImageField(
        upload_to='profile_pics/', blank=True, null=True)
    average_rating = models.FloatField(default=0.0)
    created_at = models.DateTimeField(
        auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        full_name = f"{self.user.first_name} {self.user.last_name}".strip()
        return full_name

    def is_complete(self):
        return bool(
            (self.firstname and self.firstname.strip()) and
            (self.lastname and self.lastname.strip()) and
            (self.bio and self.bio.strip())
        )
