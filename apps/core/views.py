from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count
from django.utils import timezone
from datetime import timedelta
import json

@login_required
def dashboard(request):
    from apps.pacientes.models import Paciente
    from apps.agendamento.models import Agendamento
    from apps.financeiro.models import Transacao
    from apps.empresas.models import Empresa

    hoje = timezone.now().date()
    inicio_mes = hoje.replace(day=1)

    total_pacientes      = Paciente.objects.filter(ativo=True).count()
    total_empresas       = Empresa.objects.filter(ativo=True).count()
    agendamentos_hoje    = Agendamento.objects.filter(data_agendamento=hoje).count()
    agendamentos_pendentes = Agendamento.objects.filter(status='agendado', data_agendamento__gte=hoje).count()

    receitas_mes = Transacao.objects.filter(tipo='receita', data__gte=inicio_mes).aggregate(t=Sum('valor'))['t'] or 0
    despesas_mes = Transacao.objects.filter(tipo='despesa', data__gte=inicio_mes).aggregate(t=Sum('valor'))['t'] or 0
    saldo_mes    = receitas_mes - despesas_mes

    # Gráfico financeiro - últimos 6 meses
    labels_fin, rec_chart, desp_chart = [], [], []
    meses_pt = ['Jan','Fev','Mar','Abr','Mai','Jun','Jul','Ago','Set','Out','Nov','Dez']
    for i in range(5, -1, -1):
        d = (hoje.replace(day=1) - timedelta(days=i*30)).replace(day=1)
        prox = (d.replace(day=28) + timedelta(days=4)).replace(day=1)
        labels_fin.append(f"{meses_pt[d.month-1]}/{str(d.year)[2:]}")
        rec_chart.append(float(Transacao.objects.filter(tipo='receita', data__gte=d, data__lt=prox).aggregate(t=Sum('valor'))['t'] or 0))
        desp_chart.append(float(Transacao.objects.filter(tipo='despesa', data__gte=d, data__lt=prox).aggregate(t=Sum('valor'))['t'] or 0))

    # Gráfico exames por tipo
    tipos = Agendamento.objects.filter(
        data_agendamento__gte=hoje-timedelta(days=30)
    ).values('tipo_exame__nome').annotate(total=Count('id')).order_by('-total')[:6]

    status_hoje = {
        s: Agendamento.objects.filter(data_agendamento=hoje, status=s).count()
        for s in ['agendado','em_atendimento','concluido','cancelado']
    }

    context = {
        'total_pacientes': total_pacientes,
        'total_empresas': total_empresas,
        'agendamentos_hoje': agendamentos_hoje,
        'agendamentos_pendentes': agendamentos_pendentes,
        'receitas_mes': receitas_mes,
        'despesas_mes': despesas_mes,
        'saldo_mes': saldo_mes,
        'status_hoje': status_hoje,
        'agendamentos_hoje_list': Agendamento.objects.filter(data_agendamento=hoje).select_related('paciente','tipo_exame').order_by('hora_agendamento')[:10],
        'ultimas_transacoes': Transacao.objects.select_related('paciente','empresa').order_by('-data')[:8],
        'labels_fin': json.dumps(labels_fin),
        'rec_chart': json.dumps(rec_chart),
        'desp_chart': json.dumps(desp_chart),
        'labels_exames': json.dumps([t['tipo_exame__nome'] or 'N/A' for t in tipos]),
        'dados_exames': json.dumps([t['total'] for t in tipos]),
        'hoje': hoje,
    }
    return render(request, 'base/dashboard.html', context)
