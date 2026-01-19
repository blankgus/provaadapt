@echo off
echo ========================================
echo   RECRIAR BANCO DE DADOS
echo ========================================
echo.

cd /d C:\xampp\htdocs\ProvaAdapt

echo [1/4] Parando processos Python...
taskkill /F /IM python.exe 2>nul
timeout /t 2 /nobreak >nul

echo.
echo [2/4] Limpando cache...
del /s /q *.pyc 2>nul
for /d /r . %%d in (__pycache__) do @if exist "%%d" rd /s /q "%%d" 2>nul

echo.
echo [3/4] Dropando tabelas antigas...
"C:\xampp\mysql\bin\mysql.exe" -u root -h 127.0.0.1 prova_adapt -e "DROP TABLE IF EXISTS aba_sessions, portage_assessments, adaptation_patterns, adaptations, exams, students, users;"

echo.
echo [4/4] Recriando banco...
"C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt\venv\Scripts\python.exe" init_db.py

pause
