@echo off
echo ========================================
echo   INICIAR BANCO - VERSAO FINAL
echo ========================================
echo.

cd /d C:\xampp\htdocs\ProvaAdapt

echo [1/3] Limpando cache Python...
del /s /q *.pyc 2>nul
for /d /r . %%d in (__pycache__) do @if exist "%%d" rd /s /q "%%d" 2>nul
echo OK!

echo.
echo [2/3] Copiando engine.py corrigido...
xcopy "C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt\app\services\adaptation\engine.py" "app\services\adaptation\" /Y /Q

echo.
echo [3/3] Inicializando banco de dados...
"C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt\venv\Scripts\python.exe" init_db.py

echo.
pause
