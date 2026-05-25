from django.contrib import admin
from .models import Empresa

@admin.register(Empresa)
class EmpresaAdmin(admin.ModelAdmin):
    list_display = ['razao_social','nome_fantasia','cnpj','cidade','telefone','ativo']
    list_filter  = ['ativo','tem_contrato','estado']
    search_fields= ['razao_social','nome_fantasia','cnpj']
