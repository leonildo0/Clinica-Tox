from django.db import models
from apps.pacientes.models import Paciente
from apps.exames.models import TipoExame
from apps.medicos.models import Medico
from apps.empresas.models import Empresa

STATUS_CHOICES = [
    ('agendado','Agendado'),
    ('confirmado','Confirmado'),
    ('em_atendimento','Em Atendimento'),
    ('concluido','Concluído'),
    ('cancelado','Cancelado'),
    ('faltou','Não Compareceu'),
]

PAGAMENTO_CHOICES = [
    ('particular','Particular'),
    ('empresa','Empresa/Convênio'),
    ('plano','Plano de Saúde'),
]

class Agendamento(models.Model):
    paciente        = models.ForeignKey(Paciente, on_delete=models.PROTECT,
                                         related_name='agendamentos', verbose_name='Paciente')
    tipo_exame      = models.ForeignKey(TipoExame, on_delete=models.PROTECT,
                                         verbose_name='Tipo de Exame')
    medico          = models.ForeignKey(Medico, on_delete=models.SET_NULL, null=True, blank=True,
                                         verbose_name='Médico')
    empresa         = models.ForeignKey(Empresa, on_delete=models.SET_NULL, null=True, blank=True,
                                         verbose_name='Empresa Responsável')
    data_agendamento= models.DateField('Data')
    hora_agendamento= models.TimeField('Hora')
    status          = models.CharField('Status', max_length=20, choices=STATUS_CHOICES, default='agendado')
    forma_pagamento = models.CharField('Forma de Pagamento', max_length=20,
                                        choices=PAGAMENTO_CHOICES, default='particular')
    valor           = models.DecimalField('Valor (R$)', max_digits=8, decimal_places=2, default=0)
    desconto        = models.DecimalField('Desconto (R$)', max_digits=8, decimal_places=2, default=0)
    valor_final     = models.DecimalField('Valor Final (R$)', max_digits=8, decimal_places=2, default=0)
    observacoes     = models.TextField('Observações', blank=True)
    criado_em       = models.DateTimeField(auto_now_add=True)
    atualizado_em   = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Agendamento'
        verbose_name_plural = 'Agendamentos'
        ordering = ['data_agendamento','hora_agendamento']

    def __str__(self):
        return f"{self.paciente} - {self.tipo_exame} em {self.data_agendamento}"

    def save(self, *args, **kwargs):
        if not self.valor and self.tipo_exame_id:
            self.valor = self.tipo_exame.valor
        self.valor_final = self.valor - self.desconto
        super().save(*args, **kwargs)

    @property
    def status_badge(self):
        cores = {
            'agendado':'primary','confirmado':'info','em_atendimento':'warning',
            'concluido':'success','cancelado':'danger','faltou':'secondary'
        }
        return cores.get(self.status,'secondary')
