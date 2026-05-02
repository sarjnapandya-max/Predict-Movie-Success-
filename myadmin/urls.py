"""djtrain URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from myadmin import views

urlpatterns = [

    # create_form
    path('dashboard/', views.dashboard, name='dashboard'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('commonform/', views.commonform, name='commonform'),
    path('commontable/', views.commontable, name='commontable'),
    path('login_check/', views.login_check, name='login_check'),

    path('add_movie/', views.add_movie, name='add_movie'),
    path('all_movies/', views.all_movies, name='all_movies'),
    path('store_movie/', views.store_movie, name='store_movie'),
    path('movie_details/<int:id>', views.movie_details, name='movie_details'),
    path('remove_movie/<int:id>', views.remove_movie, name='remove_movie'),
    path('edit_movie/<int:id>', views.edit_movie, name='edit_movie'),
    path('update_movie/<int:id>', views.update_movie, name='update_movie'),

    path('add_song/', views.add_song, name='add_song'),
    path('store_song/', views.store_song, name='store_song'),
    path('all_songs/', views.all_songs, name='all_songs'),
    path('song_details/<int:id>', views.song_details, name='song_details'),
    path('remove_song/<int:id>', views.remove_song, name='remove_song'),
    path('edit_song/<int:id>', views.edit_song, name='edit_song'),
    path('update_song/<int:id>', views.update_song, name='update_song'),
    
    path('users/', views.users, name='users'),
    path('users_details/<int:id>', views.users_details, name='users_details'),
    path('remove_user/<int:id>', views.remove_user, name='remove_user'),
    path('edit_user/<int:id>', views.edit_user, name='edit_user'),
    path('update_user/<int:id>', views.update_user, name='update_user'),
   
    path('add_rating/', views.add_rating, name='add_rating'),
    path('rating_store/', views.rating_store, name='rating_store'),
    path('all_rating/', views.all_rating, name='all_rating'),
    path('remove_rating/<int:id>', views.remove_rating, name='remove_rating'),
    path('edit_rating/<int:id>', views.edit_rating, name='edit_rating'),
    path('update_rating/<int:id>', views.update_rating, name='update_rating'),

    path('inquiries/', views.inquiries, name='inquiries'),
    path('remove_inquiry/<int:id>', views.remove_inquiry, name='remove_inquiry'),
    path('inquiry_details/<int:id>', views.inquiry_details, name='inquiry_details'),
    # path('edit_inquiry/<int:id>', views.edit_inquiry, name='edit_inquiry'),
    # path('update_inquiry/<int:id>', views.update_inquiry, name='update_inquiry'),

    path('feedbacks/', views.feedbacks, name='feedbacks'),
    path('remove_feedback/<int:id>', views.remove_feedback, name='remove_feedback'),

]
