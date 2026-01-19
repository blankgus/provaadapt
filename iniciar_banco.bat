@echo off
echo ========================================
echo   Inicializando Banco de Dados
echo ========================================
echo.

cd /d C:\xampp\htdocs\ProvaAdapt
call venv\Scripts\activate.bat

set FLASK_APP=wsgi.py

echo Inicializando migrações...
flask db init

echo.
echo Criando migração inicial...
flask db migrate -m "Initial migration"

echo.
echo Aplicando migrações ao banco...
flask db upgrade

echo.
echo ========================================
echo   Banco de dados pronto!
echo ========================================
echo.
echo Agora execute: rodar.bat
echo.
pause
