from django.contrib import admin
from .models import Produto, FotoProduto, CorProduto, Categoria


class FotoProdutoInline(admin.TabularInline):
    model = FotoProduto
    extra = 3


class CorProdutoInline(admin.TabularInline):
    model = CorProduto
    extra = 2


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'referencia', 'preco', 'categoria', 'ativo', 'criado_em')
    list_filter = ('categoria', 'tema', 'ativo')
    search_fields = ('nome', 'referencia', 'descricao')
    prepopulated_fields = {'slug': ('nome',)}
    list_editable = ('ativo',)
    inlines = [FotoProdutoInline, CorProdutoInline]
    fieldsets = (
        ('Informações básicas', {
            'fields': ('nome', 'slug', 'referencia', 'descricao', 'categoria', 'tema', 'ativo')
        }),
        ('Preços', {
            'fields': ('preco', 'preco_antigo', 'badge')
        }),
        ('Avaliações', {
            'fields': ('estrelas', 'avaliacoes')
        }),
        ('Foto principal', {
            'fields': ('foto_principal',)
        }),
    )


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'slug')
    prepopulated_fields = {'slug': ('nome',)}