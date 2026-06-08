from django.urls import path
from .views import (
    GenreAPIView, GenreDetailAPIView,
    DirectorAPIView, DirectorDetailAPIView,
    MovieAPIView, MovieDetailAPIView,
    CommentAPIView, CommentDetailAPIView,
)

urlpatterns = [
    path('genres/', GenreAPIView.as_view()),
    path('genres/<int:pk>/', GenreDetailAPIView.as_view()),

    path('directors/', DirectorAPIView.as_view()),
    path('directors/<int:pk>/', DirectorDetailAPIView.as_view()),

    path('movies/', MovieAPIView.as_view()),
    path('movies/<int:pk>/', MovieDetailAPIView.as_view()),
    path('movies/genre/<int:genre_id>/', MovieAPIView.as_view()),

    path('comments/', CommentAPIView.as_view()),
    path('comments/<int:pk>/', CommentDetailAPIView.as_view()),
]