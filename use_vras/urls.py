from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

admin.site.site_header = 'Use-Vras Administração'
admin.site.site_title = 'Use-Vras Admin'
admin.site.index_title = 'Painel de Controle'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('catalogo.urls')),
    path('carrinho/', include('carrinho.urls')),
    path('pedidos/', include('pedidos.urls')),
    path('pagamentos/', include('pagamentos.urls')),
    path('contas/', include('contas.urls')),
    path('api/', include('catalogo.api_urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)