# 🔐 Sistema de Login com Flask

Sistema de autenticação web construído do zero com Python, Flask e SQLite.

## Funcionalidades

- Cadastro de usuário com validação de email duplicado
- Senha criptografada com bcrypt (nunca armazenada em texto puro)
- Login com autenticação contra o banco de dados
- Sessão de usuário com Flask session
- Rotas protegidas com decorator personalizado
- Logout com limpeza de sessão

## Tecnologias

- Python 3
- Flask
- SQLite3
- Flask-Bcrypt

## Estrutura do projeto
```
login/
├── app.py          # Servidor Flask e rotas
├── auth.py         # Lógica de cadastro e autenticação
├── database.py     # Conexão e inicialização do banco
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── cadastro.html
│   └── dashboard.html
└── README.md
```

## Como rodar localmente

**1. Clone o repositório**
```bash
git clone https://github.com/seu-usuario/login-flask.git
cd login-flask
```

**2. Instale as dependências**
```bash
pip install flask flask-bcrypt
```

**3. Rode o servidor**
```bash
python app.py
```

**4. Acesse no navegador**
```
http://127.0.0.1:5000
```

## Aprendizados

Projeto desenvolvido para aprender na prática:
- Como funciona autenticação web
- Comunicação com banco de dados SQL
- Hash de senhas com bcrypt
- Gerenciamento de sessão HTTP
- Proteção de rotas no Flask