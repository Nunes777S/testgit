from rest_framework import serializers
from django.contrib.auth.hashers import make_password
from .models import Usuario
class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = ['id', 'nome', 'email', 'senha']
        extra_kwargs = {'senha': {'write_only': True}}  # Oculta no GET
    def validate_senha(self, senha):
        return make_password(senha)  
