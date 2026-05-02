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
from user import views

urlpatterns = [

    # create_form
    path('dashboard/', views.dashboard, name='dashboard'),
    path('home/', views.home, name='home'),

    path('register/', views.register, name='register'),
    path('store/', views.store, name='store'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('login_check/', views.login_check, name='login_check'),
    path('change_password/', views.change_password, name='change_password'),
    path('spasse/', views.spasse, name='spasse'),
    path('editprofile/', views.editprofile, name='editprofile'),
    path('updateprofile/', views.updateprofile, name='updateprofile'),

    path('contact/', views.contact, name='contact'),
    path('contact_us/', views.contact_us, name='contact_us'),
    
    path('rateus/', views.rateus, name='rateus'),
    path('store_rating/', views.store_rating, name='store_rating'),

    path('movies/', views.movies, name='movies'),
    path('all_movies/', views.all_movies, name='all_movies'),
    path('movie_details/<int:id>', views.movie_details, name='movie_details'),
    path('rate_movie/<int:id>', views.rate_movie, name='rate_movie'),
    path('store_rmovie/<int:id>', views.store_rmovie, name='store_rmovie'),
    path('pie_chart/<int:id>', views.pie_chart, name='pie_chart'),
    path('review_analytics/<int:id>', views.review_analytics, name='review_analytics'),

    path('about_us/', views.about_us, name='about_us'),
    path('profile/', views.profile, name='profile'),

]
