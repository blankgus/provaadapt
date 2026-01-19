# Configuração para XAMPP - MySQL Local

Este guia resolve problemas de porta e configura o ProvaAdapt para usar o MySQL do XAMPP.

---

## 🔧 Problema Comum: Conflito de Porta MySQL

### Situação:
- XAMPP MySQL usa porta **3306** (padrão)
- Outro serviço MySQL pode estar usando a mesma porta
- XAMPP pode estar configurado para porta **3307**

---

## 📋 SOLUÇÃO 1: Descobrir Porta do MySQL do XAMPP

### Passo 1: Abrir XAMPP Control Panel
1. Abra o **XAMPP Control Panel**
2. Clique em **Config** ao lado de **MySQL**
3. Selecione **my.ini**

### Passo 2: Encontrar a Porta
Procure por esta linha no arquivo `my.ini`:
```ini
port=3306
```

**OU**

```ini
port=3307
```

Anote o número da porta!

---

## 📋 SOLUÇÃO 2: Alterar Porta do MySQL do XAMPP

Se quiser usar a porta padrão 3306:

### Passo 1: Parar MySQL no XAMPP
- No XAMPP Control Panel, clique em **Stop** para MySQL

### Passo 2: Editar my.ini
1. Clique em **Config** → **my.ini**
2. Procure: `port=XXXX`
3. Altere para: `port=3306`
4. Salve o arquivo

### Passo 3: Reiniciar MySQL
- No XAMPP Control Panel, clique em **Start** para MySQL

---

## 🚀 Configurar ProvaAdapt para XAMPP

### Método 1: Arquivo .env (RECOMENDADO)

Crie/edite o arquivo `.env` na pasta `ProvaAdapt`:

```env
# Flask
FLASK_APP=wsgi.py
FLASK_ENV=development
SECRET_KEY=minha-chave-super-secreta-12345

# MySQL XAMPP - PORTA PADRÃO (3306)
MYSQL_HOST=127.0.0.1
MYSQL_USER=root
MYSQL_PASSWORD=
MYSQL_DB=prova_adapt
MYSQL_PORT=3306

# OU SE XAMPP USAR PORTA 3307:
# MYSQL_PORT=3307

# Upload
MAX_CONTENT_LENGTH=16777216
UPLOAD_FOLDER=uploads

# App
APP_NAME=ProvaAdapt
APP_URL=http://localhost:5000
```

**IMPORTANTE:**
- XAMPP por padrão **não tem senha** para root
- `MYSQL_PASSWORD=` (deixe vazio)
- Use `127.0.0.1` ao invés de `localhost`

---

## 🗄️ Criar Banco de Dados

### Opção 1: Via phpMyAdmin (FÁCIL)

1. Abra o navegador
2. Acesse: http://localhost/phpmyadmin
3. Clique em **"Novo"** ou **"New"**
4. Nome do banco: `prova_adapt`
5. Agrupamento: `utf8mb4_unicode_ci`
6. Clique em **Criar**

### Opção 2: Via Linha de Comando

```powershell
# Navegue até a pasta do MySQL do XAMPP
cd C:\xampp\mysql\bin

# Execute MySQL (SEM SENHA no XAMPP padrão)
.\mysql.exe -u root

# Dentro do MySQL:
CREATE DATABASE prova_adapt CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
SHOW DATABASES;
EXIT;
```

---

## ⚙️ Instalação Completa com XAMPP

### 1. Preparar XAMPP
```powershell
# Abra XAMPP Control Panel
# Inicie Apache e MySQL
```

### 2. Criar Banco de Dados
- Acesse http://localhost/phpmyadmin
- Crie banco `prova_adapt`

### 3. Configurar Projeto
```powershell
cd "C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt"

# Criar ambiente virtual
python -m venv venv

# Ativar
.\venv\Scripts\activate

# Atualizar pip
python -m pip install --upgrade pip

# Instalar dependências
pip install -r requirements.txt
```

### 4. Configurar .env
Crie arquivo `.env` com o conteúdo acima (sem senha!)

