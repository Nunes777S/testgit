from rest_framework import serializers
from django.contrib.auth.hashers import make_password
from .models import Transacao

class TransacaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transacao
        fields = '__all__'
    def validate_valor(self, valor):
        if valor <= 0:
            raise serializers.ValidationError('O valor deve ser maior que zero.')
        return valor