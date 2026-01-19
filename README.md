# ProvaAdapt - Sistema de Adaptação de Provas

Sistema profissional em Python + Flask + MySQL para geração e adaptação de provas educacionais para ensino inclusivo.

## 🎯 Funcionalidades

- ✅ Adaptação automática para 24 tipos de necessidades especiais
- ✅ Extração inteligente de questões de PDF
- ✅ Geração de provas com IA (OpenAI/Anthropic)
- ✅ Metodologias ABA + Portage integradas
- ✅ Geração de PDF personalizado
- ✅ Aprendizado automático de padrões
- ✅ Interface web responsiva

## 🚀 Instalação

### Requisitos
- Python 3.11+
- MySQL 8.0 / MariaDB 10.6
- pip

### 1. Clone o repositório
```bash
git clone <url>
cd ProvaAdapt
```

### 2. Crie ambiente virtual
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Instale dependências
```bash
pip install -r requirements.txt
```

### 4. Configure variáveis de ambiente
```bash
# Copie o arquivo de exemplo
cp env.example .env

# Edite .env com suas configurações
MYSQL_HOST=localhost
MYSQL_USER=seu_usuario
MYSQL_PASSWORD=sua_senha
MYSQL_DB=prova_adapt
SECRET_KEY=sua-chave-secreta
```

### 5. Crie o banco de dados
```bash
# MySQL
mysql -u root -p
CREATE DATABASE prova_adapt CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
exit;
```

### 6. Execute migrações
```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

### 7. Execute a aplicação
```bash
python wsgi.py
```

Acesse: http://localhost:5000

## 📊 Estrutura do Projeto

```
ProvaAdapt/
├── app/
│   ├── models/              # SQLAlchemy Models
│   ├── controllers/         # Flask Routes
│   ├── services/
│   │   ├── adaptation/      # Engine de adaptação
│   │   ├── extraction/      # Extração de PDF
│   │   └── generation/      # Geração de PDF
│   ├── templates/           # HTML Templates
│   └── static/              # CSS, JS, Fonts
├── migrations/              # Alembic migrations
├── uploads/                 # Arquivos enviados
├── config.py                # Configurações
├── requirements.txt
└── wsgi.py                  # Entry point
```

## 🎓 Uso

### 1. Cadastrar Aluno
- Acesse "Alunos" → "Cadastrar"
- Preencha dados e características
- Defina nível de adaptação (0-10)

### 2. Upload de Prova
- Acesse "Provas" → "Upload"
- Selecione PDF da prova
- Sistema extrai questões automaticamente

### 3. Gerar Adaptação
- Acesse "Adaptações" → "Criar"
- Selecione prova e aluno
- Sistema gera PDF adaptado

### 4. Download
- Acesse a adaptação criada
- Clique em "Download PDF"
- Imprima e entregue ao aluno

## 🔧 Deploy DreamHost

### 1. Estrutura
```
/home/usuario/
├── ProvaAdapt/
├── venv/
└── passenger_wsgi.py
```

### 2. passenger_wsgi.py
```python
import sys
import os

INTERP = '/home/usuario/venv/bin/python3'
if sys.executable != INTERP:
    os.execl(INTERP, INTERP, *sys.argv)

sys.path.insert(0, '/home/usuario/ProvaAdapt')

from app import create_app
application = create_app('production')
```

### 3. .htaccess
```apache
PassengerEnabled On
PassengerAppRoot /home/usuario/ProvaAdapt
PassengerPython /home/usuario/venv/bin/python3
```

## 🤝 Contribuindo

1. Fork o projeto
2. Crie uma branch (`git checkout -b feature/nova-feature`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/nova-feature`)
5. Abra um Pull Request

## 📄 Licença

MIT License

## 👥 Autores

- Sistema desenvolvido para adaptação de provas inclusivas

## 📞 Suporte

Para dúvidas e suporte, abra uma issue no repositório.
