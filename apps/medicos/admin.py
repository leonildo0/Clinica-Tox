from django.contrib import admin
from .models import Medico, HorarioMedico

@admin.register(Medico)
class MedicoAdmin(admin.ModelAdmin):
    list_display  = ['nome','crm','especialidade','email','ativo']
    list_filter   = ['especialidade','ativo']
    search_fields = ['nome','crm']

@admin.register(HorarioMedico)
class HorarioAdmin(admin.ModelAdmin):
    list_display = ['medico','dia_semana','hora_inicio','hora_fim','ativo']
    list_filter  = ['dia_semana','ativo']
