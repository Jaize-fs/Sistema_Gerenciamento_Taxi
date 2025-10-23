"""
URL configuration for projeto project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app import views
from django.contrib.auth import views as auth_views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    #path('admin/', admin.site.urls),
    path('motoristas/', views.motorista_view, name='motorista'),
    path('motoristas/editar/<int:id>/', views.edicao_motorista, name='editar_motorista'),
    path('motorista/excluir/<int:id>/', views.excluir_motorista, name='excluir_motorista'),
    path('veiculos/', views.veiculo_view, name='veiculo'),
    path('veiculo/editar/<int:id>/', views.edicao_veiculo, name='editar_veiculo'),
    path('veiculo/excluir/<int:id>/', views.excluir_veiculo, name='excluir_veiculo'),
    path('passageiros/', views.passageiro_view, name='passageiro'),
    path('passageiro/editar/<int:id>/', views.edicao_passageiro, name='editar_passageiro'),
    path('passageiro/excluir/<int:id>/', views.excluir_passageiro, name='excluir_passageiro'),
    path('corridas/', views.corrida_view, name='corrida'),
    path('corrida/editar/<int:id>/', views.edicao_corrida, name='editar_corrida'),
    path('corrida/excluir/<int:id>/', views.excluir_corrida, name='excluir_corrida'),
    path('pagamentos/', views.pagamento_view, name='pagamento'),
    path('dados_corrida/<int:corrida_id>/', views.dados_corrida, name='dados_corrida'),
    path('pagamento/editar/<int:id>/', views.edicao_pagamento, name='editar_pagamento'),
    path('pagamento/excluir/<int:id>/', views.excluir_pagamento, name='excluir_pagamento'),
    path('',views.inicio_view, name="inicio"),
    path("login/", auth_views.LoginView.as_view(template_name="login.html"),name="login"),
    path("logout/", auth_views.LogoutView.as_view(next_page="login"), name="logout"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

