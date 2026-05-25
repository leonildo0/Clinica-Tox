from django.db import models

class Empresa(models.Model):
    razao_social        = models.CharField('Razão Social', max_length=200)
    nome_fantasia       = models.CharField('Nome Fantasia', max_length=200, blank=True)
    cnpj                = models.CharField('CNPJ', max_length=18, unique=True)
    inscricao_estadual  = models.CharField('Insc. Estadual', max_length=20, blank=True)
    cep                 = models.CharField('CEP', max_length=9, blank=True)
    logradouro          = models.CharField('Logradouro', max_length=200, blank=True)
    numero              = models.CharField('Número', max_length=10, blank=True)
    complemento         = models.CharField('Complemento', max_length=100, blank=True)
    bairro              = models.CharField('Bairro', max_length=100, blank=True)
    cidade              = models.CharField('Cidade', max_length=100, blank=True)
    estado              = models.CharField('Estado', max_length=2, blank=True)
    telefone            = models.CharField('Telefone', max_length=20, blank=True)
    celular             = models.CharField('Celular', max_length=20, blank=True)
    email               = models.EmailField('E-mail', blank=True)
    responsavel         = models.CharField('Responsável', max_length=200, blank=True)
    cargo_responsavel   = models.CharField('Cargo', max_length=100, blank=True)
    tem_contrato        = models.BooleanField('Contrato?', default=False)
    data_contrato       = models.DateField('Data Contrato', null=True, blank=True)
    desconto_percentual = models.DecimalField('Desconto %', max_digits=5, decimal_places=2, default=0)
    observacoes         = models.TextField('Observações', blank=True)
    ativo               = models.BooleanField('Ativo', default=True)
    criado_em           = models.DateTimeField(auto_now_add=True)
    atualizado_em       = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Empresa'
        verbose_name_plural = 'Empresas'
        ordering = ['razao_social']

    def __str__(self):
        return self.nome_fantasia or self.razao_social
