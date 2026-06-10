from django.db import models


class Categoria(models.Model):
    nome = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    descricao = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'
        ordering = ['nome']

    def __str__(self):
        return self.nome


class Produto(models.Model):
    TEMA_CHOICES = [
        ('dark', 'Dark (preto/azul escuro)'),
        ('blue', 'Blue (azul)'),
        ('light', 'Light (branco/prata)'),
        ('gold', 'Gold (dourado)'),
    ]

    CATEGORIA_CHOICES = [
        ('lancamentos', 'Lançamentos'),
        ('limitadas', 'Edições Limitadas'),
    ]

    nome = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    referencia = models.CharField(max_length=50, blank=True)
    descricao = models.TextField(blank=True)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    preco_antigo = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    badge = models.CharField(max_length=20, blank=True)
    estrelas = models.PositiveSmallIntegerField(default=5)
    avaliacoes = models.PositiveIntegerField(default=0)
    categoria = models.CharField(max_length=20, choices=CATEGORIA_CHOICES, default='lancamentos')
    tema = models.CharField(max_length=10, choices=TEMA_CHOICES, default='dark')
    foto_principal = models.ImageField(upload_to='produtos/', blank=True, null=True)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Produto'
        verbose_name_plural = 'Produtos'
        ordering = ['-criado_em']

    def __str__(self):
        return self.nome

    @property
    def desconto(self):
        if self.preco_antigo and self.preco_antigo > self.preco:
            desconto = ((self.preco_antigo - self.preco) / self.preco_antigo) * 100
            return int(desconto)
        return None


class FotoProduto(models.Model):
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE, related_name='fotos')
    foto = models.ImageField(upload_to='produtos/fotos/')
    ordem = models.PositiveSmallIntegerField(default=0)

    class Meta:
        verbose_name = 'Foto do Produto'
        verbose_name_plural = 'Fotos do Produto'
        ordering = ['ordem']

    def __str__(self):
        return f'Foto {self.ordem} — {self.produto.nome}'


class CorProduto(models.Model):
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE, related_name='cores')
    nome = models.CharField(max_length=50)
    codigo_hex = models.CharField(max_length=7, blank=True)

    class Meta:
        verbose_name = 'Cor do Produto'
        verbose_name_plural = 'Cores do Produto'

    def __str__(self):
        return f'{self.nome} — {self.produto.nome}'