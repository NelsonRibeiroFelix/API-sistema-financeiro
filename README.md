# API Sistema Financeiro

**Autores:** Nelson Ribeiro Felix e Caizo Aclemeris Alves de Sousa Demetrio  
**Matéria:** Desenvolvimento de Sistemas  
**Data:** Junho de 2026

---

## 📋 Descrição do Projeto

Este projeto implementa uma **API REST** para um **Sistema de Gestão Financeiro Pessoal**, desenvolvido em Django com Django REST Framework. O sistema permite gerenciar receitas e despesas através de endpoints HTTP, com operações completas de CRUD (Create, Read, Update, Delete).

O projeto foi desenvolvido como trabalho prático da disciplina de Desenvolvimento de Sistemas, com foco em arquitetura de software, padrões de design e boas práticas de desenvolvimento de APIs.

---

## 🎯 Objetivos

- Implementar uma API REST funcional com Django REST Framework
- Demonstrar compreensão de arquitetura em camadas (Models, Serializers, Views, URLs)
- Aplicar padrões de design e boas práticas de desenvolvimento
- Criar operações CRUD completas para múltiplas entidades
- Documentar a arquitetura técnica da solução

---

## 🏗️ Arquitetura Técnica

### Componentes Principais

A aplicação segue uma arquitetura em camadas bem definida:

```
Cliente HTTP
    ↓
Django REST Framework (Apresentação)
    ↓
URLs (Roteamento)
    ↓
Views (Lógica de Negócio)
    ↓
Serializers (Validação e Serialização)
    ↓
Models (Camada de Dados)
    ↓
Banco de Dados
```

### Frameworks e Bibliotecas

| Componente | Versão | Descrição |
|-----------|--------|-----------|
| **Python** | 3.x | Linguagem de programação |
| **Django** | 4.x+ | Framework web |
| **Django REST Framework** | 3.x+ | Framework para construção de APIs REST |
| **SQLite/PostgreSQL** | - | Banco de dados |

---

## 📊 Estrutura de Dados

### Modelo Conceitual

```
┌─────────────────────┐
│     Receita         │
├─────────────────────┤
│ id (PK)             │
│ descricao           │
│ valor               │
│ data_recebimento    │
│ categoria           │
└─────────────────────┘

┌─────────────────────┐
│     Despesa         │
├─────────────────────┤
│ id (PK)             │
│ descricao           │
│ valor               │
│ data_vencimento     │
│ categoria           │
└─────────────────────┘
```

### Campos das Entidades

#### Receita
- **id**: Identificador único (Integer, Primary Key)
- **descricao**: Descrição da receita (String, máx 255 caracteres)
- **valor**: Valor da receita (Decimal, até 10 dígitos)
- **data_recebimento**: Data de recebimento (Date)
- **categoria**: Categoria da receita (String, máx 100 caracteres)

#### Despesa
- **id**: Identificador único (Integer, Primary Key)
- **descricao**: Descrição da despesa (String, máx 255 caracteres)
- **valor**: Valor da despesa (Decimal, até 10 dígitos)
- **data_vencimento**: Data de vencimento (Date)
- **categoria**: Categoria da despesa (String, máx 100 caracteres)

---

## 🔧 Estrutura do Projeto

```
API_V1/
├── core/
│   ├── settings.py          # Configurações do Django
│   ├── urls.py              # URLs principais
│   ├── wsgi.py              # WSGI application
│   └── asgi.py              # ASGI application
├── api/
│   ├── models.py            # Modelos (Receita, Despesa)
│   ├── views.py             # ViewSets (lógica de negócio)
│   ├── serializers.py       # Serializers (validação)
│   ├── urls.py              # URLs da API
│   ├── admin.py             # Configuração do admin
│   └── migrations/          # Migrações de banco de dados
├── manage.py                # Script de gerenciamento Django
├── db.sqlite3               # Banco de dados (SQLite)
└── requirements.txt         # Dependências do projeto
```

---

## 📡 Endpoints da API

### Receitas

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| **GET** | `/api/receitas/` | Listar todas as receitas |
| **POST** | `/api/receitas/` | Criar nova receita |
| **GET** | `/api/receitas/{id}/` | Obter receita específica |
| **PUT** | `/api/receitas/{id}/` | Atualizar receita |
| **DELETE** | `/api/receitas/{id}/` | Deletar receita |

### Despesas

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| **GET** | `/api/despesas/` | Listar todas as despesas |
| **POST** | `/api/despesas/` | Criar nova despesa |
| **GET** | `/api/despesas/{id}/` | Obter despesa específica |
| **PUT** | `/api/despesas/{id}/` | Atualizar despesa |
| **DELETE** | `/api/despesas/{id}/` | Deletar despesa |

