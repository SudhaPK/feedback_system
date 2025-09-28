from rest_framework import serializers
from .models import Feedback

class FeedbackSerializer(serializers.ModelSerializer):
    upvote_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Feedback
        fields = ['id', 'username', 'text', 'created_at', 'upvote_count']
