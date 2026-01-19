@echo off
REM =====================================================
REM Script de Reinicializacao do Servidor Flask
REM ProvaAdapt - Sistema de Adaptacao de Provas
REM =====================================================

echo.
echo ========================================
echo  REINICIANDO SERVIDOR PROVAADAPT
echo ========================================
echo.

echo [1/3] Encerrando processos Python...
taskkill /F /IM python.exe /T 2>nul
if %errorlevel% == 0 (
    echo       Processos encerrados com sucesso!
) else (
    echo       Nenhum processo Python encontrado.
)

echo.
echo [2/3] Aguardando 2 segundos...
timeout /t 2 /nobreak >nul

echo.
echo [3/3] Iniciando servidor Flask...
echo.
echo ========================================
echo  SERVIDOR FLASK INICIANDO
echo ========================================
echo.
echo Acesse: http://localhost:5000
echo Pressione Ctrl+C para parar o servidor
echo.

cd /d "%~dp0"
python run.py

pause
