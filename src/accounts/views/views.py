from rest_framework import generics, permissions
from django.contrib.auth import get_user_model
from accounts.serializers.serializers import UserRegisterSerializer, UserDetailSerializer


CustomUser = get_user_model()

class UserRegisterView(generics.CreateAPIView):
    """
    Endpoint da API para que novos usuários possam se registrar.
    A permissão é `AllowAny` para que qualquer pessoa possa acessar.
    """
    queryset = CustomUser.objects.all()
    permission_classes = (permissions.AllowAny,)
    serializer_class = UserRegisterSerializer


class UserProfileView(generics.RetrieveUpdateAPIView):
    """
    Endpoint da API para que um usuário autenticado possa ver e
    editar seu próprio perfil.
    """
    serializer_class = UserDetailSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        """
        Sobrescreve o método padrão para que a view sempre
        retorne o usuário que está fazendo a requisição (`request.user`).
        """
        return self.request.user
