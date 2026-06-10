from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from django.http import JsonResponse
from catalogo.models import Produto


class Carrinho:
    def __init__(self, request):
        self.session = request.session
        carrinho = self.session.get('carrinho')
        if not carrinho:
            carrinho = self.session['carrinho'] = {}
        self.carrinho = carrinho

    def adicionar(self, produto, quantidade=1):
        produto_id = str(produto.id)
        if produto_id not in self.carrinho:
            self.carrinho[produto_id] = {
                'quantidade': 0,
                'preco': str(produto.preco),
                'nome': produto.nome,
                'slug': produto.slug,
            }
        self.carrinho[produto_id]['quantidade'] += quantidade
        self.salvar()

    def remover(self, produto):
        produto_id = str(produto.id)
        if produto_id in self.carrinho:
            del self.carrinho[produto_id]
            self.salvar()

    def salvar(self):
        self.session.modified = True

    def __iter__(self):
        produto_ids = self.carrinho.keys()
        produtos = Produto.objects.filter(id__in=produto_ids)
        carrinho = self.carrinho.copy()
        for produto in produtos:
            carrinho[str(produto.id)]['produto'] = produto
        for item in carrinho.values():
            item['preco_total'] = float(item['preco']) * item['quantidade']
            yield item

    def total(self):
        return sum(
            float(item['preco']) * item['quantidade']
            for item in self.carrinho.values()
        )

    def quantidade_total(self):
        return sum(item['quantidade'] for item in self.carrinho.values())


def carrinho_detalhe(request):
    carrinho = Carrinho(request)
    return render(request, 'carrinho/carrinho.html', {'carrinho': carrinho})


@require_POST
def adicionar(request, produto_id):
    carrinho = Carrinho(request)
    produto = get_object_or_404(Produto, id=produto_id)
    quantidade = int(request.POST.get('quantidade', 1))
    carrinho.adicionar(produto, quantidade)
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({
            'total': carrinho.quantidade_total(),
            'mensagem': f'{produto.nome} adicionado ao carrinho!'
        })
    return redirect('carrinho:detalhe')


@require_POST
def remover(request, produto_id):
    carrinho = Carrinho(request)
    produto = get_object_or_404(Produto, id=produto_id)
    carrinho.remover(produto)
    return redirect('carrinho:detalhe')