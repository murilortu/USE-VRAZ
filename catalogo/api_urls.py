from django.urls import path
from . import api_views

urlpatterns = [
    path('produtos/', api_views.ProdutoListAPI.as_view(), name='api_produtos'),
    path('produtos/<slug:slug>/', api_views.ProdutoDetalheAPI.as_view(), name='api_produto_detalhe'),
]