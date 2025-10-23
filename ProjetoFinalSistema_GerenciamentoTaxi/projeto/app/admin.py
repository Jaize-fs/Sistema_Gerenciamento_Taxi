from django.contrib import admin
from .models import Motorista, Veiculo, Passageiro, Corrida, Pagamento

# Register your models here.
admin.site.register(Motorista)
admin.site.register(Veiculo)
admin.site.register(Passageiro)
admin.site.register(Corrida)
admin.site.register(Pagamento)