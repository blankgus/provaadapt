#!/bin/bash
# Script de Deploy Automático - ProvaAdapt DreamHost
# Execute: bash deploy_auto.sh

set -e  # Para em caso de erro

echo "=========================================="
echo "DEPLOY AUTOMÁTICO - ProvaAdapt"
echo "=========================================="
echo ""

# Variáveis
APP_DIR="/home/dh_2k8usa/apps/provaadapt"
MYSQL_HOST="provaadapt.provaadapt.colegiopauliceia.com"
MYSQL_USER="dh_2k8usa"
MYSQL_PASS="10xP20To30"
MYSQL_DB="prova_adapt"

# 1. Criar estrutura
echo "1. Criando estrutura de pastas..."
mkdir -p $APP_DIR/logs
cd $APP_DIR

# 2. Ambiente virtual
echo "2. Criando ambiente virtual..."
python3 -m venv venv
source venv/bin/activate

# 3. Atualizar pip
echo "3. Atualizando pip..."
pip install --upgrade pip

# 4. Instalar dependências básicas
echo "4. Instalando dependências..."
pip install flask flask-sqlalchemy flask-login flask-migrate flask-wtf
pip install pymysql cryptography
pip install pymupdf pdfplumber pillow reportlab
pip install python-dotenv gunicorn

# 5. Criar .env
echo "5. Criando arquivo .env..."
cat > .env << EOF
FLASK_APP=run.py
FLASK_ENV=production
SECRET_KEY=$(python3 -c 'import secrets; print(secrets.token_hex(32))')
DATABASE_URL=mysql+pymysql://$MYSQL_USER:$MYSQL_PASS@$MYSQL_HOST/$MYSQL_DB
UPLOAD_FOLDER=$APP_DIR/uploads
EOF
chmod 600 .env

# 6. Criar script de inicialização
echo "6. Criando script de start..."
cat > start.sh << 'EOF'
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
         run:app
EOF
chmod +x start.sh

# 7. Inicializar banco (se código já estiver presente)
if [ -f "run.py" ]; then
    echo "7. Inicializando banco de dados..."
    export FLASK_APP=run.py
    export FLASK_ENV=production
    
    # Criar tabelas
    flask db init 2>/dev/null || echo "Migrações já inicializadas"
    flask db migrate -m "Initial migration" 2>/dev/null || echo "Sem mudanças para migrar"
    flask db upgrade
else
    echo "7. AVISO: run.py não encontrado. Transfira o código antes de continuar."
fi

echo ""
echo "=========================================="
echo "DEPLOY BÁSICO CONCLUÍDO!"
echo "=========================================="
echo ""
echo "PRÓXIMOS PASSOS:"
echo "1. Transfira o código da aplicação para: $APP_DIR"
echo "2. Execute: source venv/bin/activate"
echo "3. Execute: pip install -r requirements.txt"
echo "4. Execute: flask db upgrade"
echo "5. Inicie: ./start.sh"
echo ""
