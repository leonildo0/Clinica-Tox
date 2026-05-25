from django.contrib import admin
from .models import Transacao

@admin.register(Transacao)
class TransacaoAdmin(admin.ModelAdmin):
    list_display  = ['descricao','tipo','valor','data','metodo','status']
    list_filter   = ['tipo','status','metodo']
    search_fields = ['descricao']
    date_hierarchy = 'data'
