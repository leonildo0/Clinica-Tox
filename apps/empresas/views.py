from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Empresa
from .forms import EmpresaForm

@login_required
def lista(request):
    q = request.GET.get('q','')
    qs = Empresa.objects.filter(ativo=True)
    if q:
        qs = qs.filter(Q(razao_social__icontains=q)|Q(nome_fantasia__icontains=q)|Q(cnpj__icontains=q))
    return render(request, 'empresas/lista.html', {'empresas': qs, 'q': q})

@login_required
def detalhe(request, pk):
    empresa = get_object_or_404(Empresa, pk=pk)
    return render(request, 'empresas/detalhe.html', {'empresa': empresa})

@login_required
def novo(request):
    form = EmpresaForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Empresa cadastrada com sucesso!')
        return redirect('empresas:lista')
    return render(request, 'empresas/form.html', {'form': form, 'titulo': 'Nova Empresa'})

@login_required
def editar(request, pk):
    empresa = get_object_or_404(Empresa, pk=pk)
    form = EmpresaForm(request.POST or None, instance=empresa)
    if form.is_valid():
        form.save()
        messages.success(request, 'Empresa atualizada!')
        return redirect('empresas:detalhe', pk=pk)
    return render(request, 'empresas/form.html', {'form': form, 'titulo': 'Editar Empresa', 'empresa': empresa})

@login_required
def excluir(request, pk):
    empresa = get_object_or_404(Empresa, pk=pk)
    if request.method == 'POST':
        empresa.ativo = False
        empresa.save()
        messages.success(request, 'Empresa desativada.')
        return redirect('empresas:lista')
    return render(request, 'empresas/confirmar_exclusao.html', {'empresa': empresa})
