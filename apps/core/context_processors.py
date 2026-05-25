from django.conf import settings
def clinica_info(request):
    return {
        'clinica_nome':      getattr(settings, 'CLINICA_NOME', 'ClinicaTox'),
        'clinica_subtitulo': getattr(settings, 'CLINICA_SUBTITULO', ''),
        'clinica_telefone':  getattr(settings, 'CLINICA_TELEFONE', ''),
        'clinica_email':     getattr(settings, 'CLINICA_EMAIL', ''),
        'clinica_endereco':  getattr(settings, 'CLINICA_ENDERECO', ''),
    }
