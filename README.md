# 🚖 Sistema de Gerenciamento de Táxi

## 🧩 Sobre o Sistema

O **Sistema de Gerenciamento de Táxi** foi desenvolvido com o objetivo de oferecer uma solução completa, organizada e escalável para o controle operacional de uma empresa de táxi.  
Através dessa aplicação, é possível **cadastrar, visualizar e gerenciar** informações essenciais relacionadas a:

- **Motoristas** – dados de identificação e contato;
- **Veículos** – controle da frota e associação com motoristas;
- **Passageiros** – cadastro de clientes e usuários do serviço;
- **Corridas** – registro detalhado das viagens realizadas;
- **Pagamentos** – formas de pagamento e valores recebidos.

O sistema foi desenvolvido com **Django**, um framework robusto e confiável em Python, que garante **segurança, escalabilidade e produtividade** no desenvolvimento de aplicações web.

---

## ⚙️ Funcionalidades Principais

### 🧍 Motorista
- Cadastra e lista motoristas com informações como nome, CPF, CNH e telefone;
- Permite editar e excluir motoristas existentes;
- Relaciona cada motorista a um ou mais veículos.

### 🚗 Veículo
- Registra veículos com informações como modelo, placa e status;
- Cada veículo está vinculado a um motorista;
- Permite controlar a disponibilidade de cada veículo.

### 👥 Passageiro
- Cadastra passageiros com dados como nome, CPF, telefone e e-mail;
- Permite editar, excluir e consultar os passageiros cadastrados.

### 🚕 Corrida
- Registra as corridas realizadas com informações como origem, destino e distância;
- Cada corrida é vinculada a um motorista, um passageiro e um veículo;
- Calcula o valor total da corrida com base na distância percorrida.

### 💳 Pagamento
- Armazena informações de pagamento das corridas;
- Permite definir a forma de pagamento e o valor recebido;
- Cada pagamento está diretamente associado a uma corrida específica.

---

## 🧱 Estrutura do Banco de Dados

O sistema utiliza um **modelo relacional** baseado nas principais entidades do negócio.  

### Relações Entre Entidades

- Um **motorista** pode ter **um ou mais veículos**;
- Cada **veículo** está associado a **um motorista**;
- Uma **corrida** envolve **um motorista**, **um passageiro** e **um veículo**;
- Cada **pagamento** pertence a **uma corrida específica**.

---

## 📦 Dependências do Projeto

O sistema foi desenvolvido em **Python** e utiliza as seguintes dependências:

| Pacote | Versão | Descrição |
|--------|---------|-----------|
| **asgiref** | 3.9.2 | Suporte a aplicações assíncronas no Django |
| **Django** | 5.2.7 | Framework principal do sistema |
| **pillow** | 12.0.0 | Biblioteca para manipulação de imagens |
| **sqlparse** | 0.5.3 | Utilizado internamente pelo Django para manipular SQL |
| **tzdata** | 2025.2 | Banco de dados de fusos horários |

---

## ⚙️ Funcionamento do Sistema

O projeto segue a arquitetura **MTV (Model - Template - View)**, estrutura padrão do Django, composta por:

- **Model:** Representa as tabelas e estruturas do banco de dados;
- **View:** Controla a lógica de negócios e manipulação das requisições;
- **Template:** Define o layout e exibição das informações para o usuário.

A aplicação possui um **menu principal** que permite navegar facilmente entre os módulos:
> **Motoristas | Veículos | Passageiros | Corridas | Pagamentos**

Cada módulo é totalmente funcional e interligado, permitindo que as informações fluam de forma integrada.

---

## 🚀 Como Executar o Sistema

Siga os passos abaixo para rodar o sistema em ambiente local.

### 1️⃣ Clonar o Repositório
```bash
git clone https://github.com/seuusuario/sistema_taxi.git
cd sistema_taxi
```
### 2️⃣ Criar e Ativar o Ambiente Virtual

```
python -m venv venv
venv\Scripts\activate   # Windows
# ou
source venv/bin/activate   # Linux/Mac
```
### 3️⃣ Instalar as Dependências

```
pip install -r requirements.txt
```
### 4️⃣ Criar as Migrações do Banco de Dados

```
python manage.py makemigrations
python manage.py migrate
```
### 5️⃣ Executar o Servidor

```
python manage.py runserver
```
### 6️⃣ Acessar o Sistema

```
http://127.0.0.1:8000/
```

# 🧑‍💻 Desenvolvedora

Autora: Jaize

Objetivo: Projeto acadêmico com foco em organização, usabilidade e escalabilidade no desenvolvimento de sistemas web com Django.

