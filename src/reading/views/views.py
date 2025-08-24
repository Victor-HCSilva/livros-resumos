# manga/views.py
from rest_framework import viewsets, permissions, status # Adicione status
from rest_framework.decorators import action # 1. Importe o decorator action
from rest_framework.response import Response # Importe Response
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
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    lookup_field = 'slug' 


    # Escolhe um serializer diferente dependendo da ação (list ou retrieve)
    def get_serializer_class(self):
        if self.action == 'list':
            return MangaListSerializer
        # Para 'retrieve' (detalhe), usamos o serializer completo
        return MangaDetailSerializer
    @action(detail=True, methods=['get'], url_path='chapter/(?P<chapter_number>[^/.]+)')


    def chapter_pages(self, request, slug=None, chapter_number=None):
        """
        Endpoint customizado para retornar as páginas de um capítulo específico de um mangá.
        Acessível via /api/mangas/{slug}/chapter/{chapter_number}/
        """
        try:
            # 1. Pega o objeto do mangá usando o slug da URL
            manga = self.get_object()
            
            # 2. Pega o capítulo específico para este mangá
            chapter = Chapter.objects.get(manga=manga, chapter_number=chapter_number)
            
            # 3. Pega todas as páginas ordenadas para este capítulo
            pages = chapter.pages.all().order_by('page_number')
            
            # 4. Serializa os dados das páginas
            page_serializer = PageSerializer(pages, many=True, context={'request': request})

            # 5. Monta a resposta exatamente como o front-end espera
            response_data = {
                'manga_title': manga.title,
                'chapter_number': str(chapter.chapter_number),
                'pages': page_serializer.data
            }
            return Response(response_data)

        except Manga.DoesNotExist:
            return Response({'error': 'Mangá não encontrado'}, status=status.HTTP_404_NOT_FOUND)
        except Chapter.DoesNotExist:
            return Response({'error': 'Capítulo não encontrado'}, status=status.HTTP_404_NOT_FOUND)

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
