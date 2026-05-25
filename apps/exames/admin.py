from django.contrib import admin
from .models import TipoExame, ResultadoExame

@admin.register(TipoExame)
class TipoExameAdmin(admin.ModelAdmin):
    list_display  = ['nome','categoria','valor','duracao_min','ativo']
    list_filter   = ['categoria','ativo']
    search_fields = ['nome']

@admin.register(ResultadoExame)
class ResultadoExameAdmin(admin.ModelAdmin):
    list_display = ['agendamento','status','medico_resp','data_resultado']
    list_filter  = ['status']
