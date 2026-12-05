from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Produto, Carrinho, ItemCarrinho,Encomenda, Pagamento
from .forms import PagamentoForm # Importe o seu form
from .forms import ProdutoForm, PagamentoForm


def home(request):
    produtos_destaque = Produto.objects.all().order_by('-id')[:4]
    return render(request, 'home.html', {'produtos_destaque': produtos_destaque})

def cadastrar_produtos(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST, request.FILES)
        if form.is_valid():
            produto = form.save()
            messages.success(request, f'Produto "{produto.nome}" cadastrado com sucesso!')
            return redirect('lista_produtos') 
        else:
            messages.error(request, 'Erro ao cadastrar o produto. Verifique os dados.')
    else:
        form = ProdutoForm()
    
    return render(request, 'cadastrar_produtos.html', {'form': form})

def lista_produtos(request):
    produtos = Produto.objects.all()
    total = produtos.count()
    return render(request, 'lista_produtos.html', {'produtos': produtos, 'total': total})


def editar_produto(request, produto_id):
    # Vai buscar o produto pelo ID, se não existir dá erro 404
    produto = get_object_or_404(Produto, id=produto_id)
    
    if request.method == 'POST':
        # Recebe os dados preenchidos e os ficheiros (imagem)
        form = ProdutoForm(request.POST, request.FILES, instance=produto)
        if form.is_valid():
            form.save()
            messages.success(request, f'O produto "{produto.nome}" foi atualizado com sucesso!')
            return redirect('lista_produtos')
    else:
        # Se for apenas para abrir a página, preenche o formulário com os dados atuais do produto
        form = ProdutoForm(instance=produto)
        
    return render(request, 'editar_produto.html', {'form': form, 'produto': produto})

def eliminar_produto(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    
    if request.method == 'POST':
        # Se o utilizador clicou no botão "Confirmar Eliminação"
        nome_produto = produto.nome
        produto.delete()
        messages.success(request, f'O produto "{nome_produto}" foi eliminado com sucesso.')
        return redirect('lista_produtos')
        
    # Se for GET, mostra a página de confirmação
    return render(request, 'eliminar_produto.html', {'produto': produto})



# Função auxiliar para criar ou buscar o carrinho na sessão
def obter_carrinho(request):
    carrinho_id = request.session.get('carrinho_id')
    if carrinho_id:
        try:
            return Carrinho.objects.get(id=carrinho_id)
        except Carrinho.DoesNotExist:
            pass
    
    # Cria um novo carrinho vazio
    carrinho = Carrinho.objects.create()
    request.session['carrinho_id'] = carrinho.id
    return carrinho

# 1. VER O CARRINHO
def ver_carrinho(request):
    carrinho = obter_carrinho(request)
    itens = carrinho.itemcarrinho_set.all()
    
    # Calcula o total
    total = sum(item.sub_total for item in itens)
    carrinho.valor_total = total
    carrinho.save()
    
    return render(request, 'ver_carrinho.html', {'carrinho': carrinho, 'itens': itens})

        
    # Se for GET, apenas mostra a página
    return render(request, 'adicionar_carrinho.html', {'produto': produto})

# 3. REMOVER DO CARRINHO
def remover_do_carrinho(request, item_id):
    item = get_object_or_404(ItemCarrinho, id=item_id)
    item.delete()
    messages.success(request, 'Item removido do carrinho.')
    return redirect('ver_carrinho')

def adicionar_ao_carrinho(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    
    if request.method == 'POST':
        # Lê a quantidade enviada pelo formulário
        quantidade = int(request.POST.get('quantidade', 1))
        
        carrinho = obter_carrinho(request)
        
        item_existente = ItemCarrinho.objects.filter(carrinho=carrinho, produto=produto).first()
        if item_existente:
            item_existente.quantidade_produto += quantidade
            item_existente.sub_total = item_existente.quantidade_produto * produto.preco
            item_existente.save()
        else:
            ItemCarrinho.objects.create(
                carrinho=carrinho,
                produto=produto,
                quantidade_produto=quantidade,
                sub_total=produto.preco * quantidade
            )
            
        carrinho.valor_total = sum(item.sub_total for item in carrinho.itemcarrinho_set.all())
        carrinho.save()
        
        messages.success(request, f'"{produto.nome}" adicionado ao carrinho!')
        return redirect('ver_carrinho')  # <-- ESTE RETURN ESTÁ DENTRO DO IF POST
        
    # ESTE RETURN TEM DE ESTAR NO FINAL DA FUNÇÃO (Fora do if POST)
    # É isto que faltava!
    return render(request, 'adicionar_carrinho.html', {'produto': produto})
 
def finalizar_encomenda(request):
    carrinho = obter_carrinho(request)
    itens = carrinho.itemcarrinho_set.all()
    
    if not itens:
        messages.error(request, 'O seu carrinho está vazio.')
        return redirect('ver_carrinho')
        
    # Cria a encomenda apenas com o valor total
    encomenda = Encomenda.objects.create(
        valor_total=carrinho.valor_total,
        estado='PENDENTE'
    )
    
    # Limpa o carrinho após criar a encomenda
    carrinho.delete()
    del request.session['carrinho_id']
    
    messages.success(request, f'Encomenda #{encomenda.id} criada! Por favor, efetue o pagamento.')
    return redirect('efetuar_pagamento', encomenda_id=encomenda.id)

# 2. EFETUAR O PAGAMENTO
def efetuar_pagamento(request, encomenda_id):
    encomenda = get_object_or_404(Encomenda, id=encomenda_id)
    
    if request.method == 'POST':
        form = PagamentoForm(request.POST)
        if form.is_valid():
            pagamento = form.save(commit=False)
            pagamento.encomenda = encomenda
            pagamento.valor = encomenda.valor_total # Força o valor correto
            pagamento.save()
            
            # Atualiza o estado da encomenda
            encomenda.estado = 'PAGO'
            encomenda.save()
            
            messages.success(request, 'Pagamento efetuado com sucesso!')
            return redirect('sucesso_compra', encomenda_id=encomenda.id)
    else:
        form = PagamentoForm()
        
    return render(request, 'efetuar_pagamento.html', {'form': form, 'encomenda': encomenda})

# 3. PÁGINA DE SUCESSO
def sucesso_compra(request, encomenda_id):
    encomenda = get_object_or_404(Encomenda, id=encomenda_id)
    return render(request, 'sucesso_compra.html', {'encomenda': encomenda})