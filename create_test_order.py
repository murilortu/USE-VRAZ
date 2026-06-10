#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'use_vras.settings')
django.setup()

from contas.models import Usuario
from pedidos.models import Pedido, ItemPedido
from catalogo.models import Produto

# Get the user
user = Usuario.objects.get(email='maria@example.com')

# Get a product
produto = Produto.objects.first()

# Create an order
pedido = Pedido.objects.create(
    usuario=user,
    total=219.00,
    endereco='',
    metodo_pagamento='pendente'
)

# Add an item
ItemPedido.objects.create(
    pedido=pedido,
    produto=produto,
    preco=219.00,
    quantidade=1
)

print(f'✅ Pedido criado: #{pedido.id}')
print(f'   Usuário: {user.email}')
print(f'   Total: R$ {pedido.total}')
