from django.contrib import admin
from .models import Agendamento

@admin.register(Agendamento)
class AgendamentoAdmin(admin.ModelAdmin):
    list_display  = ['paciente','tipo_exame','medico','data_agendamento','hora_agendamento','status','valor_final']
    list_filter   = ['status','forma_pagamento','data_agendamento']
    search_fields = ['paciente__nome_completo','paciente__cpf']
    date_hierarchy = 'data_agendamento'
