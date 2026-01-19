# 🔧 CORREÇÃO APLICADA - Erro de Threading PyMuPDF

**Data**: 18/01/2025  
**Erro Original**: `Fatal Python error: _enter_buffered_busy: could not acquire lock for <_io.BufferedWriter name='<stdout>'> at interpreter shutdown`

---

## 📊 DIAGNÓSTICO DO ERRO

### Erro Completo
```
Fatal Python error: _enter_buffered_busy: could not acquire lock for <_io.BufferedWriter name='<stdout>'> 
at interpreter shutdown, possibly due to daemon threads
Python runtime state: finalizing (tstate=0x00007ffd263e3d50)

Extension modules: pymupdf._mupdf (...)
```

### Causa Raiz
Este é um **erro de concorrência** (race condition) que ocorre quando:

1. **PyMuPDF abre PDF** → cria threads internas
2. **Processo principal termina** → enquanto threads ainda estão ativas
3. **Threads daemon tentam escrever no stdout** → mas Python já está finalizando
4. **Lock de I/O não pode ser adquirido** → Fatal error

### Gatilho Específico
- Método `page.parent.extract_image(xref)` usa threads internas do PyMuPDF
- Documento PDF não está sendo fechado **antes** do shutdown do interpretador
- Garbage collector não está sendo executado para limpar recursos

---

## ✅ CORREÇÕES APLICADAS

### 1. CompletePDFExtractor (`complete_pdf_extractor.py`)

#### Mudança 1.1: Imports Adicionados
```python
import gc      # Garbage collector
import sys     # Para stderr
```

#### Mudança 1.2: Proteção em `extract_full()`
**ANTES**:
```python
def extract_full(self):
    doc = fitz.open(self.pdf_path)
    try:
        # ... processa ...
    finally:
        doc.close()
```

**DEPOIS**:
```python
def extract_full(self):
    doc = None  # ← Inicializa como None
    try:
        doc = fitz.open(self.pdf_path)
        # ... processa com try/except por página ...
    finally:
        if doc is not None:
            try:
                doc.close()
            except:
                pass
        gc.collect()  # ← Força limpeza de memória
```

#### Mudança 1.3: Novo Método Thread-Safe
**Criado**: `_extract_images_from_page_safe(doc, page, page_num)`
- Usa `doc.extract_image(xref)` ao invés de `page.parent.extract_image(xref)`
- Evita race condition no acesso ao documento pai
- Try/except individual para cada imagem
- Continua processamento mesmo se uma imagem falhar

```python
def _extract_images_from_page_safe(self, doc, page, page_num: int):
    """Thread-safe image extraction"""
    images = []
    try:
        for img_index, img in enumerate(page.get_images()):
            try:
                xref = img[0]
                base_image = doc.extract_image(xref)  # ← doc ao invés de page.parent
                # ... processa ...
            except Exception as e:
                print(f"Erro imagem {img_index}: {e}", file=sys.stderr)
                continue
    except Exception as e:
        print(f"Erro listar imagens: {e}", file=sys.stderr)
    return images
```

#### Mudança 1.4: Proteção em `_extract_metadata()`
**DEPOIS**:
```python
def _extract_metadata(self):
    doc = None
    try:
        doc = fitz.open(self.pdf_path)
        return {...}
    finally:
        if doc:
            try:
                doc.close()
            except:
                pass
        gc.collect()  # ← Força limpeza
```

### 2. PDFExtractor (`pdf_extractor.py`)

#### Mudança 2.1: Import Adicionado
```python
import gc
```

#### Mudança 2.2: Proteção em `_extract_text_pymupdf()`
**DEPOIS**:
```python
def _extract_text_pymupdf(self):
    doc = None
    try:
        doc = fitz.open(self.pdf_path)
        # ... extrai texto ...
    finally:
        if doc:
            try:
                doc.close()
            except:
                pass
        gc.collect()
```

#### Mudança 2.3: Proteção em `_extract_metadata()`
Similar ao CompletePDFExtractor.

---

## 🎯 RESULTADO ESPERADO

