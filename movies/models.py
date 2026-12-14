from django.db import models

class Genre(models.Model):

    name = models.CharField(max_length=255)

    def __str__(self):
        return f'{self.name}'

class Movie(models.Model):

    title = models.CharField(max_length=255)
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE, null=True, blank=True, related_name='movies')
    year = models.PositiveIntegerField()
    for_kids = models.BooleanField(default=False)
    duration = models.PositiveIntegerField(default=30)
    rating = models.DecimalField(max_digits=2, decimal_places=1)
    poster = models.ImageField(upload_to='movies/', null=True, blank=True)


    def __str__(self):
        return f'{self.title}, {self.genre.name}'