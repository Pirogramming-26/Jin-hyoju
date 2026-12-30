from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Director(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Review(models.Model):
    GENRE_CHOICES = [
        ('Action', 'Action'),
        ('Drama', 'Drama'),
        ('Comedy', 'Comedy'),
        ('Romance', 'Romance'),
        ('SF', 'SF'),
        ('Thriller', 'Thriller'),
    ]

    title = models.CharField(max_length=100)
    year = models.IntegerField()
    director = models.ForeignKey(Director, on_delete=models.CASCADE,related_name='reviews')
    actor = models.CharField(max_length=100)
    genre = models.CharField(max_length=20 , choices=GENRE_CHOICES)
    rating = models.FloatField(validators=[MinValueValidator(0), MaxValueValidator(5)])
    runtime = models.PositiveIntegerField()
    content = models.TextField()

    def __str__(self):
        return self.title

