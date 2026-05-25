from django import forms
from .models import Transacao

class TransacaoForm(forms.ModelForm):
    class Meta:
        model = Transacao
        exclude = ['criado_em','atualizado_em']
        widgets = {
            'data':       forms.DateInput(attrs={'type':'date'}),
            'vencimento': forms.DateInput(attrs={'type':'date'}),
            'observacoes':forms.Textarea(attrs={'rows':3}),
        }
    def __init__(self,*a,**k):
        super().__init__(*a,**k)
        for f in self.fields.values():
            f.widget.attrs.setdefault('class','form-control')
