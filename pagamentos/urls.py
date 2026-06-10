from django.urls import path
from . import views

app_name = 'pagamentos'

urlpatterns = [
    path('', views.pagamento, name='pagamento'),
    path('confirmacao/', views.confirmacao, name='confirmacao'),
    path('webhook/', views.webhook, name='webhook'),
]