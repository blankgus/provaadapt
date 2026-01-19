# 🚀 ANÁLISE DE DEPLOY - ProvaAdapt

**Data**: 18/01/2025  
**Opções**: DreamHost vs Render  

---

## 📊 COMPARAÇÃO GERAL

| Critério | DreamHost | Render |
|----------|-----------|--------|
| **Custo** | Já pago (incluído no plano) | Gratuito (com limitações) ou $7/mês |
| **MySQL** | ✅ Incluído | ⚠️ Externo necessário |
| **SSH** | ✅ Sim | ❌ Não (apenas deploy automático) |
| **Controle** | ✅ Total (VPS/SSH) | ⚠️ Limitado (PaaS) |
| **Python** | ✅ Suportado | ✅ Suportado |
| **Persistência Arquivos** | ✅ Sim (disco local) | ⚠️ Efêmero (precisa S3/storage externo) |
| **Processamento PDF** | ✅ Sem restrições | ⚠️ Pode ter timeout |
| **Facilidade Deploy** | ⚠️ Manual (mais trabalho inicial) | ✅ Automático (Git push) |
| **Escalabilidade** | ⚠️ Limitada (plano fixo) | ✅ Automática |
| **Manutenção** | ⚠️ Você gerencia tudo | ✅ Gerenciada pelo Render |

---

## 🎯 RECOMENDAÇÃO: **DREAMHOST**

### Por quê?

1. **Você já paga** - Aproveitar recursos existentes
2. **MySQL incluído** - Banco já disponível
3. **Persistência de arquivos** - PDFs e imagens ficam salvos
4. **Sem timeout** - Processamento de PDF pesado não será interrompido
5. **Controle total** - SSH permite debug e ajustes finos

---

## 📋 REQUISITOS DREAMHOST

### 1. Verificar Tipo de Hospedagem

Execute via SSH:
```bash
# Conectar
ssh usuario@servidor.dreamhost.com

# Verificar tipo
uname -a
cat /etc/os-release
```

**Tipos suportados**:
- ✅ **VPS** (Virtual Private Server) - IDEAL
- ✅ **Dedicated Server** - IDEAL
- ⚠️ **Shared Hosting** - Limitado (pode não funcionar)

### 2. Verificar Python

```bash
# Versão Python
python3 --version  # Precisa 3.8+

# Onde está instalado
which python3

# Pip disponível
pip3 --version
```

**Mínimo necessário**: Python 3.8+  
**Ideal**: Python 3.10 ou 3.12

### 3. Verificar Permissões

```bash
# Pode instalar pacotes?
pip3 install --user flask  # Teste

# Pode criar ambientes virtuais?
python3 -m venv test_env
source test_env/bin/activate
deactivate
rm -rf test_env

# Pode rodar processos persistentes?
nohup python3 -m http.server 8080 &
ps aux | grep python
kill %1  # Mata processo teste
```

### 4. MySQL Disponível

```bash
# Credenciais MySQL (buscar no painel DreamHost)
mysql -h mysql.seudominio.com -u usuario -p

# Dentro do MySQL
SHOW DATABASES;
CREATE DATABASE provaadapt_db;
USE provaadapt_db;
```

### 5. Espaço em Disco

```bash
# Verificar espaço disponível
df -h ~

# Verificar cota (se houver)
quota -s
```

**Necessário**:
- Mínimo: 500 MB (aplicação + dependências)
- Recomendado: 2 GB+ (para PDFs e imagens)

---

## 🛠️ STACK TÉCNICA DREAMHOST

### Arquitetura Proposta

```
[Usuário] 
    ↓
[Nginx/Apache (DreamHost)]  ← Proxy reverso
    ↓
[Gunicorn] ← Servidor WSGI (3-4 workers)
    ↓
[Flask App (ProvaAdapt)]
    ↓
[MySQL (DreamHost)]
```

### Componentes Necessários

1. **Gunicorn** - Servidor WSGI production-ready
   ```bash
   pip install gunicorn
   ```

2. **Supervisor** (ou systemd) - Mantém app rodando
   - DreamHost pode ter Supervisor pré-instalado
   - Alternativa: `screen` ou `tmux` + script de inicialização

3. **Nginx/Apache** - Proxy reverso (já incluído DreamHost)
   - Configurar `.htaccess` ou VirtualHost

4. **MySQL** - Banco de dados (já incluído)

---

## 📦 DEPENDÊNCIAS CRÍTICAS

### Bibliotecas Python que precisam compilação

1. **PyMuPDF (fitz)** - Depende de MuPDF (C/C++)
   - ✅ Geralmente funciona em VPS
   - ⚠️ Pode falhar em Shared Hosting

