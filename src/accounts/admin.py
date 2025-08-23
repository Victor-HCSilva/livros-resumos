from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.html import format_html
from accounts.models import CustomUser

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    """
    Define a interface de administração para o modelo CustomUser,
    herdando e estendendo a interface padrão do UserAdmin.
    """

    # --- Customização da tela de listagem ---
    list_display = (
        'username',
        'email',
        'first_name',
        'last_name',
        'is_staff',
        'display_avatar' # Adiciona a miniatura do avatar na lista
    )
    list_filter = UserAdmin.list_filter + ('date_of_birth',) # Adiciona filtro por data de nascimento

    # --- Customização da tela de edição (formulário) ---

    # 'fieldsets' organiza os campos na página de edição.
    # Pegamos os fieldsets padrão do UserAdmin e adicionamos uma nova seção.
    fieldsets = UserAdmin.fieldsets + (
        # Adiciona uma nova seção chamada 'Campos Personalizados'
        ('Campos Personalizados', {
            'fields': ('avatar', 'date_of_birth'),
        }),
    )

    # 'add_fieldsets' é usado especificamente para o formulário de criação de um novo usuário.
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Campos Personalizados', {
            'fields': ('avatar', 'date_of_birth'),
        }),
    )

    # --- Métodos personalizados ---

    @admin.action(description='Avatar')
    def display_avatar(self, obj):
        """
        Cria uma tag HTML para exibir a imagem do avatar no admin.
        Retorna 'Sem avatar' se não houver imagem.
        """
        if obj.avatar:
            # Cria uma miniatura com 40px de altura para a lista
            return format_html('<img src="{}" style="height: 40px; border-radius: 5px;" />', obj.avatar.url)
        return "Sem avatar"
