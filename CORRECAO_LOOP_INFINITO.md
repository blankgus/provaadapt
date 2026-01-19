# Correção: Loop Infinito ao Importar PDF

## ❌ Problema

**Erro**: `PermissionError: [WinError 32] O arquivo já está sendo usado por outro processo`

**Causa**: Recursão infinita em `complete_pdf_extractor.py`

### Stack trace:
```
extract_full() → _smart_parse_questions() → self.extract_full() → _smart_parse_questions() → ...
```

**Linha problemática 130**:
```python
extraction = self.extract_full()  # ❌ Chama recursivamente
```

## ✅ Solução

### 1. Remover Recursão (Linha 129-133)

**ANTES**:
```python
extraction = self.extract_full()  # ❌ Loop infinito
all_images = extraction.get('images', [])
```

**DEPOIS**:
```python
# NÃO chama self.extract_full() novamente
all_images = []
for page_data in pages_data:
    all_images.extend(page_data.get('images', []))
```

### 2. Garantir Fechamento do PDF (Linha 20-56)

**ANTES**:
```python
doc = fitz.open(self.pdf_path)
# ... processa ...
doc.close()  # ❌ Não fecha se der erro
```

**DEPOIS**:
```python
doc = fitz.open(self.pdf_path)
try:
    # ... processa ...
finally:
    doc.close()  # ✅ SEMPRE fecha
```

## Arquivo Modificado

**Arquivo**: `app/services/extraction/complete_pdf_extractor.py`

**Mudanças**:
1. Linhas 20-56: `try/finally` para fechar PDF
2. Linhas 129-133: Remove recursão `self.extract_full()`

## Como Testar

### Passo 1: Liberar PDFs Travados

```powershell
# Para servidor
taskkill /F /IM python.exe

# Remove PDFs travados
cd "C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt"
Remove-Item uploads\*.pdf -Force -ErrorAction SilentlyContinue
```

### Passo 2: Reiniciar Servidor

```powershell
cd ProvaAdapt
python run.py
```

### Passo 3: Importar PDF

1. Abrir `http://localhost:5000`
2. Login
3. **Provas** → **Importar PDF**
4. Selecionar arquivo
5. Clicar "Upload"

**Resultado esperado**:
```
✓ Prova importada com sucesso!
✓ X questões extraídas
✓ Y imagens salvas
```

**NÃO deve mais mostrar**:
```
❌ PermissionError: arquivo sendo usado
❌ RecursionError: maximum recursion depth
```

## Verificação

Execute e me envie o resultado:

```powershell
cd "C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt"

# 1. Para tudo
taskkill /F /IM python.exe

# 2. Limpa uploads
Remove-Item uploads\* -Recurse -Force -ErrorAction SilentlyContinue

# 3. Inicia servidor
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd $PWD; python run.py"

# 4. Aguarda
Start-Sleep -Seconds 5

# 5. Abre navegador
Start-Process chrome "-incognito http://localhost:5000"

Write-Host "`n✅ Pronto para importar PDF!" -ForegroundColor Green
Write-Host "Vá em: Provas → Importar PDF" -ForegroundColor Yellow
Write-Host "Se der erro, copie traceback do console`n" -ForegroundColor Yellow
```

## Debug

Se ainda der erro, verificar console:

### Erro de recursão:
```
RecursionError: maximum recursion depth exceeded
```
**Solução**: Reiniciar servidor (código foi corrigido)

### Erro de permissão:
```
PermissionError: [WinError 32]
```
**Causa**: PDF ainda aberto em outro programa  
**Solução**:
```powershell
# Fecha todos os PDFs
Get-Process | Where-Object {$_.MainWindowTitle -like "*AVALIACAO*"} | Stop-Process -Force

# Ou fecha Adobe/Foxit manualmente
```

### Erro de caminho:
```
FileNotFoundError: PDF não encontrado
```
**Solução**: Usar caminho absoluto ou verificar permissões

---

**Data**: 2026-01-18 17:00  
**Status**: ✅ Recursão corrigida  
**Arquivos**: 1 modificado  
**Prioridade**: ALTA (bloqueava upload)
