from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('produtos/', views.lista_produtos, name='lista_produtos'),
    path('produtos/cadastrar/', views.cadastrar_produtos, name='cadastrar_produtos'),
    path('produtos/editar/<int:produto_id>/', views.editar_produto, name='editar_produto'),
    path('produtos/eliminar/<int:produto_id>/', views.eliminar_produto, name='eliminar_produto'),
    path('carrinho/', views.ver_carrinho, name='ver_carrinho'),
    path('carrinho/adicionar/<int:produto_id>/', views.adicionar_ao_carrinho, name='adicionar_ao_carrinho'),
    path('carrinho/remover/<int:item_id>/', views.remover_do_carrinho, name='remover_do_carrinho'),
    path('carrinho/finalizar/', views.finalizar_encomenda, name='finalizar_encomenda'),
    path('pagamento/<int:encomenda_id>/', views.efetuar_pagamento, name='efetuar_pagamento'),
    path('sucesso/<int:encomenda_id>/', views.sucesso_compra, name='sucesso_compra'),

]


