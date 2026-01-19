@echo off
echo ========================================
echo   ProvaAdapt - Instalacao Automatica
echo ========================================
echo.

cd /d C:\xampp\htdocs\ProvaAdapt

echo 1. Verificando Python...
python --version
if errorlevel 1 (
    echo ERRO: Python nao encontrado!
    pause
    exit /b 1
)

echo.
echo 2. Ativando ambiente virtual...
call venv\Scripts\activate.bat

echo.
echo 3. Atualizando pip...
python -m pip install --upgrade pip --quiet

echo.
echo 4. Instalando dependencias (pode demorar 2-3 minutos)...
pip install -r requirements.txt --quiet

echo.
echo 5. Configurando .env...
if not exist .env (
    if exist env_xampp.txt (
        copy env_xampp.txt .env
        echo Arquivo .env criado!
    ) else (
        echo AVISO: env_xampp.txt nao encontrado!
    )
) else (
    echo Arquivo .env ja existe!
)

echo.
echo 6. Testando conexao MySQL...
python test_mysql.py

echo.
echo ========================================
echo   PROXIMOS PASSOS
echo ========================================
echo.
echo 1. Verifique se MySQL do XAMPP esta rodando (luz verde)
echo 2. Abra http://localhost/phpmyadmin
echo 3. Crie banco de dados: prova_adapt
echo 4. Execute: iniciar_banco.bat
echo 5. Execute: rodar.bat
echo.
pause
