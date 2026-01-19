@echo off
echo ========================================
echo   LIMPEZA COMPLETA E RECOPIA
echo ========================================
echo.

cd /d C:\xampp\htdocs\ProvaAdapt

echo [1/4] Parando qualquer processo Python...
taskkill /F /IM python.exe 2>nul
timeout /t 2 /nobreak >nul

echo.
echo [2/4] Removendo TODOS os arquivos cache...
del /s /q *.pyc 2>nul
for /d /r . %%d in (__pycache__) do @if exist "%%d" rd /s /q "%%d" 2>nul

echo.
echo [3/4] Copiando arquivos corrigidos...
xcopy "C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt\app\*.py" "app\" /Y /Q
xcopy "C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt\app\models\*.py" "app\models\" /Y /Q
xcopy "C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt\app\controllers\*.py" "app\controllers\" /Y /Q
xcopy "C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt\init_db.py" "." /Y /Q

echo.
echo [4/4] Limpando cache novamente...
del /s /q *.pyc 2>nul
for /d /r . %%d in (__pycache__) do @if exist "%%d" rd /s /q "%%d" 2>nul

echo.
echo ========================================
echo   LIMPEZA E RECOPIA CONCLUIDA!
echo ========================================
echo.
echo Agora execute: iniciar_banco_FINAL.bat
echo.
pause
