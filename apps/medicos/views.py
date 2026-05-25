from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Medico, HorarioMedico
from django import forms

class MedicoForm(forms.ModelForm):
    class Meta:
        model = Medico
        exclude = ['criado_em']
        widgets = {'bio': forms.Textarea(attrs={'rows':3})}
    def __init__(self,*a,**k):
        super().__init__(*a,**k)
        for f in self.fields.values(): f.widget.attrs.setdefault('class','form-control')

class HorarioForm(forms.ModelForm):
    class Meta:
        model = HorarioMedico
        ##teste para conseguir alterar os horarios
        exclude = ['medico','ativo']
        widgets = {
            'hora_inicio': forms.TimeInput(attrs={'type':'time'}),
            'hora_fim':    forms.TimeInput(attrs={'type':'time'}),
        }
    def __init__(self,*a,**k):
        super().__init__(*a,**k)
        for f in self.fields.values(): f.widget.attrs.setdefault('class','form-control')

@login_required
def lista(request):
    medicos = Medico.objects.filter(ativo=True)
    return render(request,'medicos/lista.html',{'medicos': medicos})

@login_required
def detalhe(request, pk):
    medico = get_object_or_404(Medico, pk=pk)
    
    form_horario = HorarioForm(request.POST or None, initial={'medico': medico})
    if request.method=='POST':

        print(request.POST) 

        if form_horario.is_valid():
           h = form_horario.save(commit=False)
           h.medico = medico
           h.save()
           messages.success(request,'Horário adicionado!')
           return redirect('medicos:detalhe', pk=pk)
    
    horarios = medico.horarios.filter(ativo=True).order_by('dia_semana','hora_inicio')

    return render(request,'medicos/detalhe.html',{'medico':medico,'horarios':horarios,'form_horario':form_horario})

@login_required
def novo(request):
    form = MedicoForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request,'Médico cadastrado!')
        return redirect('medicos:lista')
    return render(request,'medicos/form.html',{'form':form,'titulo':'Novo Médico'})

@login_required
def editar(request, pk):
    medico = get_object_or_404(Medico, pk=pk)
    form = MedicoForm(request.POST or None, request.FILES or None, instance=medico)
    if form.is_valid():
        form.save()
        messages.success(request,'Médico atualizado!')
        return redirect('medicos:detalhe', pk=pk)
    return render(request,'medicos/form.html',{'form':form,'titulo':'Editar Médico'})
