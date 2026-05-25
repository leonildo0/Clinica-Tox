from django.urls import path
from . import views
app_name = 'exames'
urlpatterns = [
    path('tipos/',              views.lista_tipos,     name='lista_tipos'),
    path('tipos/novo/',         views.novo_tipo,       name='novo_tipo'),
    path('tipos/<int:pk>/editar/', views.editar_tipo,  name='editar_tipo'),
    path('resultados/',         views.lista_resultados,name='lista_resultados'),
]