2. **Pillow (PIL)** - Depende de libjpeg, zlib
   - ✅ Geralmente disponível
   - Pode precisar: `apt-get install libjpeg-dev zlib1g-dev`

3. **mysqlclient** ou **PyMySQL**
   - ✅ PyMySQL é puro Python (mais fácil)
   - ⚠️ mysqlclient precisa libmysqlclient-dev

### Verificar se bibliotecas compilam

```bash
# Teste de instalação
pip3 install --user pymupdf pillow reportlab pymysql

# Se falhar PyMuPDF, tentar wheel pré-compilado
pip3 install --user pymupdf --only-binary :all:
```

---

## 🚨 POSSÍVEIS PROBLEMAS DREAMHOST

### 1. Shared Hosting - Limitações

**Problema**: Shared hosting não permite:
- Processos persistentes (servidor Flask rodando 24/7)
- Instalação de pacotes sistema
- Configuração de serviços

**Solução**:
- Upgrade para VPS ($15-30/mês)
- OU usar **Passenger** (se DreamHost suportar)
- OU usar Render como alternativa

### 2. Timeout de Execução

**Problema**: PHP/CGI tem timeout (30-60s)

**Solução**:
- Processar PDFs grandes em background (Celery + Redis)
- Aumentar timeout via `.htaccess` ou configuração PHP

### 3. Persistência de Processos

**Problema**: Servidor pode matar processos ociosos

**Solução**:
- Usar Supervisor para auto-restart
- Script cron que verifica se app está rodando

### 4. Proxy Reverso

**Problema**: Nginx/Apache precisa redirecionar para Flask

**Solução**: Criar `.htaccess` (Apache) ou VirtualHost
```apache
# .htaccess exemplo
RewriteEngine On
RewriteCond %{REQUEST_FILENAME} !-f
RewriteRule ^(.*)$ http://127.0.0.1:5000/$1 [P,L]
```

---

## 🎯 PLANO DE DEPLOY DREAMHOST (PASSO A PASSO)

### FASE 1: Verificação (15 min)

1. **Conectar SSH**
   ```bash
   ssh usuario@servidor.dreamhost.com
   ```

2. **Verificar requisitos**
   ```bash
   python3 --version  # 3.8+?
   pip3 --version     # Instalado?
   mysql --version    # MySQL?
   df -h ~            # Espaço 2GB+?
   ```

3. **Testar instalação PyMuPDF**
   ```bash
   pip3 install --user pymupdf
   python3 -c "import fitz; print('PyMuPDF OK')"
   ```

**SE TUDO OK** → Continue para Fase 2  
**SE FALHAR** → Considere Render ou upgrade para VPS

---

### FASE 2: Preparação Ambiente (30 min)

1. **Criar estrutura de pastas**
   ```bash
   cd ~
   mkdir -p apps/provaadapt
   cd apps/provaadapt
   ```

2. **Criar ambiente virtual**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Upload código** (opções):
   
   **Opção A - Git**:
   ```bash
   git clone https://github.com/seu-usuario/ProvaAdapt.git .
   ```
   
   **Opção B - SCP**:
   ```bash
   # No seu PC local
   scp -r "C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt" usuario@servidor.dreamhost.com:~/apps/provaadapt/
   ```
   
   **Opção C - SFTP** (WinSCP, FileZilla)

4. **Instalar dependências**
   ```bash
   pip install -r requirements.txt
   ```

---

### FASE 3: Configuração Banco (15 min)

1. **Criar banco MySQL** (via painel DreamHost ou SSH)
   ```sql
   CREATE DATABASE provaadapt_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   CREATE USER 'provaadapt_user'@'%' IDENTIFIED BY 'senha_segura_aqui';
   GRANT ALL PRIVILEGES ON provaadapt_db.* TO 'provaadapt_user'@'%';
   FLUSH PRIVILEGES;
   ```

2. **Atualizar config.py**
   ```python
   # config.py - Seção Production
   SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://provaadapt_user:senha@mysql.dreamhost.com/provaadapt_db'
   ```

3. **Criar tabelas**
   ```bash
   source venv/bin/activate
   flask db upgrade
   ```

---

### FASE 4: Configuração Servidor (30 min)

1. **Instalar Gunicorn**
   ```bash
   pip install gunicorn
   ```

2. **Testar localmente**
   ```bash
   gunicorn --bind 127.0.0.1:5000 --workers 2 run:app
   ```

3. **Criar script de inicialização** (`start.sh`)
   ```bash
   #!/bin/bash
   cd ~/apps/provaadapt
   source venv/bin/activate
   gunicorn --bind 127.0.0.1:5000 --workers 3 --timeout 120 run:app
   ```
   
   ```bash
   chmod +x start.sh
   ```

