from django.urls import path
from .views import FeedbackListCreateView, upvote_feedback

urlpatterns = [
    path('feedbacks/', FeedbackListCreateView.as_view()),
    path('feedbacks/<int:pk>/upvote/', upvote_feedback),
]