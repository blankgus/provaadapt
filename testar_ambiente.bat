@echo off
echo ========================================
echo   Teste Rapido de Ambiente
echo ========================================
echo.

cd /d C:\xampp\htdocs\ProvaAdapt

echo [1] Verificando ambiente virtual...
if exist venv (
    echo OK: Ambiente virtual existe
) else (
    echo ERRO: Ambiente virtual NAO existe!
    echo Execute: INSTALAR_COMPLETO.bat
    pause
    exit /b 1
)

echo.
echo [2] Ativando ambiente virtual...
call venv\Scripts\activate.bat

echo.
echo [3] Testando Flask...
python -c "import flask; print('OK: Flask instalado -', flask.__version__)" 2>nul
if errorlevel 1 (
    echo ERRO: Flask NAO esta instalado!
    echo.
    echo SOLUCAO:
    echo Execute: INSTALAR_COMPLETO.bat
    echo.
    pause
    exit /b 1
)

echo.
echo [4] Testando SQLAlchemy...
python -c "import sqlalchemy; print('OK: SQLAlchemy instalado -', sqlalchemy.__version__)" 2>nul
if errorlevel 1 (
    echo ERRO: SQLAlchemy NAO esta instalado!
    echo Execute: INSTALAR_COMPLETO.bat
    pause
    exit /b 1
)

echo.
echo [5] Testando PyMySQL...
python -c "import pymysql; print('OK: PyMySQL instalado -', pymysql.__version__)" 2>nul
if errorlevel 1 (
    echo ERRO: PyMySQL NAO esta instalado!
    echo Execute: INSTALAR_COMPLETO.bat
    pause
    exit /b 1
)

echo.
echo [6] Verificando arquivo .env...
if exist .env (
    echo OK: Arquivo .env existe
) else (
    echo AVISO: Arquivo .env NAO existe!
    if exist env_xampp.txt (
        copy env_xampp.txt .env
        echo OK: Arquivo .env criado a partir de env_xampp.txt
    ) else (
        echo ERRO: env_xampp.txt tambem nao existe!
    )
)

echo.
echo ========================================
echo   TESTE COMPLETO
echo ========================================
echo.
echo Todas as dependencias estao OK!
echo.
echo PROXIMOS PASSOS:
echo 1. Verifique se MySQL esta rodando (XAMPP - luz verde)
echo 2. Crie banco 'prova_adapt' no phpMyAdmin
echo 3. Execute: iniciar_banco_v2.bat
echo 4. Execute: rodar.bat
echo.
pause
