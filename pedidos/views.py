from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.conf import settings
import mercadopago
from .models import Pedido


@login_required
def lista_pedidos(request):
    pedidos = Pedido.objects.filter(usuario=request.user)
    return render(request, 'pedidos/lista.html', {'pedidos': pedidos})


@login_required
def detalhe_pedido(request, pedido_id):
    pedido = get_object_or_404(Pedido, id=pedido_id, usuario=request.user)
    return render(request, 'pedidos/detalhe.html', {'pedido': pedido})


@login_required
def criar_pedido(request):
    from carrinho.views import Carrinho
    carrinho = Carrinho(request)
    if request.method == 'POST':
        pedido = Pedido.objects.create(
            usuario=request.user,
            total=carrinho.total(),
        )
        for item in carrinho:
            pedido.itens.create(
                produto=item['produto'],
                preco=item['preco'],
                quantidade=item['quantidade'],
            )
        del request.session['carrinho']
        return redirect('pedidos:pagamento', pedido_id=pedido.id)
    return render(request, 'pedidos/criar.html', {'carrinho': carrinho})


@login_required
def pagamento(request, pedido_id):
    pedido = get_object_or_404(Pedido, id=pedido_id, usuario=request.user)
    return render(request, 'pedidos/pagamento.html', {'pedido': pedido})


@login_required
@require_http_methods(['POST'])
def processar_pagamento(request, pedido_id):
    pedido = get_object_or_404(Pedido, id=pedido_id, usuario=request.user)
    metodo = request.POST.get('metodo')
    
    if metodo not in ['pix', 'cartao']:
        return JsonResponse({'erro': 'Método inválido'}, status=400)
    
    # Inicializar MercadoPago
    sdk = mercadopago.SDK(settings.MERCADOPAGO_ACCESS_TOKEN)
    
    # Criar preferência de pagamento
    preference_data = {
        'items': [
            {
                'title': f'Pedido #{pedido.id} - Use-Vras',
                'quantity': 1,
                'unit_price': float(pedido.total),
                'currency_id': 'BRL',
            }
        ],
        'payer': {
            'email': pedido.usuario.email,
            'first_name': pedido.usuario.first_name or pedido.usuario.username,
        },
        'back_urls': {
            'success': request.build_absolute_uri(f'/pedidos/{pedido.id}/sucesso/'),
            'failure': request.build_absolute_uri(f'/pedidos/{pedido.id}/erro/'),
            'pending': request.build_absolute_uri(f'/pedidos/{pedido.id}/pendente/'),
        },
    }
    
    # Se for PIX, especificar
    if metodo == 'pix':
        preference_data['payment_methods'] = {
            'excluded_payment_methods': [{'id': 'ticket'}],
            'excluded_payment_types': [{'id': 'ticket'}],
        }
    
    try:
        result = sdk.preference().create(preference_data)
        
        # Verificar se a requisição foi bem-sucedida
        if result.get('status') not in [200, 201]:
            error_msg = result.get('response', {}).get('message', 'Erro desconhecido')
            return JsonResponse({'erro': f'Erro MercadoPago: {error_msg}'}, status=500)
        
        preference = result.get('response', {})
        
        # Salvar o ID da preferência no pedido
        pedido.mercadopago_id = preference.get('id')
        pedido.metodo_pagamento = metodo
        pedido.endereco = request.POST.get('endereco', '')
        pedido.save()
        
        # Retornar o link de checkout (usar sandbox para testes)
        init_point = preference.get('sandbox_init_point') or preference.get('init_point')
        if init_point:
            return redirect(init_point)
        else:
            return JsonResponse({'erro': 'Erro ao gerar link de pagamento'}, status=500)
    except Exception as e:
        import traceback
        traceback.print_exc()
        return JsonResponse({'erro': f'Erro: {str(e)}'}, status=500)


@login_required
def pagamento_sucesso(request, pedido_id):
    pedido = get_object_or_404(Pedido, id=pedido_id, usuario=request.user)
    pedido.status = 'pago'
    pedido.save()
    return render(request, 'pedidos/sucesso.html', {'pedido': pedido})


@login_required
def pagamento_erro(request, pedido_id):
    pedido = get_object_or_404(Pedido, id=pedido_id, usuario=request.user)
    return render(request, 'pedidos/erro.html', {'pedido': pedido})


@login_required
def pagamento_pendente(request, pedido_id):
    pedido = get_object_or_404(Pedido, id=pedido_id, usuario=request.user)
    return render(request, 'pedidos/pendente.html', {'pedido': pedido})