# TC1 | Cloud Computing - API REST

Uma API REST simples construída com FastAPI para demonstração de conceitos de computação em nuvem.

## 📋 Descrição

Este projeto é uma aplicação web desenvolvida com FastAPI que fornece endpoints básicos para demonstração de conceitos de cloud computing. A aplicação está configurada para deploy em plataformas de nuvem como Heroku.

## 🚀 Tecnologias Utilizadas

- **Python 3.10.12**
- **FastAPI** - Framework web moderno e rápido para construção de APIs
- **Uvicorn** - Servidor ASGI para aplicações Python
- **Pydantic** - Validação de dados usando type hints do Python

## 📁 Estrutura do Projeto

```
acas2_TC1_CloudComp_ATV_1/
├── app/
│   ├── __init__.py
│   └── main.py          # Aplicação principal FastAPI
├── Procfile             # Configuração para deploy no Heroku
├── requirements.txt     # Dependências do projeto
├── runtime.txt         # Versão do Python especificada
└── README.md           # Este arquivo
```

## 🔧 Instalação e Configuração

### Pré-requisitos

- Python 3.10.12 ou superior
- pip (gerenciador de pacotes Python)

### Instalação Local

1. Clone o repositório:

```bash
git clone <url-do-repositorio>
cd acas2_TC1_CloudComp_ATV_1
```

2. Crie um ambiente virtual:

```bash
python -m venv venv
```

3. Ative o ambiente virtual:

```bash
# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate
```

4. Instale as dependências:

```bash
pip install -r requirements.txt
```

## 🏃‍♂️ Executando a Aplicação

### Execução Local

```bash
uvicorn app.main:app --reload
```

A aplicação estará disponível em: `http://localhost:8000`

### Execução para Produção

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## 📡 Endpoints Disponíveis

### GET `/`

- **Descrição**: Endpoint raiz da aplicação
- **Resposta**:

```json
{
  "message": "Hello World"
}
```

### GET `/auth/me`

- **Descrição**: Endpoint de autenticação simulado
- **Resposta**:

```json
{
  "status": "Hello World"
}
```

## 📝 Licença

Este projeto é parte de uma atividade acadêmica para a disciplina de Cloud Computing.

## 👨‍💻 Autor

Desenvolvido para a atividade ACAS2 TC1 da disciplina de Cloud Computing.
