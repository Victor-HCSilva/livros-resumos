from rest_framework import serializers
from django.contrib.auth import get_user_model
from reading.serializers.serializers import MangaListSerializer


# Pega o modelo de usuário ativo (nosso CustomUser)
CustomUser = get_user_model()

class UserRegisterSerializer(serializers.ModelSerializer):
    """
    Serializer para o processo de registro de novos usuários.
    Inclui validação de confirmação de senha.
    """
    # Adicionamos os campos de senha para validação
    password = serializers.CharField(
        write_only=True, required=True, style={'input_type': 'password'}
    )
    password2 = serializers.CharField(
        write_only=True, required=True, label='Confirme a senha'
    )

    class Meta:
        model = CustomUser
        fields = (
            'username', 'email', 'password', 'password2',
            'first_name', 'last_name', 'avatar', 'date_of_birth'
        )

    def validate(self, attrs):
        """
        Verifica se as duas senhas fornecidas são iguais.
        """
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "As senhas não correspondem."})
        return attrs

    def create(self, validated_data):
        """
        Cria e retorna um novo usuário com uma senha hasheada.
        """
        # Remove os campos de senha do dicionário para não passá-los diretamente
        validated_data.pop('password2')
        password = validated_data.pop('password')

        # O método create_user lida com o hashing da senha automaticamente
        user = CustomUser.objects.create_user(**validated_data)

        return user


class UserDetailSerializer(serializers.ModelSerializer):
    """
    Serializer para exibir e atualizar os detalhes do perfil do usuário.
    Não expõe campos sensíveis como a senha.
    """
    # 'favorite_mangas' é o related_name que definimos no modelo Manga.
    # Usamos o MangaListSerializer para mostrar os detalhes dos mangás favoritados.
    favorite_mangas = MangaListSerializer(many=True, read_only=True)

    class Meta:
        model = CustomUser
        fields = (
            'id',
            'username',
            'email',
            'first_name',
            'last_name',
            'avatar',
            'date_of_birth',
            'favorite_mangas'
        )
        # O nome de usuário não deve ser alterado após a criação
        read_only_fields = ('username',)
