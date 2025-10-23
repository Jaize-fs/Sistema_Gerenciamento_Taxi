from django.db import models
from django.dispatch import receiver
from django.db.models.signals import post_save

# Create your models here.
class Motorista(models.Model):
    nome = models.CharField(max_length=100)
    cpf = models.CharField(max_length=14)
    cnh = models.CharField(max_length=12)
    telefone = models.CharField(max_length=20)
    imagem_motorista = models.ImageField(upload_to='motoristas/', null=True, blank=True)

    def __str__(self):
        return self.nome
    
class Veiculo(models.Model):
    STATUS_CHOICES = [
        ('disponivel', 'Disponível'),
        ('ocupado', 'Ocupado'),
    ]

    motorista = models.ForeignKey(Motorista, on_delete=models.CASCADE)
    modelo = models.CharField(max_length=30)
    placa = models.CharField(max_length=10)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='disponivel')
    imagem = models.ImageField(upload_to='veiculos/', blank=True, null=True)

    def __str__(self):
        return f"Veículo {self.modelo} - Placa {self.placa}"


    
class Passageiro(models.Model):
    nome = models.CharField(max_length=100)
    cpf = models.CharField(max_length=14)
    telefone = models.CharField(max_length=15)
    email = models.EmailField()
    imagem_passageiro = models.ImageField(upload_to='passageiros/', null=True, blank=True)

    def __str__(self):
        return self.nome

class Corrida(models.Model):
    passageiro = models.ForeignKey(Passageiro, on_delete=models.CASCADE)
    veiculo = models.ForeignKey(Veiculo, on_delete=models.CASCADE)
    origem = models.CharField(max_length=200)
    destino = models.CharField(max_length=200)
    distancia_km = models.FloatField()
    valor_total = models.DecimalField(max_digits=8, decimal_places=2, editable=False)  # não editável no form

    def save(self, *args, **kwargs):
        # valor calculado automaticamente (R$ 2,00 por km)
        self.valor_total = round(self.distancia_km * 2.0, 2)

        # quando a corrida é criada, o veículo fica ocupado
        if not self.pk:  # só na criação
            self.veiculo.status = 'ocupado'
            self.veiculo.save()

        super().save(*args, **kwargs)

    def __str__(self):
        return f"Corrida {self.id} - {self.origem}"


class Pagamento(models.Model):
    corrida = models.OneToOneField(Corrida, on_delete=models.CASCADE)
    forma_pagamento = models.CharField(max_length=50)  
    valor_pago = models.DecimalField(max_digits=8, decimal_places=2)
    data_pagamento = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pagamento {self.id} - {self.forma_pagamento}"

    

# ------------------------------
# SIGNALS (automação do status)
# ------------------------------
@receiver(post_save, sender=Pagamento)
def atualizar_status_veiculo(sender, instance, created, **kwargs):
    """
    Quando um pagamento é criado, o veículo volta a ficar disponível.
    """
    if created:
        veiculo = instance.corrida.veiculo
        veiculo.status = 'disponivel'
        veiculo.save()


    