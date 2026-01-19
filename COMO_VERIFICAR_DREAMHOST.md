# 🚀 VERIFICAÇÃO DREAMHOST - MÉTODO COPY/PASTE

**Não precisa transferir arquivo!** Copie e cole direto no SSH.

---

## OPÇÃO 1: Copy/Paste Direto (MAIS FÁCIL)

### Passo 1: Conecte via SSH
```bash
ssh seu_usuario@servidor.dreamhost.com
```

### Passo 2: Cole este código completo
```bash
echo "=== VERIFICAÇÃO DREAMHOST - ProvaAdapt ===" && \
echo "" && \
echo "1. Python:" && \
python3 --version 2>&1 || echo "ERRO: Python3 não encontrado" && \
echo "" && \
echo "2. Espaço em disco:" && \
df -h ~ | tail -1 && \
echo "" && \
echo "3. PyMuPDF (CRÍTICO):" && \
python3 -c "import fitz; print('✓ JÁ INSTALADO')" 2>/dev/null || { \
    echo "Instalando..." && \
    pip3 install --user pymupdf --quiet && \
    python3 -c "import fitz; print('✓ INSTALADO COM SUCESSO')" || \
    echo "✗ ERRO ao instalar"; \
} && \
echo "" && \
echo "4. Processos background:" && \
nohup python3 -c "import time; time.sleep(3)" > /dev/null 2>&1 & \
PID=$! && \
sleep 1 && \
if ps -p $PID > /dev/null; then \
    echo "✓ Pode rodar processos" && \
    kill $PID 2>/dev/null; \
else \
    echo "✗ Processos bloqueados"; \
fi && \
echo "" && \
echo "5. MySQL:" && \
mysql --version 2>&1 || echo "Cliente MySQL não encontrado" && \
echo "" && \
echo "=== FIM ==="
```

### Passo 3: Copie e me envie o resultado

---

## OPÇÃO 2: Comandos Individuais (MÉTODO MANUAL)

Execute um por vez e me envie os resultados:

### 1. Versão Python
```bash
python3 --version
```

### 2. Espaço em disco
```bash
df -h ~
```

### 3. Testar PyMuPDF
```bash
python3 -c "import fitz; print('PyMuPDF OK')"
```

Se der erro, tente instalar:
```bash
pip3 install --user pymupdf
python3 -c "import fitz; print('PyMuPDF OK')"
```

### 4. MySQL
```bash
mysql --version
```

### 5. Tipo de hospedagem
```bash
uname -a
cat /etc/os-release
```

### 6. Pode rodar processos?
```bash
nohup python3 -m http.server 18888 > /dev/null 2>&1 &
ps aux | grep python
kill %1
```

---

## OPÇÃO 3: Transferir Arquivo (SE PREFERIR)

### Via WinSCP ou FileZilla

1. **Conecte ao servidor DreamHost**
   - Host: servidor.dreamhost.com
   - Protocolo: SFTP
   - Usuário: seu_usuario
   - Senha: sua_senha

2. **Navegue até sua home**
   ```
   /home/seu_usuario/
   ```

3. **Faça upload do arquivo**
   ```
   Origem (PC): C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt\verificacao_rapida.sh
   Destino (Server): ~/verificacao_rapida.sh
   ```

4. **No SSH, execute**:
   ```bash
   chmod +x verificacao_rapida.sh
   ./verificacao_rapida.sh
   ```

---

## OPÇÃO 4: Criar Arquivo Direto no SSH

```bash
# 1. Conecte SSH
ssh seu_usuario@servidor.dreamhost.com

# 2. Crie arquivo
cat > verificar.sh << 'EOF'
#!/bin/bash
echo "=== VERIFICAÇÃO ==="
echo "1. Python:"
python3 --version
echo ""
echo "2. PyMuPDF:"
python3 -c "import fitz; print('OK')" 2>&1
echo ""
echo "3. Espaço:"
df -h ~ | tail -1
echo ""
echo "4. MySQL:"
mysql --version
echo "=== FIM ==="
EOF

# 3. Execute
chmod +x verificar.sh
./verificar.sh
```

---

## 📊 O QUE PRECISO SABER

Me envie o resultado de:

### ✅ Mínimo Necessário
1. **Python version**: `python3 --version`
2. **PyMuPDF funciona**: Sim/Não
3. **Espaço disco**: `df -h ~`

### 📝 Bônus (se conseguir)
4. MySQL version
5. Tipo de hospedagem (Shared/VPS/Dedicated)
6. Pode rodar processos background?

---

## 🎯 DECISÃO RÁPIDA

### SE PyMuPDF FUNCIONAR:
✅ **DreamHost viável** → Continuo com tutorial de deploy

### SE PyMuPDF FALHAR:
❌ **DreamHost inviável** → Vou preparar deploy no Render

---

**Escolha a opção mais fácil pra você e me envie o resultado!** 🚀
