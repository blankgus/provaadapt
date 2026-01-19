# Guia de Instalação e Uso - ProvaAdapt

## 📋 Pré-requisitos

### Windows
- Python 3.11+ (https://www.python.org/downloads/)
- MySQL 8.0 / MariaDB 10.6 (https://dev.mysql.com/downloads/installer/)
- Git (opcional)

### Verificar Instalação
```powershell
python --version
mysql --version
pip --version
```

---

## 🚀 Instalação Passo a Passo (Windows)

### 1. Preparar Ambiente

```powershell
# Navegue até a pasta do projeto
cd "C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt"

# Crie ambiente virtual
python -m venv venv

# Ative o ambiente virtual
.\venv\Scripts\activate

# Você verá (venv) no início da linha
```

### 2. Instalar Dependências

```powershell
# Atualize pip
python -m pip install --upgrade pip

# Instale todas as dependências
pip install -r requirements.txt
```

### 3. Configurar Banco de Dados MySQL

```powershell
# Abra MySQL Command Line Client
mysql -u root -p

# Digite sua senha e execute:
```

```sql
CREATE DATABASE prova_adapt CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
SHOW DATABASES;
EXIT;
```

### 4. Configurar Variáveis de Ambiente

Crie arquivo `.env` na raiz do projeto:

```env
FLASK_APP=wsgi.py
FLASK_ENV=development
SECRET_KEY=minha-chave-super-secreta-12345

MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=sua_senha_mysql
MYSQL_DB=prova_adapt
MYSQL_PORT=3306

MAX_CONTENT_LENGTH=16777216
UPLOAD_FOLDER=uploads
```

### 5. Inicializar Banco de Dados

```powershell
# Defina variável de ambiente
$env:FLASK_APP = "wsgi.py"

# Inicialize migrações
flask db init

# Crie primeira migração
flask db migrate -m "Initial migration"

# Aplique migrações
flask db upgrade
```

### 6. Executar Aplicação

```powershell
# Método 1: Usando Flask
flask run

# Método 2: Usando Python
python wsgi.py
```

Acesse: **http://localhost:5000**

---

## 📱 Primeiro Uso

### 1. Criar Conta
- Acesse http://localhost:5000
- Clique em "Cadastrar"
- Preencha nome, email e senha
- Clique em "Cadastrar"

### 2. Fazer Login
- Use email e senha cadastrados
- Clique em "Entrar"

### 3. Cadastrar Aluno
- No menu, clique em "Alunos"
- Clique em "Cadastrar Aluno"
- Preencha:
  - Nome: João Silva
  - Idade: 12
  - Série: 6º ano
  - Características: ☑ TDAH / Atenção
  - Nível: 6 (Médio)
- Clique em "Salvar"

### 4. Upload de Prova
- No menu, clique em "Provas"
- Clique em "Upload de Prova"
- Preencha:
  - Título: Prova de Matemática
  - Disciplina: Matemática
  - Série: 6º ano
  - Tipo: Prova de Alunos Neurotípicos
- Selecione arquivo PDF
- Clique em "Fazer Upload"

### 5. Gerar Adaptação
- No menu, clique em "Adaptações"
- Clique em "Criar Adaptação"
- Selecione:
  - Prova: Prova de Matemática
  - Aluno: João Silva
- Clique em "Gerar Adaptação"
- Aguarde processamento (5-10 segundos)

### 6. Download
- Você será redirecionado para a página da adaptação
- Clique em "Download PDF"
- Salve e imprima a prova adaptada

---

## 🔧 Comandos Úteis

### Ativar Ambiente Virtual
```powershell
cd "C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt"
.\venv\Scripts\activate
```

### Executar Servidor
```powershell
python wsgi.py
```

### Parar Servidor
```
CTRL + C
```

### Atualizar Banco de Dados
```powershell
flask db migrate -m "Descrição da mudança"
flask db upgrade
```

### Ver Logs
- Logs aparecem no terminal onde você executou o servidor

---

## 🐛 Solução de Problemas

### Erro: "No module named 'flask'"
```powershell
# Certifique-se que o ambiente virtual está ativo
.\venv\Scripts\activate

# Reinstale dependências
pip install -r requirements.txt
```

### Erro: "Access denied for user"
- Verifique usuário e senha do MySQL no arquivo `.env`
- Teste conexão: `mysql -u root -p`

### Erro: "Can't connect to MySQL server"
- Certifique-se que o MySQL está rodando
- Windows: Services → MySQL → Start

### Erro: "File not found: .env"
- Crie arquivo `.env` manualmente
- Copie conteúdo do `env.example`

### Porta 5000 em uso
```powershell
# Use outra porta
$env:FLASK_RUN_PORT = "5001"
flask run
```

---

## 📊 Exemplos de Adaptação

### TDAH (Nível 6)
**Original:**
> 1. Explique o processo de fotossíntese nas plantas, identificando os principais elementos envolvidos e justificando a importância desse processo para o ecossistema.

**Adaptado:**
> ☑️ 1. O que é fotossíntese?
> 
> **Passo 1:** Leia a pergunta.
> 
> **Passo 2:** Marque a resposta certa.
> 
> a) Processo das plantas
> b) Tipo de animal
> c) Nome de flor
> 
> ⏸️ PAUSA! (a cada 3 questões)

### Deficiência Visual (Nível 7)
- Fonte: 24pt Arial Black
- Contraste máximo
- Papel amarelo
- Áudio descrição incluída
- Versão Braille disponível

---

## 🎓 Dicas de Uso

1. **Comece com nível médio (5-6)** e ajuste conforme necessário
2. **Teste a adaptação** antes de aplicar em sala
3. **Salve padrões bem-sucedidos** - o sistema aprende automaticamente
4. **Use múltiplas características** se o aluno tiver mais de uma necessidade
5. **Revise o PDF gerado** antes de imprimir

---

## 📞 Obter Ajuda

### Logs do Sistema
- Console onde o servidor está rodando
- Arquivo: `logs/app.log` (se configurado)

### Resetar Banco de Dados
```powershell
# CUIDADO: Apaga todos os dados
mysql -u root -p
DROP DATABASE prova_adapt;
CREATE DATABASE prova_adapt CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
EXIT;

flask db upgrade
```

---

## 🎉 Pronto!

Seu sistema está funcionando! Experimente adaptar sua primeira prova.
