from django.contrib import admin
from reading.models import Genre, Author, Artist, Manga, Chapter, Page

# -- Inlines: Para editar modelos relacionados na mesma página --

# Permite adicionar/editar Páginas diretamente na página de um Capítulo
class PageInline(admin.TabularInline):
    model = Page
    extra = 1  # Mostra 1 formulário de página extra por padrão
    ordering = ('page_number',) # Ordena as páginas inline

# Permite adicionar/editar Capítulos diretamente na página de um Mangá
class ChapterInline(admin.TabularInline):
    model = Chapter
    extra = 1  # Mostra 1 formulário de capítulo extra por padrão
    show_change_link = True # Adiciona um link para editar o capítulo em sua própria página
    ordering = ('-chapter_number',) # Ordena os capítulos (do mais novo para o mais antigo)

# -- ModelAdmins: Para customizar a aparência de cada modelo no admin --

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    # Preenche o campo 'slug' automaticamente com base no campo 'name'
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',) # Adiciona uma barra de pesquisa para nomes de autores

@admin.register(Artist)
class ArtistAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',) # Adiciona uma barra de pesquisa para nomes de artistas

@admin.register(Manga)
class MangaAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'artist', 'status', 'release_year')
    list_filter = ('status', 'genres') # Adiciona filtros na barra lateral
    search_fields = ('title', 'alternative_titles') # Adiciona uma barra de pesquisa

    # Melhora a interface de seleção para campos ManyToMany
    filter_horizontal = ('genres', 'favorited_by')

    # Adiciona a gestão de capítulos diretamente na página do mangá
    inlines = [ChapterInline]

@admin.register(Chapter)
class ChapterAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'manga', 'release_date')
    list_filter = ('manga__title',) # Permite filtrar capítulos pelo título do mangá
    search_fields = ('title', 'manga__title')

    # Adiciona a gestão de páginas diretamente na página do capítulo
    inlines = [PageInline]

@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'chapter', 'page_number')
    list_filter = ('chapter__manga__title',) # Filtro aninhado: por mangá do capítulo
    search_fields = ('chapter__manga__title',)
    ordering = ('chapter', 'page_number')
