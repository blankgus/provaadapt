@echo off
cd /d C:\xampp\htdocs\ProvaAdapt

echo Limpando cache...
del /s /q *.pyc 2>nul
for /d /r . %%d in (__pycache__) do @if exist "%%d" rd /s /q "%%d" 2>nul

echo Iniciando servidor...
RODAR_FINAL.bat