### 5. Inicializar Banco
```powershell
$env:FLASK_APP = "wsgi.py"

flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

### 6. Executar
```powershell
python wsgi.py
```

Acesse: http://localhost:5000

---

## 🐛 Solução de Problemas

### Erro: "Can't connect to MySQL server on '127.0.0.1'"

**Causa:** MySQL do XAMPP não está rodando

**Solução:**
1. Abra XAMPP Control Panel
2. Clique em **Start** para MySQL
3. Aguarde até ficar verde
4. Tente novamente

---

### Erro: "Access denied for user 'root'@'localhost'"

**Causa:** Senha incorreta ou conexão errada

**Solução 1:** XAMPP padrão não tem senha
```env
MYSQL_PASSWORD=
```

**Solução 2:** Se você definiu senha no XAMPP
```env
MYSQL_PASSWORD=sua_senha_aqui
```

**Solução 3:** Use 127.0.0.1 ao invés de localhost
```env
MYSQL_HOST=127.0.0.1
```

---

### Erro: "Unknown database 'prova_adapt'"

**Causa:** Banco de dados não foi criado

**Solução:**
1. Acesse http://localhost/phpmyadmin
2. Crie banco `prova_adapt`
3. Tente novamente

---

### Erro: "Port 3306 already in use" no XAMPP

**Causa:** Outro MySQL está usando a porta

**Solução 1:** Parar outro MySQL
```powershell
# Abra Services (services.msc)
# Procure por "MySQL" ou "MySQL80"
# Clique com botão direito → Parar
```

**Solução 2:** Mudar porta do XAMPP
1. XAMPP → Config → my.ini
2. Altere `port=3306` para `port=3307`
3. Reinicie MySQL no XAMPP
4. Atualize `.env`:
```env
MYSQL_PORT=3307
```

---

### Erro: "No module named 'MySQLdb'"

**Causa:** Driver MySQL não instalado

**Solução:**
```powershell
pip install PyMySQL
pip install cryptography
```

---

## ✅ Verificar Conexão

### Teste Rápido de Conexão MySQL

Crie arquivo `test_mysql.py` na pasta ProvaAdapt:

```python
import pymysql

try:
    connection = pymysql.connect(
        host='127.0.0.1',
        port=3306,  # ou 3307
        user='root',
        password='',  # Deixe vazio se XAMPP padrão
        database='prova_adapt'
    )
    print("✅ Conexão MySQL bem-sucedida!")
    print(f"Servidor: {connection.get_server_info()}")
    connection.close()
except Exception as e:
    print(f"❌ Erro de conexão: {e}")
```

Execute:
```powershell
python test_mysql.py
```

---

## 🎯 Configuração Final Recomendada

Arquivo `.env` ideal para XAMPP:

```env
FLASK_APP=wsgi.py
FLASK_ENV=development
SECRET_KEY=dev-secret-key-change-in-production-12345

# MySQL XAMPP (padrão sem senha)
MYSQL_HOST=127.0.0.1
MYSQL_USER=root
MYSQL_PASSWORD=
MYSQL_DB=prova_adapt
MYSQL_PORT=3306

MAX_CONTENT_LENGTH=16777216
UPLOAD_FOLDER=uploads

APP_NAME=ProvaAdapt
APP_URL=http://localhost:5000
```

---

## 📞 Checklist de Instalação

- [ ] XAMPP instalado
- [ ] MySQL rodando no XAMPP (luz verde)
- [ ] Porta MySQL identificada (3306 ou 3307)
- [ ] Banco `prova_adapt` criado no phpMyAdmin
- [ ] Python 3.11+ instalado
- [ ] Ambiente virtual criado
- [ ] Dependências instaladas (`pip install -r requirements.txt`)
- [ ] Arquivo `.env` configurado
- [ ] Migrações executadas (`flask db upgrade`)
- [ ] Teste de conexão bem-sucedido
- [ ] Servidor Flask rodando (`python wsgi.py`)

---

## 🎉 Pronto!

Com XAMPP configurado, você pode:
- Gerenciar banco pelo phpMyAdmin
- Ver dados das tabelas visualmente
- Fazer backups fácilmente
- Usar ProvaAdapt localmente

Acesse: http://localhost:5000
