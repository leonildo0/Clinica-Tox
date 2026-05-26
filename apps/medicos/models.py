from django.db import models

DIAS_SEMANA = [
    (0,'Segunda-feira'),(1,'Terça-feira'),(2,'Quarta-feira'),
    (3,'Quinta-feira'),(4,'Sexta-feira'),(5,'Sábado'),(6,'Domingo'),
]

ESPECIALIDADES = [
    ('clinico_geral','Clínico Geral'),
    ('toxicologista','Toxicologista'),
    ('oftalmologista','Oftalmologista'),
    ('psiquiatra','Psiquiatra'),
    ('neurologista','Neurologista'),
    ('psicólogo','Psicólogo'),
]

class Medico(models.Model):
    nome        = models.CharField('Nome Completo', max_length=200)
    crm         = models.CharField('CRM', max_length=20, unique=True)
    especialidade = models.CharField('Especialidade', max_length=30, choices=ESPECIALIDADES)
    cpf         = models.CharField('CPF', max_length=14, blank=True)
    email       = models.EmailField('E-mail', blank=True)
    telefone    = models.CharField('Telefone', max_length=20, blank=True)
    celular     = models.CharField('Celular', max_length=20, blank=True)
    foto        = models.ImageField('Foto', upload_to='medicos/', null=True, blank=True)
    bio         = models.TextField('Bio / Apresentação', blank=True)
    ativo       = models.BooleanField('Ativo', default=True)
    criado_em   = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Médico'
        verbose_name_plural = 'Médicos'
        ordering = ['nome']

    def __str__(self):
        return f"Dr(a). {self.nome} - {self.get_especialidade_display()}"


class HorarioMedico(models.Model):
    medico      = models.ForeignKey(Medico, on_delete=models.CASCADE, related_name='horarios')
    dia_semana  = models.IntegerField('Dia da Semana', choices=DIAS_SEMANA)
    hora_inicio = models.TimeField('Hora Início')
    hora_fim    = models.TimeField('Hora Fim')
   ## intervalo_min = models.IntegerField('Intervalo entre consultas (min)', default=30) ###REMOVER EM VERSÕES FUTURAS
    ativo       = models.BooleanField('Ativo', default=True)

    class Meta:
        verbose_name = 'Horário'
        verbose_name_plural = 'Horários'
        unique_together = ['medico','dia_semana','hora_inicio']

    def __str__(self):
        return f"{self.medico.nome} - {self.get_dia_semana_display()} {self.hora_inicio}"
