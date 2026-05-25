from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db.models import Q
from .models import Agendamento
from .forms import AgendamentoForm
from datetime import date

@login_required
def lista(request):
    q = request.GET.get('q','')
    data = request.GET.get('data','')
    status = request.GET.get('status','')
    qs = Agendamento.objects.select_related('paciente','tipo_exame','medico')
    if q:
        qs = qs.filter(Q(paciente__nome_completo__icontains=q)|Q(paciente__cpf__icontains=q))
    if data:
        qs = qs.filter(data_agendamento=data)
    if status:
        qs = qs.filter(status=status)
    qs = qs.order_by('data_agendamento','hora_agendamento')
    return render(request,'agendamento/lista.html',{'agendamentos':qs,'q':q,'data':data,'status':status})

@login_required
def agenda_dia(request):
    data_str = request.GET.get('data','')
    try:
        from datetime import datetime
        data_sel = datetime.strptime(data_str,'%Y-%m-%d').date()
    except:
        data_sel = date.today()
    agendamentos = Agendamento.objects.filter(data_agendamento=data_sel).select_related(
        'paciente','tipo_exame','medico').order_by('hora_agendamento')
    return render(request,'agendamento/agenda_dia.html',{'agendamentos':agendamentos,'data_sel':data_sel})

@login_required
def novo(request):
    form = AgendamentoForm(request.POST or None)
    if form.is_valid():
        ag = form.save()
        messages.success(request,f'Agendamento #{ag.id} criado com sucesso!')
        return redirect('agendamento:lista')
    return render(request,'agendamento/form.html',{'form':form,'titulo':'Novo Agendamento'})

@login_required
def editar(request, pk):
    ag = get_object_or_404(Agendamento, pk=pk)
    form = AgendamentoForm(request.POST or None, instance=ag)
    if form.is_valid():
        form.save()
        messages.success(request,'Agendamento atualizado!')
        return redirect('agendamento:lista')
    return render(request,'agendamento/form.html',{'form':form,'titulo':'Editar Agendamento','ag':ag})

@login_required
def alterar_status(request, pk):
    ag = get_object_or_404(Agendamento, pk=pk)
    novo_status = request.POST.get('status')
    if novo_status:
        ag.status = novo_status
        ag.save()
        messages.success(request,f'Status atualizado para {ag.get_status_display()}')
    return redirect(request.META.get('HTTP_REFERER','agendamento:lista'))

@login_required
def detalhe(request, pk):
    ag = get_object_or_404(Agendamento, pk=pk)
    return render(request,'agendamento/detalhe.html',{'ag':ag})
