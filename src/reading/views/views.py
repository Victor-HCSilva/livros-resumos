# manga/views.py

from rest_framework import viewsets, permissions
from reading.models import Genre, Author, Artist, Manga, Chapter, Page
from reading.serializers.serializers import (
    GenreSerializer, AuthorSerializer, ArtistSerializer,
    MangaSerializer, MangaDetailSerializer, MangaListSerializer,
    ChapterSerializer, PageSerializer
)

# ViewSets para os modelos de suporte
class GenreViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer
    # Permissões podem ser ajustadas (ex: IsAdminUser para criação/edição)
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ArtistViewSet(viewsets.ModelViewSet):
    queryset = Artist.objects.all()
    serializer_class = ArtistSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

# --- ViewSets para os modelos principais ---

class MangaViewSet(viewsets.ModelViewSet):
    queryset = Manga.objects.prefetch_related('genres', 'favorited_by').select_related('author', 'artist').all()

    # Permite que usuários não autenticados leiam, mas apenas autenticados criem/editem
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    # Escolhe um serializer diferente dependendo da ação (list ou retrieve)
    def get_serializer_class(self):
        if self.action == 'list':
            return MangaListSerializer
        # Para 'retrieve' (detalhe), usamos o serializer completo
        return MangaDetailSerializer

class ChapterViewSet(viewsets.ModelViewSet):
    queryset = Chapter.objects.all()
    serializer_class = ChapterSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    # Filtro para permitir buscar capítulos de um mangá específico
    # Ex: /api/chapters/?manga_id=1
    filterset_fields = ['manga']

class PageViewSet(viewsets.ModelViewSet):
    queryset = Page.objects.all()
    serializer_class = PageSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    # Filtro para permitir buscar páginas de um capítulo específico
    # Ex: /api/pages/?chapter_id=5
    filterset_fields = ['chapter']
