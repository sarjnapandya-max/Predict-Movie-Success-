from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from myadmin.models import *
from user.models import *
from django.contrib import auth
from django.contrib import messages
from django.core.files.storage import FileSystemStorage
import os
from django.conf import settings
from datetime import datetime, date

# Create your views here.


def dashboard(request):
    user = request.user
    context = {'user': user}
    return render(request, 'myadmin/dashboard.html', context)

def commonform(request):
    context={}
    return render(request, 'myadmin/commonform.html', context)

def commontable(request):
    context={}
    return render(request, 'myadmin/commontable.html', context)

def login(request):
    context={}
    return render(request, 'myadmin/login.html', context)

def login_check(request):
    username = request.POST['username']
    password = request.POST['password']

    result = auth.authenticate(username=username, password=password)

    if result is None:
        messages.success(request, 'Invalid username or password')
        print('Invalid username or password')
        return redirect('/myadmin/login/')

    else:
        auth.login(request, result)
        return redirect('/myadmin/dashboard/')

def logout(request):
    auth.logout(request)
    return redirect('/myadmin/login/')


# user management
def users(request):
    result = User.objects.all()

    context={'result':result}
    return render(request, 'myadmin/users.html', context)

def remove_user(request, id):
    result = User.objects.get(pk=id)
    result2 = Register.objects.get(user_id=id)
    result2.delete()
    result.delete()


    return redirect('/myadmin/users/')

def users_details(request,id):
    id1 = id
    result = User.objects.all()
    result2 = Register.objects.all()

    context={'result':result, 'result2':result2, 'id1':id1}
    return render(request, 'myadmin/users_details.html', context)

def edit_user(request, id):
    result = User.objects.get(pk=id)
    result2 = Register.objects.get(user_id=id)

    context={'result':result, 'result2':result2}
    return render(request, 'myadmin/edit_user.html', context)

def update_user(request, id):
    first_name = request.POST['first_name']
    last_name = request.POST['last_name']
    username = request.POST['username']
    email = request.POST['email']

    gender = request.POST['gender']
    city = request.POST['city']
    phone = request.POST['phone']

    data = {
            'first_name' : first_name,
            'last_name' : last_name,
            'username' : username,
            'email' : email
        }
    user = User.objects.update_or_create(pk=id,defaults=data)

    data2 = {
            'gender' : gender,
            'city' : city,
            'phone' : phone
        }
    Register.objects.update_or_create(user_id=id,defaults=data2)

    return redirect('/myadmin/users/')
#movies
def add_movie(request):
    context={}
    return render(request, 'myadmin/add_movie.html', context)

def store_movie(request):
    mname = request.POST['mname']
    mindustry = request.POST['mindustry']

    mgenre = request.POST.getlist('ch[]')
    ch_string = ','.join(mgenre)

    actors = request.POST['actors']
    actresses = request.POST['actresses']
    director = request.POST['director']
    producer = request.POST['producer']

    image = request.FILES['image']
    myloc = os.path.join(settings.MEDIA_ROOT, 'myadmin')
    obj = FileSystemStorage(location=myloc)
    obj.save(image.name, image)

    description = request.POST['description']
    release_date = request.POST['release_date']

    Movie.objects.create(mname=mname,mindustry=mindustry,mgenre=ch_string,actors=actors,actresses=actresses,director=director,producer=producer,image=image.name,description=description,release_date=release_date)
    return redirect('/myadmin/add_movie/')

def all_movies(request):
    result = Movie.objects.all()

    context={'result':result}
    return render(request, 'myadmin/all_movies.html', context)

def movie_details(request, id):
    id1=id
    result = Movie.objects.all()

    context={'result':result, 'id1':id1}
    return render(request, 'myadmin/movie_details.html', context)

def remove_movie(request, id):
    result = Movie.objects.get(pk=id)
    result.delete()

    return redirect('/myadmin/all_movies/')

def edit_movie(request, id):
    result = Movie.objects.get(pk=id)

    date = Movie.objects.get(pk=id).release_date
    date = date.strftime("%Y-%m-%d")

    movie = Movie.objects.get(pk=id)
    checkbox_list = movie.mgenre.split(',')

    context={'result':result,'date':date,'ch_list':checkbox_list}
    return render(request,'myadmin/edit_movie.html', context)

def update_movie(request, id):
    mname = request.POST['mname']
    mindustry = request.POST['mindustry']

    mgenre = request.POST.getlist('ch[]')
    ch_string = ','.join(mgenre)

    actors = request.POST['actors']
    actresses = request.POST['actresses']
    director = request.POST['director']
    producer = request.POST['producer']

    image = request.FILES['image']
    myloc = os.path.join(settings.MEDIA_ROOT, 'myadmin')
    obj = FileSystemStorage(location=myloc)
    obj.save(image.name, image)

    description = request.POST['description']
    release_date = request.POST['release_date']

    data = {
                'mname' : mname,
                'mindustry': mindustry,
                'mgenre' : ch_string,
                'actors' : actors,
                'actresses' : actresses,
                'director' : director,
                'producer' : producer,
                'image' : image.name,
                'description' : description,
                'release_date' : release_date,


           }
    Movie.objects.update_or_create(pk=id,defaults=data)
    return redirect('/myadmin/all_movies/')

