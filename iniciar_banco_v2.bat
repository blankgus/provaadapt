@echo off
echo ========================================
echo   Inicializando Banco de Dados
echo ========================================
echo.

cd /d C:\xampp\htdocs\ProvaAdapt
call venv\Scripts\activate.bat

echo Executando inicializacao...
python init_db.py

echo.
pause
