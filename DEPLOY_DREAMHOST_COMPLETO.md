# 🚀 TUTORIAL COMPLETO - Deploy ProvaAdapt no DreamHost

**Servidor**: VPS DreamHost  
**Domínio**: provaadapt.provaadapt.colegiopauliceia.com  
**MySQL Host**: provaadapt.provaadapt.colegiopauliceia.com  
**Database**: prova_adapt  
**User**: dh_2k8usa  

---

## 📋 CHECKLIST

- [x] Python 3.10.12 ✅
- [x] PyMuPDF instalado ✅
- [x] MySQL 8.0.41 ✅
- [x] 16GB espaço disponível ✅
- [ ] Código transferido
- [ ] Ambiente configurado
- [ ] Banco de dados criado
- [ ] Servidor rodando
- [ ] Domínio configurado

---

## PARTE 1: PREPARAÇÃO DO AMBIENTE (10 min)

### 1.1 - Criar Estrutura de Pastas

```bash
# Conectar SSH
ssh dh_2k8usa@provaadapt.provaadapt.colegiopauliceia.com

# Criar estrutura
mkdir -p ~/apps/provaadapt
cd ~/apps/provaadapt

# Criar ambiente virtual
python3 -m venv venv

# Ativar
source venv/bin/activate

# Verificar
which python  # Deve mostrar: /home/dh_2k8usa/apps/provaadapt/venv/bin/python
```

### 1.2 - Transferir Código

**OPÇÃO A - Git (Recomendado)**:

```bash
# No servidor SSH
cd ~/apps/provaadapt
git init
git config --global user.email "seu_email@exemplo.com"
git config --global user.name "Seu Nome"

# No seu PC (PowerShell)
cd "C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt"

# Criar repositório GitHub privado (ou usar comando abaixo para DreamHost)
```

**OPÇÃO B - SCP (Direto do PC)**:

```powershell
# No PowerShell do seu PC
cd "C:\Users\Gus Admin\Downloads\Adaptada"

# Criar arquivo tar
tar -czf ProvaAdapt.tar.gz ProvaAdapt

# Transferir
scp ProvaAdapt.tar.gz dh_2k8usa@provaadapt.provaadapt.colegiopauliceia.com:~/apps/
```

```bash
# No SSH
cd ~/apps/provaadapt
tar -xzf ../ProvaAdapt.tar.gz --strip-components=1
rm ../ProvaAdapt.tar.gz
```

**OPÇÃO C - SFTP (WinSCP/FileZilla)**:

1. Abra WinSCP/FileZilla
2. Conecte:
   - Host: `provaadapt.provaadapt.colegiopauliceia.com`
   - Protocol: SFTP
   - User: `dh_2k8usa`
   - Password: `10xP20To30`
3. Navegue: `/home/dh_2k8usa/apps/provaadapt/`
4. Transfira todos arquivos de `C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt`

---

## PARTE 2: CONFIGURAÇÃO DO PROJETO (15 min)

### 2.1 - Instalar Dependências

```bash
# Ativar ambiente (se não estiver)
cd ~/apps/provaadapt
source venv/bin/activate

# Atualizar pip
pip install --upgrade pip

# Instalar dependências
pip install -r requirements.txt

# Se requirements.txt não existir, instalar manualmente:
pip install flask flask-sqlalchemy flask-login flask-migrate flask-wtf
pip install pymysql cryptography
pip install pymupdf pdfplumber pillow reportlab
pip install python-dotenv gunicorn
```

### 2.2 - Criar Arquivo .env

```bash
# Criar arquivo .env
cat > .env << 'EOF'
FLASK_APP=run.py
FLASK_ENV=production
SECRET_KEY=sua_chave_secreta_super_segura_aqui_mude_isso_123456789
DATABASE_URL=mysql+pymysql://dh_2k8usa:10xP20To30@provaadapt.provaadapt.colegiopauliceia.com/prova_adapt
UPLOAD_FOLDER=/home/dh_2k8usa/apps/provaadapt/uploads
EOF

# Proteger arquivo
chmod 600 .env
```

