@echo off
cd /d C:\xampp\htdocs\ProvaAdapt

echo Copiando engine.py corrigido...
xcopy "C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt\app\services\adaptation\engine.py" "app\services\adaptation\" /Y /Q

echo Limpando cache...
del /s /q *.pyc 2>nul
for /d /r . %%d in (__pycache__) do @if exist "%%d" rd /s /q "%%d" 2>nul

echo Inicializando banco...
python init_db.py

pause
