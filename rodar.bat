@echo off
echo ========================================
echo   ProvaAdapt - Servidor Flask
echo ========================================
echo.

cd /d C:\xampp\htdocs\ProvaAdapt
call venv\Scripts\activate.bat

echo Iniciando servidor...
echo.
echo Acesse: http://localhost:5000
echo.
echo Pressione CTRL+C para parar o servidor
echo.

python wsgi.py
