# Script de Inicialização Completa - ProvaAdapt
# Executa: .\INICIAR_COMPLETO.ps1

Write-Host "================================================================================" -ForegroundColor Cyan
Write-Host "  PROVAADAPT - INICIALIZACAO COMPLETA" -ForegroundColor Cyan
Write-Host "================================================================================" -ForegroundColor Cyan
Write-Host ""

# 0. Verificar se está na pasta correta
$currentPath = Get-Location
if (-not (Test-Path "run.py")) {
    Write-Host "ERRO: run.py nao encontrado!" -ForegroundColor Red
    Write-Host "Execute este script dentro da pasta C:\xampp\htdocs\ProvaAdapt" -ForegroundColor Yellow
    
    $correctPath = "C:\xampp\htdocs\ProvaAdapt"
    if (Test-Path $correctPath) {
        Write-Host ""
        Write-Host "Mudando para pasta correta..." -ForegroundColor Yellow
        Set-Location $correctPath
    } else {
        Write-Host "Pasta $correctPath nao existe!" -ForegroundColor Red
        exit 1
    }
}

Write-Host "Pasta atual: $(Get-Location)" -ForegroundColor Green
Write-Host ""

Write-Host "1. Verificando dependencias Python..." -ForegroundColor Yellow

# Verificar Python
try {
    $pythonVersion = python --version 2>&1
    Write-Host "   [x] Python instalado: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "   [ ] Python NAO encontrado!" -ForegroundColor Red
    exit 1
}

# Verificar e instalar dependências
$requiredPackages = @(
    "PyMuPDF", "pdfplumber", "Pillow", 
    "flask", "flask-login", "flask-migrate", "flask-sqlalchemy", "flask-wtf",
    "pymysql", "sqlalchemy", 
    "python-dotenv", "reportlab", "weasyprint"
)
$missingPackages = @()

foreach ($package in $requiredPackages) {
    $installed = pip show $package 2>$null
    if (-not $installed) {
        $missingPackages += $package
        Write-Host "   [ ] $package - NAO INSTALADO" -ForegroundColor Red
    } else {
        Write-Host "   [x] $package - OK" -ForegroundColor Green
    }
}

if ($missingPackages.Count -gt 0) {
    Write-Host ""
    Write-Host "2. Instalando pacotes faltantes..." -ForegroundColor Yellow
    foreach ($package in $missingPackages) {
        Write-Host "   Instalando $package..." -ForegroundColor Cyan
        pip install $package --quiet
        if ($LASTEXITCODE -eq 0) {
            Write-Host "   [x] $package instalado com sucesso" -ForegroundColor Green
        } else {
            Write-Host "   [ ] Erro ao instalar $package" -ForegroundColor Red
        }
    }
} else {
    Write-Host ""
    Write-Host "2. Todas dependencias ja estao instaladas!" -ForegroundColor Green
}

Write-Host ""
Write-Host "3. Limpando cache Python..." -ForegroundColor Yellow

# Limpar cache
Get-ChildItem -Recurse -Filter "*.pyc" -ErrorAction SilentlyContinue | Remove-Item -Force -ErrorAction SilentlyContinue
Get-ChildItem -Recurse -Directory -Filter "__pycache__" -ErrorAction SilentlyContinue | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue

Write-Host "   [x] Cache limpo" -ForegroundColor Green

Write-Host ""
Write-Host "4. Verificando MySQL..." -ForegroundColor Yellow

# Verificar MySQL
$mysqlRunning = Get-Process -Name mysqld -ErrorAction SilentlyContinue
if ($mysqlRunning) {
    Write-Host "   [x] MySQL rodando (PID: $($mysqlRunning.Id))" -ForegroundColor Green
} else {
    Write-Host "   [ ] MySQL NAO esta rodando!" -ForegroundColor Red
    Write-Host "   Execute o XAMPP Control Panel e inicie o MySQL" -ForegroundColor Yellow
    $response = Read-Host "Deseja continuar mesmo assim? (s/n)"
    if ($response -ne "s") {
        exit 1
    }
}

