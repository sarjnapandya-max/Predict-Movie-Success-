from django.db import models
from django.contrib.auth.models import User
from myadmin.models import *

# Create your models here.
class Register(models.Model):
	gender = models.CharField(max_length=30)
	phone = models.BigIntegerField()
	city = models.CharField(max_length=30)
	user = models.OneToOneField(User, on_delete=models.CASCADE)

	class Meta:
		db_table = 'register'


class Contact(models.Model):
	name = models.CharField(max_length=30)
	email = models.CharField(max_length=30)
	phone = models.BigIntegerField()
	subject = models.CharField(max_length=255)
	message = models.TextField()
	date = models.DateField()

	class Meta:
		db_table = 'contact'

class RateUs(models.Model):
	rating = models.CharField(max_length=30)
	message = models.TextField()
	date = models.DateField()
	user = models.OneToOneField(User, on_delete=models.CASCADE)

	class Meta:
		db_table = 'rateus'

class Movie_Rating(models.Model):
	movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
	acting = models.BigIntegerField()
	song = models.BigIntegerField()
	graphics = models.BigIntegerField()
	direction = models.BigIntegerField()
	overall_movie = models.BigIntegerField()
	user = models.ForeignKey(User, on_delete=models.CASCADE)
	average = models.BigIntegerField()

	class Meta:
		db_table = 'movie_rating'