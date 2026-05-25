from django.db import models
from apps.empresas.models import Empresa

SEXO_CHOICES = [('M','Masculino'),('F','Feminino'),('O','Outro')]
ESTADO_CIVIL = [('solteiro','Solteiro(a)'),('casado','Casado(a)'),('divorciado','Divorciado(a)'),('viuvo','Viúvo(a)'),('uniao_estavel','União Estável')]
TIPO_SANG    = [('A+','A+'),('A-','A-'),('B+','B+'),('B-','B-'),('AB+','AB+'),('AB-','AB-'),('O+','O+'),('O-','O-')]

class Paciente(models.Model):
    nome_completo    = models.CharField('Nome Completo', max_length=200)
    cpf              = models.CharField('CPF', max_length=14, unique=True)
    rg               = models.CharField('RG', max_length=20, blank=True)
    data_nascimento  = models.DateField('Data de Nascimento')
    sexo             = models.CharField('Sexo', max_length=1, choices=SEXO_CHOICES)
    estado_civil     = models.CharField('Estado Civil', max_length=20, choices=ESTADO_CIVIL, blank=True)
    tipo_sanguineo   = models.CharField('Tipo Sanguíneo', max_length=3, choices=TIPO_SANG, blank=True)
    profissao        = models.CharField('Profissão', max_length=100, blank=True)
    numero_cnh       = models.CharField('Nº CNH', max_length=20, blank=True)
    categoria_cnh    = models.CharField('Categoria CNH', max_length=5, blank=True)
    validade_cnh     = models.DateField('Validade CNH', null=True, blank=True)
    primeira_habilitacao = models.BooleanField('1ª Habilitação?', default=False)
    cep              = models.CharField('CEP', max_length=9, blank=True)
    logradouro       = models.CharField('Logradouro', max_length=200, blank=True)
    numero           = models.CharField('Número', max_length=10, blank=True)
    complemento      = models.CharField('Complemento', max_length=100, blank=True)
    bairro           = models.CharField('Bairro', max_length=100, blank=True)
    cidade           = models.CharField('Cidade', max_length=100, blank=True)
    estado           = models.CharField('Estado', max_length=2, blank=True)
    telefone         = models.CharField('Telefone', max_length=20, blank=True)
    celular          = models.CharField('Celular', max_length=20, blank=True)
    email            = models.EmailField('E-mail', blank=True)
    empresa          = models.ForeignKey(Empresa, on_delete=models.SET_NULL, null=True, blank=True,
                                         verbose_name='Empresa', related_name='funcionarios')
    cargo_empresa    = models.CharField('Cargo', max_length=100, blank=True)
    alergias         = models.TextField('Alergias', blank=True)
    medicamentos     = models.TextField('Medicamentos', blank=True)
    foto             = models.ImageField('Foto', upload_to='pacientes/', null=True, blank=True)
    observacoes      = models.TextField('Observações', blank=True)
    ativo            = models.BooleanField('Ativo', default=True)
    criado_em        = models.DateTimeField(auto_now_add=True)
    atualizado_em    = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Paciente'
        verbose_name_plural = 'Pacientes'
        ordering = ['nome_completo']

    def __str__(self):
        return self.nome_completo

    @property
    def idade(self):
        from datetime import date
        h = date.today()
        return h.year - self.data_nascimento.year - ((h.month, h.day) < (self.data_nascimento.month, self.data_nascimento.day))