---

## 💻 Exemplos de Requisições

### Criar uma Receita

```http
POST /api/receitas/
Content-Type: application/json

{
  "descricao": "Salário mensal",
  "valor": "3000.00",
  "data_recebimento": "2026-06-02",
  "categoria": "Trabalho"
}
```

**Resposta (201 Created):**
```json
{
  "id": 1,
  "descricao": "Salário mensal",
  "valor": "3000.00",
  "data_recebimento": "2026-06-02",
  "categoria": "Trabalho"
}
```

### Listar Receitas

```http
GET /api/receitas/
```

**Resposta (200 OK):**
```json
[
  {
    "id": 1,
    "descricao": "Salário mensal",
    "valor": "3000.00",
    "data_recebimento": "2026-06-02",
    "categoria": "Trabalho"
  },
  {
    "id": 2,
    "descricao": "Freelance",
    "valor": "500.00",
    "data_recebimento": "2026-06-02",
    "categoria": "Extra"
  }
]
```

### Atualizar uma Receita

```http
PUT /api/receitas/1/
Content-Type: application/json

{
  "descricao": "Salário mensal",
  "valor": "3500.00",
  "data_recebimento": "2026-06-02",
  "categoria": "Trabalho"
}
```

### Deletar uma Receita

```http
DELETE /api/receitas/1/
```

**Resposta (204 No Content)**

---

## 🚀 Como Executar o Projeto

### Pré-requisitos

- Python 3.8+
- pip (gerenciador de pacotes Python)
- Ambiente virtual (recomendado)

### Instalação

1. **Clone o repositório:**
```bash
git clone https://github.com/NelsonRibeiroFelix/API-sistema-financeiro.git
cd API-sistema-financeiro
```

2. **Crie um ambiente virtual:**
```bash
python -m venv .venv
```

3. **Ative o ambiente virtual:**

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux/macOS:**
```bash
source .venv/bin/activate
```

4. **Instale as dependências:**
```bash
pip install -r requirements.txt
```

5. **Execute as migrações:**
```bash
python manage.py migrate
```

6. **Crie um superusuário (opcional):**
```bash
python manage.py createsuperuser
```

7. **Inicie o servidor:**
```bash
python manage.py runserver
```

O servidor estará disponível em: `http://127.0.0.1:8000/`

---

## 🧪 Testes Realizados

### CRUD de Receitas ✅
- [x] Criar receita (POST)
- [x] Listar receitas (GET)
- [x] Atualizar receita (PUT)
- [x] Deletar receita (DELETE)

### CRUD de Despesas ✅
- [x] Criar despesa (POST)
- [x] Listar despesas (GET)
- [x] Atualizar despesa (PUT)
- [x] Deletar despesa (DELETE)

### Validação de Dados ✅
- [x] Campos obrigatórios validados
- [x] Tipos de dados validados
- [x] Respostas HTTP apropriadas

---

## 📝 Padrões de Design Utilizados

### 1. **MVC (Model-View-Controller)**
A arquitetura segue o padrão MVC, onde:
- **Models**: Definem a estrutura dos dados
- **Views**: Implementam a lógica de negócio
- **Controllers**: Roteiam as requisições (URLs)

### 2. **Serializer Pattern**
Utiliza serializers para:
- Validar dados de entrada
- Converter objetos Python para JSON
- Converter JSON para objetos Python

### 3. **ViewSet Pattern**
Implementa ViewSets do Django REST Framework para:
- Reduzir código repetitivo
- Fornecer operações CRUD automáticas
- Padronizar respostas HTTP

### 4. **RESTful API**
Segue princípios REST:
- Recursos representados por URLs
- Métodos HTTP apropriados (GET, POST, PUT, DELETE)
- Códigos de status HTTP corretos
- Respostas em JSON

---

## 🔐 Considerações de Segurança

- Validação de entrada em todos os endpoints
- Tratamento de erros apropriado
- Códigos de status HTTP corretos
- Serialização segura de dados

---

## 📚 Referências

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework Documentation](https://www.django-rest-framework.org/)
- [RESTful API Best Practices](https://restfulapi.net/)

---

## 📄 Licença

Este projeto foi desenvolvido como trabalho acadêmico.

---

## 👥 Autores

**Nelson Ribeiro Felix** e **Caizo Aclemeris Alves de Sousa Demetrio**  
Alunos de Análise e Desenvolvimento de Sistemas  
Data: Junho de 2026
