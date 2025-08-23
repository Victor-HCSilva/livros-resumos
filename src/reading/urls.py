from django.urls import path, include
from rest_framework.routers import DefaultRouter
from reading.views.views import (
    GenreViewSet, AuthorViewSet, ArtistViewSet,
    MangaViewSet, ChapterViewSet, PageViewSet
)

# O router cuida da geração automática das URLs para os ViewSets
router = DefaultRouter()
router.register(r'genres', GenreViewSet)
router.register(r'authors', AuthorViewSet)
router.register(r'artists', ArtistViewSet)
router.register(r'mangas', MangaViewSet)
router.register(r'chapters', ChapterViewSet)
router.register(r'pages', PageViewSet)

# As URLs da API são determinadas automaticamente pelo router.
urlpatterns = [
    path('', include(router.urls)),
]
