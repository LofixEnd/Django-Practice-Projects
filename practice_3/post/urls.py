from django.urls import path
from .views import HomePageView, PostView, CreatePost, EditPost, DeletePost

urlpatterns = [
    path('',HomePageView.as_view(),name='home'),
    path('post/<int:pk>/', PostView.as_view(), name='post_detail'),
    path('post/new/', CreatePost.as_view(), name='add_post'),
    path('post/<int:pk>/edit', EditPost.as_view(), name='edit_post'),
    path('post/<int:pk>/delete', DeletePost.as_view(), name='delete_post')
]
