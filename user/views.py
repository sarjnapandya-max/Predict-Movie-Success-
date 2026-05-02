from django.shortcuts import render, redirect
from django.http import HttpResponse
from user.models import *
from myadmin.models import *
from django.contrib.auth.models import User
from django.contrib import auth
from django.contrib import messages
from django.core.files.storage import FileSystemStorage
import os
from django.conf import settings
from datetime import datetime, date
import math
from django.db.models import Count
import calendar

# Create your views here.
def dashboard(request):
    id = request.user.id
    print(id)
    result = Movie.objects.all()

    context = {'request': request,'result':result}
    return render(request, 'user/dashboard.html', context)

def home(request):
    context={'active_menu':'active'}
    return render(request, 'user/home.html', context)


def register(request):
    context={}
    return render(request, 'user/register.html', context)

def store(request):
    fname = request.POST['fname']
    lname = request.POST['lname']
    username = request.POST['username']
    password = request.POST['password']
    cpassword = request.POST['cpassword']
    email = request.POST['email']

    gender = request.POST['gender']
    city = request.POST['city']
    phone = request.POST['phone']

    if password == cpassword:
        user = User.objects.create_user(first_name=fname,last_name=lname,email=email,username=username,password=password)

        Register.objects.create(gender=gender,phone=phone,city=city,user_id=user.id)
        return redirect('/user/login/')

    else:
        print('Password and confirm password mismatched')


def login(request):
    context={}
    return render(request, 'user/login.html', context)

def login_check(request):
    username = request.POST['username']
    password = request.POST['password']

    result = auth.authenticate(username=username, password=password)

    if result is None:
        messages.success(request, 'Invalid username or password')
        print('Invalid username or Password ')
        return redirect('/user/login/')

    else:
        auth.login(request, result)
        return redirect('/user/dashboard/')

def logout(request):
    auth.logout(request)
    return redirect('/user/dashboard/')

def change_password(request):
    id = request.user.id
    result = User.objects.get(pk=id)
    context = {'result' : result}
    return render(request, 'user/change_password.html', context)

def spasse(request):
    username = request.user.username

    old_pass = request.POST['old_pass']
    new_pass = request.POST['new_pass']
    rnew_pass = request.POST['rnew_pass']

    if new_pass == rnew_pass:
        user = auth.authenticate(username=username,password=old_pass)
        if user is not None:
            user.set_password(new_pass)
            user.save()
            return redirect('/user/login/')
        else:
            messages.success(request, 'Invalid password')
            print('Invalid Password')
    else:
        print('Password and Confirm Password mismatched')
        
def profile(request):
    id = request.user.id
    result = User.objects.get(pk=id)
    result2 = Register.objects.get(user_id=id)

    context={'result':result, 'result2':result2}
    return render(request, 'user/profile.html', context)


def editprofile(request):
    id = request.user.id
    result = User.objects.get(pk=id)
    result2 = Register.objects.get(user_id=id)

    context={'result':result, 'result2':result2}
    return render(request, 'user/editprofile.html', context)

def updateprofile(request):
    id = request.user.id
    User.objects.get(pk=id)
    Register.objects.get(user_id=id)

    fname = request.POST['fname']
    lname = request.POST['lname']
    username = request.POST['username']
    email = request.POST['email']

    city = request.POST['city']
    gender = request.POST['gender']
    phone = request.POST['phone']

    data = {
        'first_name' : fname,
        'last_name' : lname,
        'email' : email,
        'username' : username
    }
    user = User.objects.update_or_create(pk=id,defaults=data)

    data2 = {
        'city' : city,
        'gender' : gender,
        'phone' : phone
    }
    Register.objects.update_or_create(user_id=id,defaults=data2)

    return redirect('/user/dashboard/')


def contact(request):
    context={}
    return render(request, 'user/contact.html', context)

def contact_us(request):
    name = request.POST['name']
    email = request.POST['email']
    phone = request.POST['phone']
    subject = request.POST['subject']
    message = request.POST['message']

    Contact.objects.create(name=name,email=email,phone=phone,subject=subject,message=message,date=date.today())
    return redirect('/user/contact/')

def rateus(request):
    context={}
    return render(request, 'user/rateus.html', context)

def store_rating(request):
    id = request.user.id
    rating = request.POST['rating']
    message = request.POST['message']

    RateUs.objects.create(rating=rating,message=message,date=date.today(),user_id=id)
    return redirect('/user/rateus/')

def movies(request):
    context = {}
    return render(request, 'user/movies.html', context)

def all_movies(request):
    industry = request.POST['industry']
    print(industry)
    result2 = Movie.objects.all()
    context = {'industry':industry, 'result2':result2}
    return render(request, 'user/all_movies.html', context)

def movie_details(request, id):
    print(id)
    result = Movie.objects.get(pk=id)
    result2 = Song.objects.all()
    result3 = Movie_Rating.objects.filter(movie_id=id)
    # print(result3[0].overall_movie)
    #pie chart
    labels = []
    data = []

    queryset = Movie_Rating.objects.filter(movie_id=id).values('average').annotate(total=Count('user_id')).order_by()

    count = 0
    for c in queryset:
        count = int(c['total']) + int(count)

    print(count)

    for dic in queryset:

        per = int(dic['total']) * 100 / int(count)
        lab = str(dic['average']) + "⭐ - " + str(round(per, 2)) + '% - user'
        # dt = str(dic['total']) + 'user'
        labels.append(lab)
        data.append(dic['total'])


    context = {'result':result, 'result2':result2,'labels' : labels,'data': data,}
    return render(request, 'user/movie_details.html', context)

def rate_movie(request, id):
    print("movie", id)
    result = Movie.objects.get(pk=id)
    context = {'id1':id, 'result':result}
    return render(request, 'user/rate_movie.html', context)

def store_rmovie(request, id):
    id1 = request.user.id
    acting = request.POST['acting']
    song = request.POST['song']
    graphics = request.POST['graphics']
    direction = request.POST['direction']
    overall_movie = request.POST['overall_movie']

    acting = int(acting) + int(song) + int(graphics) + int(direction) + int(overall_movie)
    acting = int(acting)/5
    print('before',acting)

    if acting % 1 > 0.5:
        acting = math.ceil(acting)
    else:
        acting = math.floor(acting)
    print('after',acting)


    Movie_Rating.objects.create(acting=acting,song=song,graphics=graphics,direction=direction,overall_movie=overall_movie,average=acting,movie_id=id,user_id=id1)
    return redirect('/user/movies/')

def pie_chart(request, id):
    labels = []
    data = []


    queryset = Movie_Rating.objects.filter(movie_id=id).values('average').annotate(total=Count('user_id')).order_by()

    count = 0
    for c in queryset:
        count = int(c['total']) + int(count)

    print(count)

    for dic in queryset:

        per = int(dic['total']) * 100 / int(count)
        lab = str(dic['average']) + "⭐ - " + str(round(per, 2)) + '% - user'
        # dt = str(dic['total']) + 'user'
        labels.append(lab)
        data.append(dic['total'])

    context = {
        'labels' : labels,
        'data': data,
    }
    return render(request, 'user/pie_chart.html', context)

def review_analytics(request, id):
    print(id)
    result = Movie.objects.get(pk=id)
    result2 = Song.objects.all()
    context = {'result':result, 'result2':result2}
    return render(request, 'user/review_analytics.html', context)

def about_us(request):

    context = {}
    return render(request, 'user/about_us.html', context)