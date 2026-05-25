from django.db import models

CATEGORIA_CHOICES = [
    ('toxicologico','Toxicológico'),
    ('visao','Visão'),
    ('psicotecnico','Psicotécnico'),
    ('outros','Outros'),
]

class TipoExame(models.Model):
    nome        = models.CharField('Nome', max_length=100)
    categoria   = models.CharField('Categoria', max_length=20, choices=CATEGORIA_CHOICES)
    descricao   = models.TextField('Descrição', blank=True)
    valor       = models.DecimalField('Valor (R$)', max_digits=8, decimal_places=2)
    duracao_min = models.IntegerField('Duração (min)', default=30)
    instrucoes  = models.TextField('Instruções ao Paciente', blank=True)
    ativo       = models.BooleanField('Ativo', default=True)

    class Meta:
        verbose_name = 'Tipo de Exame'
        verbose_name_plural = 'Tipos de Exame'
        ordering = ['categoria','nome']

    def __str__(self):
        return f"{self.get_categoria_display()} - {self.nome}"


class ResultadoExame(models.Model):
    STATUS = [('pendente','Pendente'),('em_analise','Em Análise'),
              ('aprovado','Aprovado'),('reprovado','Reprovado'),('cancelado','Cancelado')]

    agendamento  = models.OneToOneField('agendamento.Agendamento', on_delete=models.CASCADE,
                                         related_name='resultado', verbose_name='Agendamento')
    status       = models.CharField('Status', max_length=20, choices=STATUS, default='pendente')
    laudo        = models.TextField('Laudo / Observações', blank=True)
    medico_resp  = models.ForeignKey('medicos.Medico', on_delete=models.SET_NULL,
                                      null=True, blank=True, verbose_name='Médico Responsável')
    data_resultado = models.DateField('Data do Resultado', null=True, blank=True)
    arquivo_laudo  = models.FileField('Arquivo Laudo', upload_to='laudos/', null=True, blank=True)
    criado_em    = models.DateTimeField(auto_now_add=True)
    atualizado_em= models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Resultado de Exame'
        verbose_name_plural = 'Resultados de Exames'

    def __str__(self):
        return f"Resultado #{self.agendamento_id} - {self.get_status_display()}"
