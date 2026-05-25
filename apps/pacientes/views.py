from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Paciente
from .forms import PacienteForm

@login_required
def lista(request):
    q = request.GET.get('q','')
    qs = Paciente.objects.filter(ativo=True)
    if q:
        qs = qs.filter(Q(nome_completo__icontains=q)|Q(cpf__icontains=q)|Q(celular__icontains=q))
    return render(request, 'pacientes/lista.html', {'pacientes': qs, 'q': q})

@login_required
def detalhe(request, pk):
    paciente = get_object_or_404(Paciente, pk=pk)
    historico = paciente.agendamentos.select_related('tipo_exame').order_by('-data_agendamento')[:20]
    return render(request, 'pacientes/detalhe.html', {'paciente': paciente, 'historico': historico})

@login_required
def novo(request):
    form = PacienteForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request,'Paciente cadastrado com sucesso!')
        return redirect('pacientes:lista')
    return render(request, 'pacientes/form.html', {'form': form, 'titulo':'Novo Paciente'})

@login_required
def editar(request, pk):
    paciente = get_object_or_404(Paciente, pk=pk)
    form = PacienteForm(request.POST or None, request.FILES or None, instance=paciente)
    if form.is_valid():
        form.save()
        messages.success(request,'Paciente atualizado!')
        return redirect('pacientes:detalhe', pk=pk)
    return render(request, 'pacientes/form.html', {'form': form, 'titulo':'Editar Paciente', 'paciente': paciente})

@login_required
def excluir(request, pk):
    paciente = get_object_or_404(Paciente, pk=pk)
    if request.method == 'POST':
        paciente.ativo = False
        paciente.save()
        messages.success(request,'Paciente desativado.')
        return redirect('pacientes:lista')
    return render(request, 'pacientes/confirmar_exclusao.html', {'paciente': paciente})
