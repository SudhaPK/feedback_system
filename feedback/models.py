from django.db import models

# Create your models here.from django.db import models

class Feedback(models.Model):
    username = models.CharField(max_length=100)  # feedback creator
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    upvotes = models.JSONField(default=list)  # store list of usernames who upvoted

    @property
    def upvote_count(self):
        return len(self.upvotes)

    def __str__(self):
        return f"{self.username}: {self.text[:20]}"
