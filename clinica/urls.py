from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.core.urls')),
    path('auth/', include('apps.core.auth_urls')),
    path('pacientes/', include('apps.pacientes.urls')),
    path('empresas/', include('apps.empresas.urls')),
    path('agendamento/', include('apps.agendamento.urls')),
    path('exames/', include('apps.exames.urls')),
    path('financeiro/', include('apps.financeiro.urls')),
    path('medicos/', include('apps.medicos.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
