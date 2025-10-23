from django import forms
from django.db.models import Q
from .models import Motorista, Veiculo, Passageiro, Corrida, Pagamento

class MotoristaForm(forms.ModelForm):
    class Meta:
        model = Motorista
        fields = ['nome', 'cpf', 'cnh', 'telefone', 'imagem_motorista']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control'}),
            'cpf': forms.TextInput(attrs={'class': 'form-control'}),
            'cnh': forms.TextInput(attrs={'class': 'form-control'}),
            'telefone': forms.TextInput(attrs={'class': 'form-control'}),
            'imagem_motorista': forms.ClearableFileInput(attrs={'class': 'form-control'}),

        }
class VeiculoForm(forms.ModelForm):
    class Meta:
        model = Veiculo
        fields = '__all__'
        widgets = {
            'motorista': forms.Select(attrs={'class': 'form-control'}),
            'modelo': forms.TextInput(attrs={'class': 'form-control'}),
            'placa': forms.TextInput(attrs={'class': 'form-control'}),
            'status': forms.TextInput(attrs={'class': 'form-control'}),
            'imagem': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }
class PassageiroForm(forms.ModelForm):
    class Meta:
        model = Passageiro
        fields = '__all__'
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control'}),
            'cpf': forms.TextInput(attrs={'class': 'form-control'}),
            'telefone': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.TextInput(attrs={'class': 'form-control'}),
            'imagem_passageiro': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }

class CorridaForm(forms.ModelForm):
    class Meta:
        model = Corrida
        fields = '__all__'
        widgets = {
            'passageiro': forms.Select(attrs={'class': 'form-control'}),
            'veiculo': forms.Select(attrs={'class': 'form-control'}),
            'origem': forms.TextInput(attrs={'class': 'form-control'}),
            'destino': forms.TextInput(attrs={'class': 'form-control'}),
            'distancia_km': forms.TextInput(attrs={'class': 'form-control'}),
            'valor_total': forms.TextInput(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        corrida_atual = kwargs.get('instance', None)
        super().__init__(*args, **kwargs)

        # Define sempre os veículos disponíveis
        veiculos_disponiveis = Veiculo.objects.filter(status='disponivel')

        # Se estiver editando e o veículo atual estiver ocupado, inclui ele no queryset
        if corrida_atual and corrida_atual.veiculo:
            veiculos_disponiveis = Veiculo.objects.filter(
                Q(status='disponivel') | Q(id=corrida_atual.veiculo.id)
            )

        self.fields['veiculo'].queryset = veiculos_disponiveis


class PagamentoForm(forms.ModelForm):
    class Meta:
        model = Pagamento
        #exclude = ['valor_pago']
        fields = ['corrida', 'forma_pagamento']
        widgets = {
            'corrida': forms.Select(attrs={'class': 'form-control'}),
            'forma_pagamento': forms.TextInput(attrs={'class': 'form-control'}),
            'valor_pago': forms.TextInput(attrs={'class': 'form-control'}),
            'data_pagamento': forms.DateInput(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Corridas que ainda não têm pagamento vinculado
        corridas_sem_pagamento = Corrida.objects.filter(pagamento__isnull=True)

        # Se estiver editando um pagamento existente, inclui a corrida atual no queryset
        if self.instance and self.instance.pk and self.instance.corrida:
            corridas_sem_pagamento = Corrida.objects.filter(
                pagamento__isnull=True
            ) | Corrida.objects.filter(id=self.instance.corrida.id)

        self.fields['corrida'].queryset = corridas_sem_pagamento.distinct()
