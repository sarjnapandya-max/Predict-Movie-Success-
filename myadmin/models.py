from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Movie(models.Model):
	mname = models.CharField(max_length=30)
	mindustry = models.CharField(max_length=30)
	mgenre = models.TextField()
	actors = models.TextField()
	actresses = models.TextField()
	producer = models.TextField()
	director = models.TextField()
	image = models.TextField()
	description = models.TextField()
	release_date = models.DateField()

	class Meta:
		db_table = 'movie'

class Song(models.Model):
	movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
	stitle = models.CharField(max_length=100)
	singer = models.CharField(max_length=100)
	composer = models.CharField(max_length=100)
	lyrics = models.CharField(max_length=100)
	song_file = models.TextField()

	class Meta:
		db_table = 'song'

class Rating(models.Model):
	movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
	site = models.TextField()
	rating = models.CharField(max_length=30)
	votes = models.BigIntegerField()

	class Meta:
		db_table = 'rating'