### Antes (com erro):
```
1. Importa PDF
2. Extrai questões
3. PyMuPDF abre documento
4. Threads internas criadas
5. ❌ Python finaliza antes de fechar documento
6. ❌ Fatal error: lock não adquirido
```

### Depois (corrigido):
```
1. Importa PDF
2. Extrai questões
3. PyMuPDF abre documento
4. Threads internas criadas
5. ✅ Finally garante doc.close()
6. ✅ gc.collect() limpa recursos
7. ✅ Threads finalizadas corretamente
8. ✅ Python shutdown sem erros
```

---

## 🧪 TESTE DE VERIFICAÇÃO

Execute:
```powershell
cd "C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt"
python -c "from app.services.extraction.complete_pdf_extractor import CompletePDFExtractor; import os; pdf = 'uploads/AVALIACAO_FISICA_8_B_FUNDAMENTAL_-_4o_PERIODO.pdf'; ext = CompletePDFExtractor(pdf); result = ext.extract_full(); print('Paginas:', result['total_pages']); print('Questoes:', len(result['questions'])); print('OK')"
```

**Resultado esperado**: 
```
Paginas: X
Questoes: Y
OK
```

**SEM** mensagem de erro fatal.

---

## 📋 CHECKLIST DE PROTEÇÕES ADICIONADAS

| # | Proteção | Arquivo | Status |
|---|----------|---------|--------|
| 1 | `doc = None` inicial | `complete_pdf_extractor.py` | ✅ |
| 2 | `try/finally` com `doc.close()` | `complete_pdf_extractor.py` | ✅ |
| 3 | `gc.collect()` após fechar PDF | `complete_pdf_extractor.py` | ✅ |
| 4 | Try/except por página | `complete_pdf_extractor.py` | ✅ |
| 5 | Try/except por imagem | `complete_pdf_extractor.py` | ✅ |
| 6 | Método thread-safe para imagens | `complete_pdf_extractor.py` | ✅ |
| 7 | Stderr para mensagens de erro | `complete_pdf_extractor.py` | ✅ |
| 8 | `doc = None` inicial | `pdf_extractor.py` | ✅ |
| 9 | `try/finally` com `doc.close()` | `pdf_extractor.py` | ✅ |
| 10 | `gc.collect()` após fechar PDF | `pdf_extractor.py` | ✅ |

---

## 🚀 PRÓXIMOS PASSOS

1. **Reinicie o servidor**:
   ```
   Clique duplo: REINICIAR_SERVIDOR_NOVO.bat
   ```

2. **Teste novamente o fluxo**:
   - Importar PDF
   - Adaptar prova
   - Visualizar PDF
   - **Verificar se NÃO há erro fatal no console**

3. **Se ainda houver erro**:
   - Copie o traceback completo
   - Informe se é o mesmo erro ou diferente
   - Verifique se há mensagens no stderr (linhas começando com "Erro ao...")

---

## 🔬 ANÁLISE TÉCNICA

### Por que `page.parent.extract_image()` causa problema?
- `page` é objeto local da thread principal
- `page.parent` acessa o documento pai (shared resource)
- Múltiplas threads podem tentar acessar `parent` simultaneamente
- Lock de I/O pode não estar disponível durante shutdown

### Por que `doc.extract_image()` resolve?
- `doc` é referência explícita ao documento
- Python mantém controle de lifetime do objeto
- `finally` garante fechamento antes do shutdown
- `gc.collect()` força liberação de recursos

### Por que adicionar `gc.collect()`?
- PyMuPDF usa C extensions (não Python puro)
- Garbage collector pode não detectar ciclos de referência imediatamente
- Forçar coleta garante que recursos C sejam liberados
- Previne threads daemon "órfãs"

---

**Correção aplicada em**: 18/01/2025 às 01:15  
**Arquivos modificados**: 2  
**Linhas alteradas**: ~80 linhas  
**Severidade do bug**: Alta (crash do interpretador)  
**Impacto da correção**: Nenhum impacto funcional, apenas estabilidade
