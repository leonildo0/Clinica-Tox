from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum, Q
from django.utils import timezone
from datetime import timedelta
import json
from .models import Transacao
from .forms import TransacaoForm

@login_required
def lista(request):
    tipo    = request.GET.get('tipo','')
    status  = request.GET.get('status','')
    mes     = request.GET.get('mes','')
    q       = request.GET.get('q','')
    qs      = Transacao.objects.select_related('paciente','empresa')
    if tipo:   qs = qs.filter(tipo=tipo)
    if status: qs = qs.filter(status=status)
    if mes:
        qs = qs.filter(data__year=mes[:4], data__month=mes[5:7])
    if q:
        qs = qs.filter(Q(descricao__icontains=q)|Q(paciente__nome_completo__icontains=q))
    total_receitas = qs.filter(tipo='receita').aggregate(t=Sum('valor'))['t'] or 0
    total_despesas = qs.filter(tipo='despesa').aggregate(t=Sum('valor'))['t'] or 0
    return render(request,'financeiro/lista.html',{
        'transacoes':qs,'total_receitas':total_receitas,
        'total_despesas':total_despesas,'saldo':total_receitas-total_despesas,
        'tipo':tipo,'status':status,'mes':mes,'q':q,
    })

@login_required
def novo(request):
    form = TransacaoForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request,'Transação registrada!')
        return redirect('financeiro:lista')
    return render(request,'financeiro/form.html',{'form':form,'titulo':'Nova Transação'})

@login_required
def editar(request, pk):
    t = get_object_or_404(Transacao, pk=pk)
    form = TransacaoForm(request.POST or None, request.FILES or None, instance=t)
    if form.is_valid():
        form.save()
        messages.success(request,'Transação atualizada!')
        return redirect('financeiro:lista')
    return render(request,'financeiro/form.html',{'form':form,'titulo':'Editar Transação','obj':t})

@login_required
def relatorio(request):
    hoje = timezone.now().date()
    inicio_mes = hoje.replace(day=1)

    meses_pt = ['Jan','Fev','Mar','Abr','Mai','Jun','Jul','Ago','Set','Out','Nov','Dez']
    labels, rec_data, desp_data = [], [], []
    for i in range(11,-1,-1):
        d = (hoje.replace(day=1) - timedelta(days=i*30)).replace(day=1)
        prox = (d.replace(day=28)+timedelta(days=4)).replace(day=1)
        labels.append(f"{meses_pt[d.month-1]}/{str(d.year)[2:]}")
        rec_data.append(float(Transacao.objects.filter(tipo='receita',data__gte=d,data__lt=prox,status='pago').aggregate(t=Sum('valor'))['t'] or 0))
        desp_data.append(float(Transacao.objects.filter(tipo='despesa',data__gte=d,data__lt=prox,status='pago').aggregate(t=Sum('valor'))['t'] or 0))

    receita_mes  = Transacao.objects.filter(tipo='receita',data__gte=inicio_mes,status='pago').aggregate(t=Sum('valor'))['t'] or 0
    despesa_mes  = Transacao.objects.filter(tipo='despesa',data__gte=inicio_mes,status='pago').aggregate(t=Sum('valor'))['t'] or 0
    a_receber    = Transacao.objects.filter(tipo='receita',status='pendente').aggregate(t=Sum('valor'))['t'] or 0
    a_pagar      = Transacao.objects.filter(tipo='despesa',status='pendente').aggregate(t=Sum('valor'))['t'] or 0

    # Por categoria
    cat_receitas = list(Transacao.objects.filter(tipo='receita',data__gte=inicio_mes,status='pago').values('categoria').annotate(t=Sum('valor')).order_by('-t')[:8])
    cat_despesas = list(Transacao.objects.filter(tipo='despesa',data__gte=inicio_mes,status='pago').values('categoria').annotate(t=Sum('valor')).order_by('-t')[:8])

    context = {
        'labels':        json.dumps(labels),
        'rec_data':      json.dumps(rec_data),
        'desp_data':     json.dumps(desp_data),
        'receita_mes':   receita_mes,
        'despesa_mes':   despesa_mes,
        'saldo_mes':     receita_mes - despesa_mes,
        'a_receber':     a_receber,
        'a_pagar':       a_pagar,
        'cat_receitas':  cat_receitas,
        'cat_despesas':  cat_despesas,
        'labels_cat_rec': json.dumps([c['categoria'] or 'Outros' for c in cat_receitas]),
        'dados_cat_rec':  json.dumps([float(c['t']) for c in cat_receitas]),
        'labels_cat_desp':json.dumps([c['categoria'] or 'Outros' for c in cat_despesas]),
        'dados_cat_desp': json.dumps([float(c['t']) for c in cat_despesas]),
    }
    return render(request,'financeiro/relatorio.html',context)
