from django import forms
from .models import Usuario, Cliente, Endereco, Funcionario

class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['nome_usuario', 'email', 'senha', 'data_registo', 'ultima_atualizacao', 'data_nascimento', 'contacto', 'genero']
        widgets = {
            'nome_usuario': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Digite o nome de usuário'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'exemplo@email.com'}),
            'senha': forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': '********'}),
            'data_registo': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'ultima_atualizacao': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'data_nascimento': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'contacto': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: 923456789'}),
            'genero': forms.Select(attrs={'class': 'form-control'}),
        }

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['usuario', 'nome', 'data_registo', 'ultima_atualizacao']
        widgets = {
            'usuario': forms.Select(attrs={'class': 'form-control'}),
            'nome': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nome completo do cliente'}),
            'data_registo': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'ultima_atualizacao': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
        }

class EnderecoForm(forms.ModelForm):
    class Meta:
        model = Endereco
        fields = ['cliente', 'provincia', 'municipio', 'bairro', 'numero_casa']
        widgets = {
            'cliente': forms.Select(attrs={'class': 'form-control'}),
            'provincia': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Luanda'}),
            'municipio': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Belas'}),
            'bairro': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Talatona'}),
            'numero_casa': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ex: 123'}),
        }

class FuncionarioForm(forms.ModelForm):
    class Meta:
        model = Funcionario
        fields = ['usuario', 'cargo', 'data_registo', 'ultima_atualizacao']
        widgets = {
            'usuario': forms.Select(attrs={'class': 'form-control'}),
            'cargo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Gerente'}),
            'data_registo': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'ultima_atualizacao': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
        }
