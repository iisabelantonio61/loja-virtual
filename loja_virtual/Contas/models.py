
from django.db import models

class Usuario(models.Model):
    nome_usuario = models.CharField(max_length=120)
    email = models.EmailField(max_length=200, unique=True) # unique=True evita emails duplicados
    senha = models.CharField(max_length=120)
    data_registo = models.DateTimeField(auto_now_add=True)
    ultima_atualizacao = models.DateTimeField(auto_now=True)
    data_nascimento = models.DateField(null=True, blank=True)
    contacto = models.CharField(max_length=20, null=True, blank=True)
    genero = models.CharField(max_length=20, null=True, blank=True)

    def __str__(self):
        return self.nome_usuario


class Endereco(models.Model):
    cliente = models.ForeignKey('Cliente', on_delete=models.CASCADE, null=True, blank=True)
    provincia = models.CharField(max_length=40)
    municipio = models.CharField(max_length=30)
    bairro = models.CharField(max_length=30)
    numero_casa = models.IntegerField()

    def __str__(self):
        return f"{self.bairro}, {self.municipio} - {self.provincia}"


class Cliente(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    nome = models.CharField(max_length=120)
    data_registo = models.DateTimeField(auto_now_add=True)
    ultima_atualizacao = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.nome


class Funcionario(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    cargo = models.CharField(max_length=30)
    data_registo = models.DateTimeField(auto_now_add=True)
    ultima_atualizacao = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.usuario.nome_usuario} - {self.cargo}"