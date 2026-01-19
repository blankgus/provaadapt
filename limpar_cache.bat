@echo off
echo ========================================
echo   Limpando Cache Python
echo ========================================
echo.

cd /d C:\xampp\htdocs\ProvaAdapt

echo Removendo arquivos .pyc e __pycache__...

REM Limpar cache da raiz
del /s /q *.pyc 2>nul
for /d /r . %%d in (__pycache__) do @if exist "%%d" rd /s /q "%%d"

echo.
echo Cache limpo!
echo.
echo Agora execute: iniciar_banco_v2.bat
echo.
pause
