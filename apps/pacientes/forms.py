from django import forms
from .models import Paciente

class PacienteForm(forms.ModelForm):
    class Meta:
        model = Paciente
        exclude = ['criado_em','atualizado_em']
        widgets = {
            'data_nascimento': forms.DateInput(attrs={'type':'date'}),
            'validade_cnh':    forms.DateInput(attrs={'type':'date'}),
            'alergias':        forms.Textarea(attrs={'rows':2}),
            'medicamentos':    forms.Textarea(attrs={'rows':2}),
            'observacoes':     forms.Textarea(attrs={'rows':3}),
        }
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for f in self.fields.values():
            f.widget.attrs.setdefault('class','form-control')
