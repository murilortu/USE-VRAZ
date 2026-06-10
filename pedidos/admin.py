from django.contrib import admin
from .models import Pedido, ItemPedido


class ItemPedidoInline(admin.TabularInline):
    model = ItemPedido
    extra = 0
    readonly_fields = ('produto', 'preco', 'quantidade', 'subtotal')


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'usuario', 'status', 'total', 'criado_em')
    list_filter = ('status',)
    search_fields = ('usuario__email',)
    list_editable = ('status',)
    readonly_fields = ('criado_em', 'atualizado_em')
    inlines = [ItemPedidoInline]