#!/bin/bash

echo "=========================================="
echo "VERIFICAÇÃO DREAMHOST - ProvaAdapt"
echo "=========================================="
echo ""

# 1. Sistema Operacional
echo "1. SISTEMA OPERACIONAL"
echo "----------------------"
uname -a
cat /etc/os-release 2>/dev/null || cat /etc/redhat-release 2>/dev/null || echo "Não identificado"
echo ""

# 2. Python
echo "2. PYTHON"
echo "---------"
python3 --version 2>/dev/null || echo "Python3 não encontrado"
which python3
pip3 --version 2>/dev/null || echo "pip3 não encontrado"
echo ""

# 3. Espaço em Disco
echo "3. ESPAÇO EM DISCO"
echo "------------------"
df -h ~ | grep -v Filesystem
quota -s 2>/dev/null || echo "Sem quota definida (ou sem permissão para ver)"
echo ""

# 4. MySQL
echo "4. MYSQL"
echo "--------"
mysql --version 2>/dev/null || echo "Cliente MySQL não encontrado"
echo ""

# 5. Teste de Escrita
echo "5. TESTE DE ESCRITA"
echo "-------------------"
TEST_DIR=~/test_provaadapt_$$
mkdir -p $TEST_DIR && echo "✓ Pode criar pastas" || echo "✗ ERRO ao criar pastas"
touch $TEST_DIR/test.txt && echo "✓ Pode criar arquivos" || echo "✗ ERRO ao criar arquivos"
rm -rf $TEST_DIR && echo "✓ Pode deletar arquivos" || echo "✗ ERRO ao deletar"
echo ""

# 6. Teste Virtual Environment
echo "6. AMBIENTE VIRTUAL"
echo "-------------------"
VENV_TEST=~/test_venv_$$
python3 -m venv $VENV_TEST 2>/dev/null && echo "✓ Pode criar venv" || echo "✗ ERRO ao criar venv"
if [ -d "$VENV_TEST" ]; then
    source $VENV_TEST/bin/activate
    pip --version && echo "✓ pip funciona no venv" || echo "✗ pip não funciona"
    deactivate
    rm -rf $VENV_TEST
fi
echo ""

# 7. Teste Instalação PyMuPDF
echo "7. TESTE PYMUPDF (CRÍTICO)"
echo "--------------------------"
python3 -c "import fitz; print('✓ PyMuPDF JÁ INSTALADO')" 2>/dev/null || {
    echo "PyMuPDF não instalado, tentando instalar..."
    pip3 install --user pymupdf --quiet 2>/dev/null && {
        python3 -c "import fitz; print('✓ PyMuPDF INSTALADO COM SUCESSO')" 2>/dev/null || echo "✗ ERRO: PyMuPDF instalou mas não importa"
    } || echo "✗ ERRO: Não foi possível instalar PyMuPDF"
}
echo ""

# 8. Processos Persistentes
echo "8. PROCESSOS PERSISTENTES"
echo "-------------------------"
nohup python3 -m http.server 18888 > /dev/null 2>&1 &
TEST_PID=$!
sleep 2
if ps -p $TEST_PID > /dev/null; then
    echo "✓ Pode rodar processos em background"
    kill $TEST_PID 2>/dev/null
else
    echo "✗ Processos background podem ser bloqueados"
fi
echo ""

# 9. Supervisor
echo "9. SUPERVISOR (OPCIONAL)"
echo "------------------------"
which supervisorctl 2>/dev/null && echo "✓ Supervisor disponível" || echo "ℹ Supervisor não encontrado (não é crítico)"
echo ""

# 10. Servidor Web
echo "10. SERVIDOR WEB"
echo "----------------"
which apache2 2>/dev/null && echo "✓ Apache disponível" || echo "Apache não encontrado"
which nginx 2>/dev/null && echo "✓ Nginx disponível" || echo "Nginx não encontrado"
echo ""

# 11. Memória RAM
echo "11. MEMÓRIA RAM"
echo "---------------"
free -h 2>/dev/null || echo "Comando free não disponível"
echo ""

# 12. Bibliotecas Sistema (para compilação)
echo "12. BIBLIOTECAS SISTEMA"
echo "-----------------------"
ldconfig -p 2>/dev/null | grep -q libjpeg && echo "✓ libjpeg encontrada" || echo "⚠ libjpeg não encontrada"
ldconfig -p 2>/dev/null | grep -q libpng && echo "✓ libpng encontrada" || echo "⚠ libpng não encontrada"
ldconfig -p 2>/dev/null | grep -q libz && echo "✓ zlib encontrada" || echo "⚠ zlib não encontrada"
echo ""

# RESUMO
echo "=========================================="
echo "RESUMO"
echo "=========================================="
echo ""
echo "Execute este relatório e envie o resultado completo."
echo "Isso ajudará a determinar se DreamHost é viável ou se Render é melhor opção."
echo ""
echo "Comandos úteis:"
echo "  - Salvar em arquivo: ./verificar_dreamhost.sh > relatorio.txt 2>&1"
echo "  - Ver arquivo: cat relatorio.txt"
echo ""
