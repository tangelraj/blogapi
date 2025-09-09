from django.urls import path
from .views import (
    BlogPostListCreateAPIView,
    BlogPostRetrieveUpdateDestroyAPIView,
    comments_for_post
)

urlpatterns = [
    path("posts/", BlogPostListCreateAPIView.as_view(), name="post-list-create"),
    path("posts/<int:pk>/", BlogPostRetrieveUpdateDestroyAPIView.as_view(), name="post-detail"),
    path("posts/<int:post_id>/comments/", comments_for_post, name="comments-for-post"),
]
