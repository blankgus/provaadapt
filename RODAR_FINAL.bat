@echo off
echo ========================================
echo   ProvaAdapt - Servidor Flask
echo ========================================
echo.

cd /d C:\xampp\htdocs\ProvaAdapt

echo Iniciando servidor...
echo.
echo Acesse: http://localhost:5000
echo.
echo Pressione CTRL+C para parar o servidor
echo.

"C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt\venv\Scripts\python.exe" wsgi.py
