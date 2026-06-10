from django.urls import path
from . import views

app_name = 'pedidos'

urlpatterns = [
    path('', views.lista_pedidos, name='lista'),
    path('<int:pedido_id>/', views.detalhe_pedido, name='detalhe'),
    path('criar/', views.criar_pedido, name='criar'),
    path('<int:pedido_id>/pagamento/', views.pagamento, name='pagamento'),
    path('<int:pedido_id>/processar/', views.processar_pagamento, name='processar'),
    path('<int:pedido_id>/sucesso/', views.pagamento_sucesso, name='sucesso'),
    path('<int:pedido_id>/erro/', views.pagamento_erro, name='erro'),
    path('<int:pedido_id>/pendente/', views.pagamento_pendente, name='pendente'),
]