4. **Configurar Supervisor** (ou usar screen/tmux)
   
   **Se Supervisor disponível** (`/etc/supervisor/conf.d/provaadapt.conf`):
   ```ini
   [program:provaadapt]
   directory=/home/usuario/apps/provaadapt
   command=/home/usuario/apps/provaadapt/venv/bin/gunicorn --bind 127.0.0.1:5000 --workers 3 run:app
   user=usuario
   autostart=true
   autorestart=true
   redirect_stderr=true
   stdout_logfile=/home/usuario/apps/provaadapt/logs/gunicorn.log
   ```
   
   **Se NÃO tiver Supervisor** (usar screen):
   ```bash
   screen -dmS provaadapt bash -c 'cd ~/apps/provaadapt && source venv/bin/activate && gunicorn --bind 127.0.0.1:5000 --workers 3 run:app'
   
   # Verificar
   screen -ls
   
   # Reconectar
   screen -r provaadapt
   ```

---

### FASE 5: Proxy Reverso (20 min)

**Opção A - Apache (.htaccess)**:
```apache
# ~/apps/provaadapt/.htaccess
RewriteEngine On
RewriteCond %{REQUEST_FILENAME} !-f
RewriteCond %{REQUEST_FILENAME} !-d
RewriteRule ^(.*)$ http://127.0.0.1:5000/$1 [P,L]

ProxyPreserveHost On
ProxyPass / http://127.0.0.1:5000/
ProxyPassReverse / http://127.0.0.1:5000/
```

**Opção B - Nginx VirtualHost** (se tiver acesso):
```nginx
server {
    listen 80;
    server_name seudominio.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /static {
        alias /home/usuario/apps/provaadapt/app/static;
    }

    location /uploads {
        alias /home/usuario/apps/provaadapt/uploads;
    }
}
```

---

### FASE 6: Teste Final (10 min)

1. **Verificar processo rodando**
   ```bash
   ps aux | grep gunicorn
   ```

2. **Testar localmente**
   ```bash
   curl http://127.0.0.1:5000
   ```

3. **Testar via domínio**
   ```bash
   curl http://seudominio.com
   ```

4. **Verificar logs**
   ```bash
   tail -f ~/apps/provaadapt/logs/gunicorn.log
   ```

---

## ⚠️ SE DREAMHOST NÃO FUNCIONAR

### Alternativa: Render

**Vantagens**:
- ✅ Deploy automático (Git push)
- ✅ HTTPS grátis
- ✅ Escalável
- ✅ Gerenciado

**Desvantagens**:
- ❌ MySQL externo necessário (PlanetScale, Aiven)
- ❌ Arquivos efêmeros (precisa S3/Cloudinary)
- ❌ Plano gratuito tem sleep (inativo 15 min)

**Custo Render**:
- Gratuito: 750h/mês (dorme após 15 min inativo)
- Starter: $7/mês (sempre ativo)
- MySQL externo: $0-10/mês

---

## 💰 ANÁLISE DE CUSTO

### Cenário 1: DreamHost (VPS)
- **Custo**: $0 (já pago) ou $15-30/mês (se precisar upgrade)
- **MySQL**: Incluído
- **Storage**: Incluído
- **Total**: $0-30/mês

### Cenário 2: Render
- **App**: $7/mês (Starter)
- **MySQL**: $5-10/mês (PlanetScale/Aiven)
- **Storage**: $5/mês (AWS S3 ou Cloudinary)
- **Total**: $17-22/mês

**Veredito**: DreamHost é mais econômico SE você já tiver plano adequado.

---

## 🎯 DECISÃO FINAL

### Use **DreamHost** SE:
- ✅ Você tem VPS ou Dedicated Server
- ✅ Python 3.8+ disponível
- ✅ PyMuPDF instala sem erros
- ✅ Pode rodar processos persistentes
- ✅ Quer economizar ($0 adicional)

### Use **Render** SE:
- ❌ DreamHost é Shared Hosting limitado
- ❌ PyMuPDF não compila
- ❌ Não pode rodar Gunicorn 24/7
- ✅ Prefere deploy automático
- ✅ Quer escalabilidade fácil

---

## 🚀 PRÓXIMOS PASSOS

**1. Execute verificação DreamHost**:
```bash
ssh usuario@servidor.dreamhost.com
python3 --version
pip3 install --user pymupdf
python3 -c "import fitz; print('OK')"
```

**2. Me envie resultado**:
- Python version: ?
- PyMuPDF instalou: Sim/Não
- Tipo de hospedagem: Shared/VPS/Dedicated
- Espaço disponível: ?

**3. Decidiremos**:
- DreamHost → Continuo com tutorial detalhado
- Render → Preparo deploy automático

---

**Próximo passo**: Envie resultado da verificação SSH! 🎯
