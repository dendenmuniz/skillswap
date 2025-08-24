from django.db import models
from user_profiles.models import UserProfile

class Message(models.Model):
    user_sender = models.ForeignKey(UserProfile, related_name="user_sender", on_delete=models.CASCADE)
    user_receiver = models.ForeignKey(UserProfile, related_name="user_receiver", on_delete=models.CASCADE)
    subject = models.CharField(max_length=255)
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return self.subject