from django.db import models
from django.contrib.auth.models import User
from settings import settings

class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Author(models.Model):
    name = models.CharField(max_length=200, unique=True)

    def __str__(self):
        return self.name


class Artist(models.Model):
    name = models.CharField(max_length=200, unique=True)

    def __str__(self):
        return self.name


class Manga(models.Model):
    STATUS_CHOICES = (
        ('ongoing', 'Em Andamento'),
        ('completed', 'Concluído'),
        ('hiatus', 'Pausado'),
    )
    slug = models.SlugField(max_length=255, unique=True, blank=True)
    title = models.CharField(max_length=255)
    alternative_titles = models.CharField(max_length=255, blank=True)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='mangas_authored')
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE, related_name='mangas_artisted')
    description = models.TextField()
    cover_image = models.ImageField(upload_to='manga_covers/')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    release_year = models.PositiveIntegerField()
    genres = models.ManyToManyField(Genre, related_name='mangas')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    favorited_by = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='favorite_mangas')

    def __str__(self):
        return self.title


class Chapter(models.Model):
    manga = models.ForeignKey(Manga, on_delete=models.CASCADE, related_name='chapters')
    chapter_number = models.DecimalField(max_digits=6, decimal_places=2)
    title = models.CharField(max_length=255, blank=True)
    release_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['chapter_number']

    def __str__(self):
        return f'{self.manga.title} - Capítulo {self.chapter_number}'


class Page(models.Model):
    chapter = models.ForeignKey(Chapter, on_delete=models.CASCADE, related_name='pages')
    page_number = models.PositiveIntegerField()
    image = models.ImageField(upload_to='manga_pages/')

    class Meta:
        ordering = ['page_number']

    def __str__(self):
        return f'Página {self.page_number} de {self.chapter}'
