# Script de Instalação Automática - ProvaAdapt com XAMPP
# Execute: .\instalar.ps1

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  ProvaAdapt - Instalação com XAMPP    " -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Verificar Python
Write-Host "1. Verificando Python..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "   ✓ $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "   ✗ Python não encontrado!" -ForegroundColor Red
    Write-Host "   Instale Python 3.11+ em: https://www.python.org/downloads/" -ForegroundColor Red
    exit 1
}

# Verificar se está na pasta correta
if (-not (Test-Path "wsgi.py")) {
    Write-Host "   ✗ Execute este script na pasta ProvaAdapt!" -ForegroundColor Red
    exit 1
}

# Criar ambiente virtual
Write-Host ""
Write-Host "2. Criando ambiente virtual..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "   ! Ambiente virtual já existe, pulando..." -ForegroundColor Yellow
} else {
    python -m venv venv
    Write-Host "   ✓ Ambiente virtual criado" -ForegroundColor Green
}

# Ativar ambiente virtual
Write-Host ""
Write-Host "3. Ativando ambiente virtual..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1
Write-Host "   ✓ Ambiente virtual ativado" -ForegroundColor Green

# Atualizar pip
Write-Host ""
Write-Host "4. Atualizando pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip --quiet
Write-Host "   ✓ pip atualizado" -ForegroundColor Green

# Instalar dependências
Write-Host ""
Write-Host "5. Instalando dependências (pode demorar 2-3 minutos)..." -ForegroundColor Yellow
pip install -r requirements.txt --quiet
Write-Host "   ✓ Dependências instaladas" -ForegroundColor Green

# Testar conexão MySQL
Write-Host ""
Write-Host "6. Testando conexão com MySQL do XAMPP..." -ForegroundColor Yellow
Write-Host ""
python test_mysql.py

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  PRÓXIMOS PASSOS                      " -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. Verifique se o MySQL do XAMPP está rodando (luz verde)" -ForegroundColor White
Write-Host "2. Abra http://localhost/phpmyadmin" -ForegroundColor White
Write-Host "3. Crie o banco de dados 'prova_adapt'" -ForegroundColor White
Write-Host "4. Execute: " -ForegroundColor White -NoNewline
Write-Host "flask db init" -ForegroundColor Yellow
Write-Host "5. Execute: " -ForegroundColor White -NoNewline
Write-Host "flask db migrate -m 'Initial'" -ForegroundColor Yellow
Write-Host "6. Execute: " -ForegroundColor White -NoNewline
Write-Host "flask db upgrade" -ForegroundColor Yellow
Write-Host "7. Execute: " -ForegroundColor White -NoNewline
Write-Host "python wsgi.py" -ForegroundColor Yellow
Write-Host ""
Write-Host "Acesse: http://localhost:5000" -ForegroundColor Green
Write-Host ""
