from django.urls import path
from . import views

urlpatterns = [
    path('list-movie', views.list_movie, name='list_movie'),
    path('create-movie', views.create_movie, name='create_movie'),
    path('update-movie/<int:pk>', views.update_movie, name='update_movie'),
    path('delete-movie/<int:pk>', views.delete_movie, name='delete_movie'),
    path('genre/<int:pk>/', views.detail_genre, name='detial_genre')
]