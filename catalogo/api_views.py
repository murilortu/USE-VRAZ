from rest_framework import generics
from rest_framework.response import Response
from .models import Produto
from .serializers import ProdutoSerializer


class ProdutoListAPI(generics.ListAPIView):
    serializer_class = ProdutoSerializer

    def get_queryset(self):
        queryset = Produto.objects.filter(ativo=True)
        categoria = self.request.query_params.get('categoria')
        if categoria:
            queryset = queryset.filter(categoria=categoria)
        return queryset


class ProdutoDetalheAPI(generics.RetrieveAPIView):
    serializer_class = ProdutoSerializer
    lookup_field = 'slug'
    queryset = Produto.objects.filter(ativo=True)