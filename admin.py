from django.contrib import admin
from .models import Usuario, Endereco, Cliente, Funcionario

admin.site.register(Usuario)
admin.site.register(Endereco)
admin.site.register(Cliente)
admin.site.register(Funcionario)

