from django import forms
from .models import Produto, Carrinho, ItemCarrinho, Encomenda, Pagamento

class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ['nome', 'descricao', 'preco', 'peso', 'quantidade_stock',  'modelo', 'categoria_produto' ,
        'imagem']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nome do produto'}),
            'descricao': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Descrição detalhada do produto'}),
            'preco': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'placeholder': '0.00'}),
            'peso': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'placeholder': '0.00'}),
            'quantidade_stock': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0'}),
            'modelo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Modelo/Referência'}),
            'categoria_produto': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Eletrônicos'}),
            'imagem': forms.FileInput(attrs={'accept': 'image/*'}),
             }

class CarrinhoForm(forms.ModelForm):
    class Meta:
        model = Carrinho
        fields = ['cliente', 'valor_total']
        widgets = {
            'cliente': forms.Select(attrs={'class': 'form-control'}),
            'valor_total': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'readonly': 'readonly'}),
           
        }

class ItemCarrinhoForm(forms.ModelForm):
    class Meta:
        model = ItemCarrinho
        fields = ['produto', 'carrinho', 'quantidade_produto']
        widgets = {
            'produto': forms.Select(attrs={'class': 'form-control'}),
            'carrinho': forms.Select(attrs={'class': 'form-control'}),
            'quantidade_produto': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '1'}),
        }

class EncomendaForm(forms.ModelForm):
    class Meta:
        model = Encomenda
        fields = ['estado']
        widgets = {
            'estado': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Pendente'}),
        }

class PagamentoForm(forms.ModelForm):
    class Meta:
        model = Pagamento
        fields = ['metodo_pagamento']
        
        widgets = {
            'metodo_pagamento': forms.Select(attrs={'class': 'form-control'}),
        }