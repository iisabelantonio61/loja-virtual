from django.db import models

class Produto(models.Model):
    nome = models.CharField(max_length=120)
    descricao = models.TextField(max_length=200)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    peso = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    quantidade_stock = models.IntegerField(default=0)
    data_criacao = models.DateTimeField(auto_now_add=True)
    data_atualizacao = models.DateTimeField(auto_now=True)
    modelo = models.CharField(max_length=30, blank=True, null=True)
    categoria_produto = models.CharField(max_length=30)
    imagem = models.ImageField(upload_to='produtos/', null=True, blank=True)

    def __str__(self):
        return self.nome


class Carrinho(models.Model):
    cliente = models.ForeignKey('Contas.Cliente', on_delete=models.CASCADE, null=True, blank=True)
    valor_total = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    data_criacao = models.DateTimeField(auto_now_add=True)
    data_atualizacao = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Carrinho {self.id} - {self.cliente.nome}"


class ItemCarrinho(models.Model):
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    carrinho = models.ForeignKey(Carrinho, on_delete=models.CASCADE)
    sub_total = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    quantidade_produto = models.IntegerField()

    def __str__(self):
        return f"{self.quantidade_produto}x {self.produto.nome}"


class Encomenda(models.Model):
    cliente = models.ForeignKey('Contas.Cliente', on_delete=models.CASCADE,  null=True, blank=True)
    carrinho = models.ForeignKey(Carrinho, on_delete=models.SET_NULL, null=True, blank=True)
    data_encomenda = models.DateTimeField(auto_now_add=True)
    data_entrega = models.DateTimeField(null=True, blank=True)
    data_atualizacao = models.DateTimeField(auto_now=True)
    valor_total = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
     
    
    estado = models.CharField(max_length=50, default="Pendente")

    def __str__(self):
        return f"Encomenda {self.id} - {self.cliente.nome}"


class Pagamento(models.Model):
    encomenda = models.ForeignKey(Encomenda, on_delete=models.CASCADE)
    METODOS_CHOICES = [
        ('PIX', 'Pix / Transferência Bancária'),
        ('CARTAO', 'Cartão de Crédito/Débito'),
        ('EXPRESS', 'Transferência Express'),
        ('DINHEIRO', 'Dinheiro na Entrega'),
    ]
    metodo_pagamento = models.CharField(
        max_length=20, 
        choices=METODOS_CHOICES, 
        default='PIX'
    )
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    data_pagamento = models.DateTimeField(auto_now_add=True)
    data_atualizacao = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Pagamento {self.id} - Encomenda {self.encomenda.id}"