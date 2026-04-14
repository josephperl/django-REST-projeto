from rest_framework import serializers  # importa a base do DRF para criar serializers
from .models import Note                # importa o modelo que será serializado


class NoteSerializer(serializers.ModelSerializer):
    # ModelSerializer cria automaticamente os campos baseado no modelo
    class Meta:
        model = Note                          # qual modelo será convertido em JSON
        fields = ['id', 'title', 'content']  # quais campos aparecerão no JSON (tag ficou de fora por enquanto)