### 2.3 - Atualizar config.py

```bash
# Editar config.py
nano config.py
```

Adicione/modifique esta seção:

```python
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'mysql+pymysql://dh_2k8usa:10xP20To30@provaadapt.provaadapt.colegiopauliceia.com/prova_adapt'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = os.environ.get('UPLOAD_FOLDER') or '/home/dh_2k8usa/apps/provaadapt/uploads'
    ALLOWED_EXTENSIONS = {'pdf'}
    MAX_CONTENT_LENGTH = 50 * 1024 * 1024  # 50MB max
    
class ProductionConfig(Config):
    DEBUG = False
    TESTING = False

class DevelopmentConfig(Config):
    DEBUG = True
    TEMPLATES_AUTO_RELOAD = True

config = {
    'production': ProductionConfig,
    'development': DevelopmentConfig,
    'default': ProductionConfig
}
```

Salvar: `Ctrl+O`, Enter, `Ctrl+X`

---

## PARTE 3: BANCO DE DADOS (10 min)

### 3.1 - Testar Conexão MySQL

```bash
# Testar conexão
mysql -h provaadapt.provaadapt.colegiopauliceia.com -u dh_2k8usa -p
# Senha: 10xP20To30
```

Dentro do MySQL:
```sql
-- Ver bancos
SHOW DATABASES;

-- Usar banco
USE prova_adapt;

-- Ver tabelas (deve estar vazio)
SHOW TABLES;

-- Sair
EXIT;
```

### 3.2 - Criar Tabelas

```bash
# Voltar para pasta do projeto
cd ~/apps/provaadapt
source venv/bin/activate

# Inicializar migrações
export FLASK_APP=run.py
export FLASK_ENV=production

# Criar tabelas
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

### 3.3 - Criar Usuário Admin (Opcional)

```bash
# Criar script temporário
cat > create_admin.py << 'EOF'
from app import create_app, db
from app.models.user import User

app = create_app('production')
with app.app_context():
    # Verificar se já existe
    admin = User.query.filter_by(email='admin@colegiopauliceia.com').first()
    if not admin:
        admin = User(
            name='Administrador',
            email='admin@colegiopauliceia.com',
            role='admin'
        )
        admin.set_password('Admin@2026')  # MUDE ESTA SENHA!
        db.session.add(admin)
        db.session.commit()
        print('✓ Admin criado: admin@colegiopauliceia.com / Admin@2026')
    else:
        print('Admin já existe!')
EOF

# Executar
python create_admin.py

# Remover script
rm create_admin.py
```

---

## PARTE 4: SERVIDOR GUNICORN (15 min)

### 4.1 - Testar Localmente

```bash
cd ~/apps/provaadapt
source venv/bin/activate

# Testar Flask direto (desenvolvimento)
flask run --host=0.0.0.0 --port=5000

# Se funcionar, parar (Ctrl+C) e testar Gunicorn
gunicorn --bind 127.0.0.1:5000 --workers 3 --timeout 120 run:app
```

Acesse via SSH tunnel para testar:
```powershell
# No seu PC (PowerShell)
ssh -L 8080:127.0.0.1:5000 dh_2k8usa@provaadapt.provaadapt.colegiopauliceia.com

# Então abra navegador: http://localhost:8080
```

### 4.2 - Criar Script de Inicialização

```bash
# Criar script
cat > ~/apps/provaadapt/start.sh << 'EOF'
#!/bin/bash
cd /home/dh_2k8usa/apps/provaadapt
source venv/bin/activate
export FLASK_APP=run.py
export FLASK_ENV=production
gunicorn --bind 127.0.0.1:5000 \
         --workers 3 \
         --timeout 120 \
         --access-logfile logs/access.log \
         --error-logfile logs/error.log \
         --pid /home/dh_2k8usa/apps/provaadapt/gunicorn.pid \
         run:app
EOF

# Tornar executável
chmod +x ~/apps/provaadapt/start.sh

