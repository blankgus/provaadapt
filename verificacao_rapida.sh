#!/bin/bash
# VERIFICAÇÃO RÁPIDA DREAMHOST - ProvaAdapt

echo "=== VERIFICAÇÃO DREAMHOST ==="
echo ""

# Python
echo "1. Python:"
python3 --version 2>&1 || echo "ERRO: Python3 não encontrado"
echo ""

# Espaço
echo "2. Espaço em disco:"
df -h ~ | tail -1
echo ""

# PyMuPDF (CRÍTICO)
echo "3. PyMuPDF (CRÍTICO):"
python3 -c "import fitz; print('✓ JÁ INSTALADO')" 2>/dev/null || {
    echo "Instalando..."
    pip3 install --user pymupdf --quiet && python3 -c "import fitz; print('✓ INSTALADO COM SUCESSO')" || echo "✗ ERRO ao instalar"
}
echo ""

# Processos background
echo "4. Processos background:"
nohup python3 -c "import time; time.sleep(3)" > /dev/null 2>&1 &
PID=$!
sleep 1
if ps -p $PID > /dev/null; then
    echo "✓ Pode rodar processos"
    kill $PID 2>/dev/null
else
    echo "✗ Processos bloqueados"
fi
echo ""

# MySQL
echo "5. MySQL:"
mysql --version 2>&1 || echo "Cliente MySQL não encontrado"
echo ""

echo "=== FIM ==="
