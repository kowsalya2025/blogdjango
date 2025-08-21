# urls.py 
from rest_framework.routers import DefaultRouter 
from .views import BlogPostViewSet, CommentViewSet 
from django.urls import path, include
 
router = DefaultRouter() 
router.register(r'blog_posts', BlogPostViewSet) 
router.register(r'comments', CommentViewSet) 
 
urlpatterns = [ 
    path('api/', include(router.urls)), 
]