# Criar pasta de logs
mkdir -p ~/apps/provaadapt/logs
```

### 4.3 - Configurar Supervisor (Auto-restart)

```bash
# Verificar se Supervisor está instalado
which supervisorctl

# Se não estiver, instalar
sudo apt-get update
sudo apt-get install supervisor
```

```bash
# Criar configuração Supervisor
sudo nano /etc/supervisor/conf.d/provaadapt.conf
```

Cole:
```ini
[program:provaadapt]
directory=/home/dh_2k8usa/apps/provaadapt
command=/home/dh_2k8usa/apps/provaadapt/venv/bin/gunicorn --bind 127.0.0.1:5000 --workers 3 --timeout 120 run:app
user=dh_2k8usa
autostart=true
autorestart=true
redirect_stderr=true
stdout_logfile=/home/dh_2k8usa/apps/provaadapt/logs/gunicorn.log
stderr_logfile=/home/dh_2k8usa/apps/provaadapt/logs/gunicorn_error.log
```

Salvar e ativar:
```bash
# Recarregar configuração
sudo supervisorctl reread
sudo supervisorctl update

# Iniciar
sudo supervisorctl start provaadapt

# Verificar status
sudo supervisorctl status provaadapt
```

**ALTERNATIVA - Se não tiver Supervisor (usar screen)**:

```bash
# Iniciar em background com screen
screen -dmS provaadapt bash -c 'cd ~/apps/provaadapt && source venv/bin/activate && ./start.sh'

# Verificar
screen -ls

# Reconectar (se precisar)
screen -r provaadapt

# Desconectar sem matar: Ctrl+A, depois D
```

---

## PARTE 5: PROXY REVERSO NGINX/APACHE (20 min)

### 5.1 - Verificar Servidor Web

```bash
# Verificar qual está rodando
ps aux | grep nginx
ps aux | grep apache2
```

### 5.2A - Se for Apache (mais comum no DreamHost)

```bash
# Criar/editar .htaccess na pasta web do domínio
nano ~/.htaccess
```

Cole:
```apache
<IfModule mod_rewrite.c>
    RewriteEngine On
    RewriteCond %{REQUEST_FILENAME} !-f
    RewriteCond %{REQUEST_FILENAME} !-d
    RewriteRule ^(.*)$ http://127.0.0.1:5000/$1 [P,L]
</IfModule>

<IfModule mod_proxy.c>
    ProxyPreserveHost On
    ProxyPass /static !
    ProxyPass /uploads !
    ProxyPass / http://127.0.0.1:5000/
    ProxyPassReverse / http://127.0.0.1:5000/
</IfModule>

# Servir arquivos estáticos diretamente
Alias /static /home/dh_2k8usa/apps/provaadapt/app/static
Alias /uploads /home/dh_2k8usa/apps/provaadapt/uploads

<Directory /home/dh_2k8usa/apps/provaadapt/app/static>
    Require all granted
</Directory>

<Directory /home/dh_2k8usa/apps/provaadapt/uploads>
    Require all granted
</Directory>
```

### 5.2B - Se for Nginx

```bash
# Editar configuração do site
sudo nano /etc/nginx/sites-available/provaadapt
```

Cole:
```nginx
server {
    listen 80;
    server_name provaadapt.provaadapt.colegiopauliceia.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /static {
        alias /home/dh_2k8usa/apps/provaadapt/app/static;
    }

    location /uploads {
        alias /home/dh_2k8usa/apps/provaadapt/uploads;
        autoindex off;
    }

    client_max_body_size 50M;
}
```

Ativar:
```bash
sudo ln -s /etc/nginx/sites-available/provaadapt /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

---

## PARTE 6: CONFIGURAÇÃO DE DOMÍNIO NO PAINEL DREAMHOST (10 min)

