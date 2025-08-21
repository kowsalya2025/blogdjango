from rest_framework import serializers
from .models import BlogPost, Comment

# Comment Serializer
class CommentSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField(read_only=True)  # shows username instead of id

    class Meta:
        model = Comment
        fields = ["id", "author", "content", "created_at"]


# BlogPost Serializer with nested comments
class BlogPostSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField(read_only=True)
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = BlogPost
        fields = ["id", "title", "content", "author", "created_at", "updated_at", "comments"]