Write-Host ""
Write-Host "5. Verificando estrutura do banco..." -ForegroundColor Yellow

# Verificar colunas do banco
try {
    $checkColumns = & "C:\xampp\mysql\bin\mysql.exe" -u root prova_adapt -e "SHOW COLUMNS FROM exams WHERE Field IN ('support_text', 'images_folder', 'full_extraction');" 2>$null
    
    if ($checkColumns -match "support_text" -and $checkColumns -match "images_folder" -and $checkColumns -match "full_extraction") {
        Write-Host "   [x] Banco atualizado com novas colunas" -ForegroundColor Green
    } else {
        Write-Host "   [ ] Colunas nao encontradas, executando migracao..." -ForegroundColor Yellow
        & "C:\xampp\mysql\bin\mysql.exe" -u root prova_adapt -e "ALTER TABLE exams ADD COLUMN IF NOT EXISTS support_text TEXT; ALTER TABLE exams ADD COLUMN IF NOT EXISTS images_folder VARCHAR(500); ALTER TABLE exams ADD COLUMN IF NOT EXISTS full_extraction JSON;" 2>$null
        Write-Host "   [x] Migracao executada" -ForegroundColor Green
    }
} catch {
    Write-Host "   [!] Nao foi possivel verificar banco (provavelmente MySQL nao esta rodando)" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "6. Verificando porta 5000..." -ForegroundColor Yellow

# Verificar se porta está em uso
$port5000 = netstat -ano | Select-String ":5000" | Select-Object -First 1
if ($port5000) {
    Write-Host "   [!] Porta 5000 em uso, encerrando processo..." -ForegroundColor Yellow
    $pidLine = $port5000.ToString()
    $parts = $pidLine -split '\s+'
    $processId = $parts[-1]
    try {
        Stop-Process -Id $processId -Force -ErrorAction SilentlyContinue
        Start-Sleep -Seconds 2
        Write-Host "   [x] Processo encerrado" -ForegroundColor Green
    } catch {
        Write-Host "   [!] Nao foi possivel encerrar processo" -ForegroundColor Yellow
    }
} else {
    Write-Host "   [x] Porta 5000 disponivel" -ForegroundColor Green
}

Write-Host ""
Write-Host "7. Verificando arquivo run.py..." -ForegroundColor Yellow

if (Test-Path "run.py") {
    Write-Host "   [x] run.py encontrado" -ForegroundColor Green
} else {
    Write-Host "   [ ] run.py NAO encontrado!" -ForegroundColor Red
    Write-Host "   Criando run.py..." -ForegroundColor Yellow
    
    $runPyContent = @"
from app import create_app, db, init_models
import os

app = create_app()

with app.app_context():
    init_models()
    db.create_all()
    print("✓ Banco de dados inicializado")

if __name__ == '__main__':
    print("=" * 80)
    print("PROVAADAPT - Sistema de Adaptação de Provas")
    print("=" * 80)
    print(f"Ambiente: {os.getenv('FLASK_ENV', 'development')}")
    print(f"URL: http://localhost:5000")
    print("=" * 80)
    
    app.run(host='0.0.0.0', port=5000, debug=True)
"@
    
    Set-Content -Path "run.py" -Value $runPyContent -Encoding UTF8
    Write-Host "   [x] run.py criado" -ForegroundColor Green
}

Write-Host ""
Write-Host "================================================================================" -ForegroundColor Cyan
Write-Host "  INICIANDO SERVIDOR FLASK" -ForegroundColor Cyan
Write-Host "================================================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Servidor iniciando em: http://localhost:5000" -ForegroundColor Green
Write-Host "Para parar: Pressione CTRL+C" -ForegroundColor Yellow
Write-Host ""

# Iniciar servidor
python run.py