1. **Acesse o Painel DreamHost**
2. **Navegue**: Domains → Manage Domains
3. **Encontre**: `provaadapt.provaadapt.colegiopauliceia.com`
4. **Configure**:
   - Web directory: `/home/dh_2k8usa/public_html/provaadapt`
   - PHP: Desabilitar (não é necessário)
   - HTTPS: Ativar (Let's Encrypt grátis)

5. **Criar symlink** (se necessário):
```bash
# Criar pasta public
mkdir -p ~/public_html/provaadapt

# Copiar .htaccess para lá
cp ~/.htaccess ~/public_html/provaadapt/.htaccess
```

---

## PARTE 7: TESTE FINAL (5 min)

### 7.1 - Verificar Processo

```bash
# Ver se Gunicorn está rodando
ps aux | grep gunicorn

# Ver logs
tail -f ~/apps/provaadapt/logs/gunicorn.log
```

### 7.2 - Testar URLs

```bash
# Teste local
curl http://127.0.0.1:5000

# Teste domínio (do servidor)
curl http://provaadapt.provaadapt.colegiopauliceia.com
```

### 7.3 - Testar no Navegador

Abra: `http://provaadapt.provaadapt.colegiopauliceia.com`

**Deve aparecer**: Página de login do ProvaAdapt

**Login**:
- Email: `admin@colegiopauliceia.com`
- Senha: `Admin@2026` (se criou o admin)

---

## 🔧 TROUBLESHOOTING

### Problema 1: Erro 502 Bad Gateway
```bash
# Verificar se Gunicorn está rodando
sudo supervisorctl status provaadapt

# Se não estiver, verificar logs
tail -50 ~/apps/provaadapt/logs/gunicorn_error.log

# Reiniciar
sudo supervisorctl restart provaadapt
```

### Problema 2: Erro ao conectar MySQL
```bash
# Testar conexão manualmente
mysql -h provaadapt.provaadapt.colegiopauliceia.com -u dh_2k8usa -p prova_adapt

# Verificar .env
cat .env
```

### Problema 3: Permissões de Arquivo
```bash
# Corrigir permissões
cd ~/apps/provaadapt
chmod -R 755 .
chmod -R 777 uploads
chmod 600 .env
```

### Problema 4: Módulo não encontrado
```bash
# Verificar ambiente virtual ativo
which python  # Deve ser dentro de venv/

# Reinstalar dependências
source venv/bin/activate
pip install -r requirements.txt
```

---

## 📋 COMANDOS ÚTEIS

```bash
# Ver status
sudo supervisorctl status provaadapt

# Reiniciar
sudo supervisorctl restart provaadapt

# Parar
sudo supervisorctl stop provaadapt

# Ver logs em tempo real
tail -f ~/apps/provaadapt/logs/gunicorn.log

# Ver logs de erro
tail -f ~/apps/provaadapt/logs/gunicorn_error.log

# Reconectar screen (se usar)
screen -r provaadapt

# Listar screens
screen -ls
```

---

## 🔒 SEGURANÇA (IMPORTANTE!)

### 1. Mudar Senhas Padrão

```bash
# Editar .env e mudar SECRET_KEY
nano .env

# Mudar senha admin (se criou)
# Login no sistema e mude pelo painel
```

### 2. HTTPS (SSL)

No painel DreamHost:
- Domains → Secure Hosting (HTTPS)
- Ativar Let's Encrypt para o domínio

### 3. Firewall

```bash
# Verificar firewall
sudo ufw status

# Se estiver ativo, liberar apenas necessário
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw allow 22/tcp
```

---

## ✅ CHECKLIST FINAL

- [ ] Código transferido e dependências instaladas
- [ ] Banco MySQL conectando
- [ ] Tabelas criadas com `flask db upgrade`
- [ ] Admin criado (teste login)
- [ ] Gunicorn rodando (127.0.0.1:5000)
- [ ] Supervisor configurado (auto-restart)
- [ ] Proxy reverso (Apache/Nginx) configurado
- [ ] Domínio apontando correto
- [ ] Site acessível via `http://provaadapt.provaadapt.colegiopauliceia.com`
- [ ] Upload de PDF funciona
- [ ] Geração de prova adaptada funciona
- [ ] HTTPS ativado (Let's Encrypt)
- [ ] Senha admin mudada

---

**Deploy completo! Sistema em produção! 🎉**
