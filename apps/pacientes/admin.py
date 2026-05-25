from django.contrib import admin
from .models import Paciente

@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):
    list_display  = ['nome_completo','cpf','celular','cidade','empresa','ativo']
    list_filter   = ['ativo','sexo','estado']
    search_fields = ['nome_completo','cpf','celular']
