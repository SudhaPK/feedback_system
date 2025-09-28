from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Feedback
from .serializers import FeedbackSerializer

class FeedbackListCreateView(generics.ListCreateAPIView):
    queryset = Feedback.objects.all().order_by('-created_at')
    serializer_class = FeedbackSerializer

@api_view(['POST'])
def upvote_feedback(request, pk):
    username = request.data.get('username')
    try:
        fb = Feedback.objects.get(pk=pk)
    except Feedback.DoesNotExist:
        return Response({"error": "Feedback not found"}, status=404)

    # case-sensitive distinct username
    if username not in fb.upvotes:
        fb.upvotes.append(username)
        fb.save()

    return Response({"upvote_count": len(fb.upvotes)})

