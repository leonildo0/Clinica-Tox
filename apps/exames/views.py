from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import TipoExame, ResultadoExame
from django import forms

class TipoExameForm(forms.ModelForm):
    class Meta:
        model = TipoExame
        exclude = []
        widgets = {'descricao': forms.Textarea(attrs={'rows':3}),
                   'instrucoes': forms.Textarea(attrs={'rows':3})}
    def __init__(self,*a,**k):
        super().__init__(*a,**k)
        for f in self.fields.values(): f.widget.attrs.setdefault('class','form-control')

@login_required
def lista_tipos(request):
    tipos = TipoExame.objects.filter(ativo=True)
    return render(request,'exames/lista_tipos.html',{'tipos': tipos})

@login_required
def novo_tipo(request):
    form = TipoExameForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request,'Tipo de exame criado!')
        return redirect('exames:lista_tipos')
    return render(request,'exames/form_tipo.html',{'form':form,'titulo':'Novo Tipo de Exame'})

@login_required
def editar_tipo(request, pk):
    tipo = get_object_or_404(TipoExame, pk=pk)
    form = TipoExameForm(request.POST or None, instance=tipo)
    if form.is_valid():
        form.save()
        messages.success(request,'Atualizado!')
        return redirect('exames:lista_tipos')
    return render(request,'exames/form_tipo.html',{'form':form,'titulo':'Editar Tipo de Exame'})

@login_required
def lista_resultados(request):
    resultados = ResultadoExame.objects.select_related('agendamento__paciente','medico_resp').order_by('-criado_em')
    return render(request,'exames/lista_resultados.html',{'resultados': resultados})