#songs
def add_song(request):
    result = Movie.objects.all()

    context={'result':result}
    return render(request, 'myadmin/add_song.html', context)

def store_song(request):
    movie_name = request.POST['movie_name']
    stitle = request.POST['stitle']
    singer = request.POST['singer']
    composer = request.POST['composer']
    lyrics = request.POST['lyrics']

    song_file = request.FILES['song_file']
    myloc = os.path.join(settings.MEDIA_ROOT, 'myadmin')
    obj = FileSystemStorage(location=myloc)
    obj.save(song_file.name, song_file)

    Song.objects.create(movie_id=movie_name, stitle=stitle, singer=singer, composer=composer, lyrics=lyrics, song_file=song_file.name)
    return redirect('/myadmin/add_song/')

def all_songs(request):
    result = Song.objects.all()
    result2 = Movie.objects.all()

    context = {'result':result, 'result2':result2}
    return render(request, 'myadmin/all_songs.html', context)

def song_details(request, id):
    id1=id
    result = Song.objects.all()

    context={'result':result, 'id1':id1}
    return render(request, 'myadmin/song_details.html', context)

def remove_song(request, id):
    result = Song.objects.get(pk=id)
    result.delete()

    return redirect('/myadmin/all_songs/')

def edit_song(request, id):
    result = Song.objects.get(pk=id)
    result2 = Movie.objects.all()

    context = {'result':result,'result2':result2}
    return render(request, 'myadmin/edit_song.html', context)


def update_song(request, id):
    movie_name = request.POST['movie_name']
    stitle = request.POST['stitle']
    singer = request.POST['singer']
    composer = request.POST['composer']
    lyrics = request.POST['lyrics']

    song_file = request.FILES['song_file']
    myloc = os.path.join(settings.MEDIA_ROOT, 'myadmin')
    obj = FileSystemStorage(location=myloc)
    obj.save(song_file.name, song_file)

    data = {
                'movie_id' : movie_name, 
                'stitle' : stitle,
                'singer' : singer, 
                'composer' : composer,
                'lyrics' : lyrics, 
                'song_file' : song_file.name
      }
    Song.objects.update_or_create(pk=id, defaults=data)
    return redirect('/myadmin/all_songs/')

#rate movie
def add_rating(request):
    result = Movie.objects.all()

    context={'result':result}
    return render(request, 'myadmin/add_rating.html', context)

def rating_store(request):
    movie_name = request.POST['movie_name']
    site = request.POST['site']
    rating = request.POST['rating']
    votes = request.POST['votes']


    Rating.objects.create(movie_id=movie_name, site=site, rating=rating, votes=votes)
    return redirect('/myadmin/add_rating')

def all_rating(request):
    result = Rating.objects.all()
    result2 = Movie.objects.all()

    context = {'result':result, 'result2':result2}
    return render(request, 'myadmin/all_rating.html', context)

def remove_rating(request, id):
    result = Rating.objects.get(pk=id)
    result.delete()

    return redirect('/myadmin/all_rating/')

def edit_rating(request, id):
    result = Rating.objects.get(pk=id)
    result2 = Movie.objects.all()

    context = {'result':result,'result2':result2}
    return render(request, 'myadmin/edit_rating.html', context)

def update_rating(request,id):
    movie_name = request.POST['movie_name']
    site = request.POST['site']
    rating = request.POST['rating']
    votes = request.POST['votes']

    data = {
                'movie_id':movie_name,
                'site':site,
                'rating':rating,
                'votes':votes
              }
    Rating.objects.update_or_create(pk=id, defaults=data)
    return redirect('/myadmin/all_rating')\


#contact us or inquiries
def inquiries(request):
    result = Contact.objects.all()

    context = {'result':result}
    return render(request, 'myadmin/inquiries.html', context)

def remove_inquiry(request, id):
    result = Contact.objects.get(pk=id)
    result.delete()

    return redirect('/myadmin/inquiries/')

def inquiry_details(request, id):
    id1=id
    result = Contact.objects.all()

    context={'result':result, 'id1':id1}
    return render(request, 'myadmin/inquiry_details.html', context)

# def edit_inquiry(request, id):
#     result = Contact.objects.get(pk=id)

#     context = {'result':result}
#     return render(request, 'myadmin/edit_inquiry.html', context)

# def update_inquiry(request, id):
#     name = request.POST['name']
#     email = request.POST['email']
#     phone = request.POST['phone']
#     subject = request.POST['subject']
#     message = request.POST['message']

#     data = {
#                 'name' : name,
#                 'email' : email,
#                 'phone' : phone,
#                 'subject' : subject,
#                 'message' : message
#             }
#     Contact.objects.update_or_create(pk=id, defaults=data)
#     return redirect('/myadmin/inquiries/')

#website feedbacks
def feedbacks(request):
    result = RateUs.objects.all()

    context = {'result':result}
    return render(request, 'myadmin/feedbacks.html', context)

def remove_feedback(request, id):
    result = RateUs.objects.get(pk=id)
    result.delete()

    return redirect('/myadmin/feedbacks/')