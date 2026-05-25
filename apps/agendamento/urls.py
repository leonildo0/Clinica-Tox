from django.urls import path
from . import views
app_name = 'agendamento'
urlpatterns = [
    path('',              views.lista,        name='lista'),
    path('agenda/',       views.agenda_dia,   name='agenda_dia'),
    path('novo/',         views.novo,         name='novo'),
    path('<int:pk>/',     views.detalhe,      name='detalhe'),
    path('<int:pk>/editar/',       views.editar,        name='editar'),
    path('<int:pk>/status/',       views.alterar_status,name='alterar_status'),
]
