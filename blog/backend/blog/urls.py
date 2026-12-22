
from django.urls import path

from .views import (
    PostListView,
    PostDetailView,
    PostUpdateView
)

urlpatterns = [
    # List and create
    path('posts/', PostListView.as_view(), name='post-list'),

    # Retrieve and delete
    path('posts/<int:pk>/', PostDetailView.as_view(), name='post-detail'),

    # Update and partial update
    path('posts/<int:pk>/update/', PostUpdateView.as_view(), name='post-update'),
]
