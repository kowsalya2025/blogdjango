# views.py
from rest_framework import viewsets
from .models import BlogPost, Comment
from .serializers import BlogPostSerializer, CommentSerializer
from .permissions import IsOwnerOrReadOnly


class BlogPostViewSet(viewsets.ModelViewSet):
    queryset = BlogPost.objects.all().order_by("-created_at")
    serializer_class = BlogPostSerializer
    permission_classes = [IsOwnerOrReadOnly]


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all().order_by("-created_at")
    serializer_class = CommentSerializer
    permission_classes = [IsOwnerOrReadOnly]
