from django.shortcuts import render, get_object_or_404
from .models import Produto


def home(request):
    lancamentos = Produto.objects.filter(
        categoria='lancamentos', ativo=True
    )[:4]
    limitadas = Produto.objects.filter(
        categoria='limitadas', ativo=True
    )[:4]
    context = {
        'lancamentos': lancamentos,
        'limitadas': limitadas,
    }
    return render(request, 'home.html', context)


def catalogo(request):
    produtos = Produto.objects.filter(ativo=True)
    categoria = request.GET.get('categoria')
    if categoria:
        produtos = produtos.filter(categoria=categoria)
    context = {
        'produtos': produtos,
        'categoria_ativa': categoria,
    }
    return render(request, 'catalogo/catalogo.html', context)


def produto_detalhe(request, slug):
    produto = get_object_or_404(Produto, slug=slug, ativo=True)
    relacionados = Produto.objects.filter(
        categoria=produto.categoria, ativo=True
    ).exclude(id=produto.id)[:4]
    context = {
        'produto': produto,
        'relacionados': relacionados,
    }
    return render(request, 'catalogo/produto_detalhe.html', context)