from django.shortcuts import render, redirect, get_object_or_404
from .models import Motorista, Veiculo, Passageiro, Corrida, Pagamento
from .forms import MotoristaForm, VeiculoForm, PassageiroForm, CorridaForm, PagamentoForm
from django.http import JsonResponse
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required

@login_required
def motorista_view(request):
    lista_motoristas = Motorista.objects.all()
    pm = request.GET.get('pm', 1)
    motorista_lista_paginada = Paginator(lista_motoristas, 2).get_page(pm)
    form = MotoristaForm()
    if request.method == "POST":
        form = MotoristaForm(request.POST, request.FILES) 
        if form.is_valid():
            form.save()
            return redirect('motorista')  # redireciona para limpar o formulário
    return render(request, 'motorista.html', {
        'motoristas': motorista_lista_paginada,
        'form': form
    })


def edicao_motorista(request, id):
    motoristaEditar = get_object_or_404(Motorista, pk=id)
    form = MotoristaForm(request.POST or None, request.FILES or None, instance=motoristaEditar)

    if form.is_valid():
        form.save()
        return redirect('motorista')  # redireciona para a página principal

    return render(request, 'editar_motorista.html', {
        'form': form,
        'motorista': motoristaEditar
    })



def excluir_motorista(request, id):
    motoristaExcluir = get_object_or_404(Motorista, pk=id)

    if request.method == 'POST':
        motoristaExcluir.delete()
        return redirect('motorista')  # redireciona para a lista principal

    return render(request, 'excluir_motorista.html', {
        'motorista': motoristaExcluir
    })

@login_required
def veiculo_view(request):
    lista_veiculos = Veiculo.objects.all()
    pv = request.GET.get('pv', 1)
    veiculo_lista_paginada = Paginator(lista_veiculos, 2).get_page(pv)

    form = VeiculoForm(request.POST or None, request.FILES or None)  # ← Adicionado request.FILES

    if form.is_valid():
        form.save()
        return redirect('veiculo')

    return render(request, 'veiculo.html', {
        'veiculos': veiculo_lista_paginada,
        'form': form
    })


def edicao_veiculo(request, id):
    veiculoEditar = get_object_or_404(Veiculo, pk=id)
    form = VeiculoForm(request.POST or None, request.FILES or None, instance=veiculoEditar)

    if form.is_valid():
        form.save()
        return redirect('veiculo')  # redireciona para a página principal

    return render(request, 'editar_veiculo.html', {
        'form': form,
        'veiculo': veiculoEditar
    })

def excluir_veiculo(request, id):
    veiculoExcluir = get_object_or_404(Veiculo, pk=id)

    if request.method == 'POST':
        veiculoExcluir.delete()
        return redirect('veiculo')  # redireciona para a lista principal

    return render(request, 'excluir_veiculo.html', {
        'veiculo': veiculoExcluir
    })

@login_required
def passageiro_view(request):
    passageiros = Passageiro.objects.all()
    pp = request.GET.get('pp', 1)
    passageiro_lista_paginada = Paginator(passageiros, 2).get_page(pp)

    form = PassageiroForm(request.POST or None, request.FILES or None)

    if form.is_valid():
        form.save()
        return redirect('passageiro')

    return render(request, 'passageiro.html', {
        'passageiros': passageiro_lista_paginada,
        'form': form
    })
   


def edicao_passageiro(request, id):
    passageiroEditar = get_object_or_404(Passageiro, pk=id)
    form = PassageiroForm(request.POST or None, request.FILES or None, instance=passageiroEditar)

    if form.is_valid():
        form.save()
        return redirect('passageiro')  # redireciona para a página principal

    return render(request, 'editar_passageiro.html', {
        'form': form,
        'passageiro': passageiroEditar
    })


def excluir_passageiro(request, id):
    passageiroExcluir = get_object_or_404(Passageiro, pk=id)

    if request.method == 'POST':
        passageiroExcluir.delete()     
        return redirect('passageiro')  # redireciona para a lista principal

    return render(request, 'excluir_passageiro.html', {
        'passageiro': passageiroExcluir
    })

@login_required
def corrida_view(request):
    lista_corridas = Corrida.objects.all()
    pc = request.GET.get('pc', 1)
    corrida_lista_paginada = Paginator(lista_corridas, 2).get_page(pc)
    if request.method == "POST":
        form = CorridaForm(request.POST)
        if form.is_valid():
            corrida = form.save()
            
            corrida.save()

            # atualiza o veículo para ocupado
            veiculo = corrida.veiculo
            veiculo.status = 'ocupado'
            veiculo.save()

            return redirect('corrida')
    else:
        form = CorridaForm()
    return render(request, 'corrida.html', {'form': form, 'corridas': corrida_lista_paginada})

def edicao_corrida(request, id):
    corridaEditar = get_object_or_404(Corrida, pk=id)
    form = CorridaForm(request.POST or None, instance=corridaEditar)

    if form.is_valid():
        form.save()
        return redirect('corrida')  # redireciona para a página principal

    return render(request, 'editar_corrida.html', {  
        'form': form,
        'corrida': corridaEditar 
    })

def excluir_corrida(request, id):
    corridaExcluir = get_object_or_404(Corrida, pk=id)

    if request.method == 'POST':
        corridaExcluir.delete()     
        return redirect('corrida')  # redireciona para a lista principal

    return render(request, 'excluir_corrida.html', {
        'corrida': corridaExcluir
    })

@login_required  
def pagamento_view(request):
    lista_pagamentos = Pagamento.objects.all()
    pgto = request.GET.get('pgto', 1)
    pagamento_lista_paginada = Paginator(lista_pagamentos, 2).get_page(pgto)
    form = PagamentoForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            pagamento = form.save(commit=False)
            #pagamento.valor_pago = pagamento.corrida.valor_estimado  # valor automático
            pagamento.valor_pago = pagamento.corrida.valor_total

            pagamento.save()
            return redirect('pagamento')  # redireciona após salvar

    return render(request, 'pagamento.html', {
        'pagamentos': pagamento_lista_paginada,
        'form': form
    })    

def dados_corrida(request, corrida_id):
    try:
        corrida = Corrida.objects.get(id=corrida_id)
        pagamento = getattr(corrida, 'pagamento', None)
        return JsonResponse({
            'valor_pago': str(corrida.valor_total),
            'data_pagamento': pagamento.data_pagamento.strftime('%Y-%m-%d') if pagamento else ''
        })
    except Corrida.DoesNotExist:
        return JsonResponse({'error': 'Corrida não encontrada'}, status=404)

def edicao_pagamento(request, id):
    pagamentoEditar = get_object_or_404(Pagamento, pk=id)
    form = PagamentoForm(request.POST or None, instance=pagamentoEditar)

    if form.is_valid():
        form.save()
        return redirect('pagamento')  # redireciona para a página principal

    return render(request, 'editar_pagamento.html', {  # melhor usar um template separado
        'form': form,
        'pagamento': pagamentoEditar
    })

def excluir_pagamento(request, id):
    pagamentoExcluir = get_object_or_404(Pagamento, pk=id)

    if request.method == 'POST':
        pagamentoExcluir.delete()     
        return redirect('pagamento')  # redireciona para a lista principal

    return render(request, 'excluir_pagamento.html', {
        'pagamento': pagamentoExcluir
    })
@login_required
def inicio_view(request):
    return render(request, 'inicio.html')

