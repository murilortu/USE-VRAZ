from rest_framework import serializers
from .models import Produto, FotoProduto, CorProduto


class FotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = FotoProduto
        fields = ['id', 'foto', 'ordem']


class CorSerializer(serializers.ModelSerializer):
    class Meta:
        model = CorProduto
        fields = ['id', 'nome', 'codigo_hex']


class ProdutoSerializer(serializers.ModelSerializer):
    fotos = FotoSerializer(many=True, read_only=True)
    cores = CorSerializer(many=True, read_only=True)
    desconto = serializers.IntegerField(read_only=True)

    class Meta:
        model = Produto
        fields = [
            'id', 'nome', 'slug', 'referencia', 'descricao',
            'preco', 'preco_antigo', 'badge', 'estrelas',
            'avaliacoes', 'categoria', 'tema', 'foto_principal',
            'fotos', 'cores', 'desconto', 'ativo', 'criado_em',
        ]