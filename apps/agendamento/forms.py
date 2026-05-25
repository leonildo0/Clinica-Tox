from django import forms
from .models import Agendamento

class AgendamentoForm(forms.ModelForm):
    class Meta:
        model = Agendamento
        exclude = ['criado_em','atualizado_em','valor_final']
        widgets = {
            'data_agendamento': forms.DateInput(attrs={'type':'date'}),
            'hora_agendamento': forms.TimeInput(attrs={'type':'time'}),
            'observacoes':      forms.Textarea(attrs={'rows':3}),
        }
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        for f in self.fields.values():
            f.widget.attrs.setdefault('class','form-control')
