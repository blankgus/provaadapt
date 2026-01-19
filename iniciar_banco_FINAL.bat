@echo off
echo ========================================
echo   INICIAR BANCO - Versao Corrigida
echo ========================================
echo.

cd /d C:\xampp\htdocs\ProvaAdapt

echo [1/3] Limpando cache Python...
del /s /q *.pyc 2>nul
for /d /r . %%d in (__pycache__) do @if exist "%%d" rd /s /q "%%d" 2>nul
echo OK: Cache limpo!

echo.
echo [2/3] Ativando ambiente virtual...
call venv\Scripts\activate.bat

echo.
echo [3/3] Inicializando banco de dados...
python init_db.py

echo.
pause
