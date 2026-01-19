Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   ProvaAdapt - Iniciando Servidor" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Set-Location "C:\xampp\htdocs\ProvaAdapt"

Write-Host "Limpando cache Python..." -ForegroundColor Yellow
Get-ChildItem -Recurse -Filter "*.pyc" -ErrorAction SilentlyContinue | Remove-Item -Force -ErrorAction SilentlyContinue
Get-ChildItem -Recurse -Directory -Filter "__pycache__" -ErrorAction SilentlyContinue | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
Write-Host "OK!" -ForegroundColor Green

Write-Host ""
Write-Host "Iniciando servidor Flask..." -ForegroundColor Yellow
Write-Host "Acesse: http://localhost:5000" -ForegroundColor Green
Write-Host "Pressione CTRL+C para parar" -ForegroundColor Yellow
Write-Host ""

& "C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt\venv\Scripts\python.exe" wsgi.py
