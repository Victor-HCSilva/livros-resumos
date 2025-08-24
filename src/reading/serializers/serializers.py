from rest_framework import serializers
from reading.models import Genre, Author, Artist, Manga, Chapter, Page


# Serializers para modelos simples
class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id', 'name', 'slug']

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ['id', 'name']

class ArtistSerializer(serializers.ModelSerializer):
    class Meta:
        model = Artist
        fields = ['id', 'name']

# --- Serializers para os modelos principais com aninhamento ---

class PageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Page
        fields = ['id', 'page_number', 'image']

class ChapterSerializer(serializers.ModelSerializer):
    # 'pages' será uma lista de todas as páginas do capítulo
    pages = PageSerializer(many=True, read_only=True)

    class Meta:
        model = Chapter
        fields = ['id', 'manga', 'chapter_number', 'title', 'release_date', 'pages']


class MangaSerializer(serializers.ModelSerializer):
    # Representação aninhada para leitura (GET)
    # Usamos o 'slug' para o campo de gênero para uma representação mais limpa
    genres = serializers.SlugRelatedField(
        many=True,
        slug_field='name',
        queryset=Genre.objects.all()
    )
    author = AuthorSerializer(read_only=True)
    artist = ArtistSerializer(read_only=True)

    # Para escrita (POST, PUT), esperamos receber apenas os IDs
    author_id = serializers.PrimaryKeyRelatedField(
        queryset=Author.objects.all(), source='author', write_only=True
    )
    artist_id = serializers.PrimaryKeyRelatedField(
        queryset=Artist.objects.all(), source='artist', write_only=True
    )

    # Contagem de favoritos
    favorited_count = serializers.SerializerMethodField()

    class Meta:
        model = Manga
        fields = [
            'id', 'title', 'alternative_titles', 'author', 'artist',
            'author_id', 'artist_id', 'description', 'cover_image',
            'status', 'release_year', 'genres', 'favorited_count',
            'created_at', 'updated_at'
        ]

    def get_favorited_count(self, obj):
        # 'obj' é a instância do Manga
        return obj.favorited_by.count()


class MangaListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Manga
        fields = ['id', 'title', 'slug', 'cover_image'] 



class MangaListSerializer(MangaSerializer):
    class Meta:
        model = Manga
        fields = [
            'id', 'title', 'cover_image', 'author', 'artist',
            'status', 'favorited_count', 'slug'
        ]


# Serializer para o detalhe do mangá, que inclui a lista de capítulos
class MangaDetailSerializer(MangaSerializer):
    # Usamos uma versão simplificada do ChapterSerializer para a lista
    chapters = ChapterSerializer(many=True, read_only=True)

    class Meta:
        model = Manga
        # Herdamos os campos do MangaSerializer e adicionamos os capítulos
        fields = MangaSerializer.Meta.fields + ['chapters']
