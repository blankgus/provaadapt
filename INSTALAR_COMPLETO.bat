@echo off
echo ========================================
echo   ProvaAdapt - Instalacao Completa
echo   XAMPP htdocs
echo ========================================
echo.

cd /d C:\xampp\htdocs\ProvaAdapt

echo [1/6] Verificando Python...
python --version
if errorlevel 1 (
    echo.
    echo ERRO: Python nao encontrado!
    echo Instale Python 3.11+ em: https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo.
echo [2/6] Criando ambiente virtual (se necessario)...
if not exist venv (
    python -m venv venv
    echo Ambiente virtual criado!
) else (
    echo Ambiente virtual ja existe!
)

echo.
echo [3/6] Ativando ambiente virtual...
call venv\Scripts\activate.bat

echo.
echo [4/6] Atualizando pip...
python -m pip install --upgrade pip

echo.
echo [5/6] Instalando dependencias (aguarde 2-3 minutos)...
pip install Flask==3.0.0
pip install Flask-SQLAlchemy==3.1.1
pip install Flask-Login==0.6.3
pip install Flask-Migrate==4.0.5
pip install Flask-CORS==4.0.0
pip install PyMySQL==1.1.0
pip install cryptography==41.0.7
pip install SQLAlchemy==2.0.23
pip install bcrypt==4.1.2
pip install python-dotenv==1.0.0
pip install PyMuPDF==1.23.8
pip install pdfplumber==0.10.3
pip install pytesseract==0.3.10
pip install Pillow==10.1.0
pip install reportlab==4.0.7
pip install WeasyPrint==60.1
pip install python-dateutil==2.8.2
pip install Werkzeug==3.0.1

echo.
echo [6/6] Configurando .env...
if not exist .env (
    copy env_xampp.txt .env
    echo Arquivo .env criado!
) else (
    echo Arquivo .env ja existe!
)

echo.
echo ========================================
echo   INSTALACAO CONCLUIDA!
echo ========================================
echo.
echo PROXIMOS PASSOS:
echo.
echo 1. Abra XAMPP Control Panel
echo 2. Inicie MySQL (botao Start - deve ficar verde)
echo 3. Abra http://localhost/phpmyadmin
echo 4. Crie banco de dados: prova_adapt
echo    - Clique em "Novo"
echo    - Nome: prova_adapt
echo    - Agrupamento: utf8mb4_unicode_ci
echo    - Clique em "Criar"
echo.
echo 5. Execute: iniciar_banco_v2.bat
echo 6. Execute: rodar.bat
echo.
echo ========================================
echo.
pause
