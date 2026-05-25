from django.db import models
from apps.pacientes.models import Paciente
from apps.empresas.models import Empresa
from apps.agendamento.models import Agendamento

TIPO_CHOICES   = [('receita','Receita'),('despesa','Despesa')]
METODO_CHOICES = [('dinheiro','Dinheiro'),('pix','PIX'),('cartao_debito','Cartão Débito'),
                  ('cartao_credito','Cartão Crédito'),('transferencia','Transferência'),('boleto','Boleto')]
STATUS_CHOICES = [('pendente','Pendente'),('pago','Pago'),('cancelado','Cancelado')]

CATEGORIA_RECEITA = [
    ('exame_toxicologico','Exame Toxicológico'),
    ('exame_visao','Exame de Visão'),
    ('exame_psicotecnico','Exame Psicotécnico'),
    ('consulta','Consulta'),
    ('outros_receita','Outros'),
]

CATEGORIA_DESPESA = [
    ('salarios','Salários'),
    ('aluguel','Aluguel'),
    ('materiais','Materiais'),
    ('equipamentos','Equipamentos'),
    ('servicos','Serviços'),
    ('impostos','Impostos'),
    ('outros_despesa','Outros'),
]

class Transacao(models.Model):
    tipo          = models.CharField('Tipo', max_length=10, choices=TIPO_CHOICES)
    descricao     = models.CharField('Descrição', max_length=200)
    valor         = models.DecimalField('Valor (R$)', max_digits=10, decimal_places=2)
    data          = models.DateField('Data')
    vencimento    = models.DateField('Vencimento', null=True, blank=True)
    metodo        = models.CharField('Método', max_length=20, choices=METODO_CHOICES, default='dinheiro')
    status        = models.CharField('Status', max_length=20, choices=STATUS_CHOICES, default='pago')
    categoria     = models.CharField('Categoria', max_length=30, blank=True)
    agendamento   = models.ForeignKey(Agendamento, on_delete=models.SET_NULL, null=True, blank=True,
                                       verbose_name='Agendamento')
    paciente      = models.ForeignKey(Paciente, on_delete=models.SET_NULL, null=True, blank=True,
                                       verbose_name='Paciente')
    empresa       = models.ForeignKey(Empresa, on_delete=models.SET_NULL, null=True, blank=True,
                                       verbose_name='Empresa')
    comprovante   = models.FileField('Comprovante', upload_to='comprovantes/', null=True, blank=True)
    observacoes   = models.TextField('Observações', blank=True)
    criado_em     = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Transação'
        verbose_name_plural = 'Transações'
        ordering = ['-data','-criado_em']

    def __str__(self):
        return f"{self.get_tipo_display()} - {self.descricao} - R$ {self.valor}"

    @property
    def tipo_badge(self):
        return 'success' if self.tipo == 'receita' else 'danger'
