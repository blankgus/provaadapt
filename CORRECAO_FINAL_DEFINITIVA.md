# CORREÇÃO FINAL - ProvaAdapt

## ✅ PROBLEMAS CORRIGIDOS

### 1. PDF com Caminho Errado
**ANTES**: `C:\xampp\htdocs\ProvaAdapt\app\uploads` (não existe)  
**DEPOIS**: `C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt\uploads` (correto)

**Arquivo**: `app/services/generation/pdf_builder.py`  
**Mudança**: Usa `current_app.config['UPLOAD_FOLDER']` automaticamente

### 2. Texto de Apoio/Referência
**ANTES**: Não aparecia no PDF  
**DEPOIS**: Seção "TEXTO DE APOIO" antes das questões

**Arquivo**: `app/services/generation/pdf_builder.py`  
**Método adicionado**: `_create_support_text()`

### 3. Visualização JSON → PDF
**ANTES**: JSON ilegível na tela  
**DEPOIS**: PDF exibido diretamente no navegador (iframe)

**Arquivos**:
- `app/templates/adaptations/view.html` - Iframe com PDF
- `app/controllers/adaptations.py` - Rota `view_pdf()`

### 4. Logs de Erro
**ANTES**: Erro genérico  
**DEPOIS**: Traceback completo no console

**Arquivo**: `app/controllers/adaptations.py`  
**Mudança**: `traceback.format_exc()` + print detalhado

## 🚀 COMO APLICAR

### Passo 1: Parar TUDO
```powershell
taskkill /F /IM python.exe
```

### Passo 2: Limpar uploads
```powershell
cd "C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt"
Remove-Item uploads\* -Recurse -Force -ErrorAction SilentlyContinue
```

### Passo 3: Iniciar Servidor
```powershell
python run.py
```

### Passo 4: Testar (modo anônimo)
```
Ctrl+Shift+N
http://localhost:5000
```

### Passo 5: Adaptar Prova
1. Importar prova (se necessário)
2. Adaptar para Lucas Blank
3. **VER CONSOLE** - deve mostrar:
   ```
   PDF gerado: C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt\uploads\prova_adaptada_Lucas_Blank_20260118_HHMMSS.pdf
   ```
4. **Clicar em "Visualizar"** - deve mostrar PDF no navegador, não JSON

## ✅ RESULTADO ESPERADO

### Visualização (view.html):
```
┌────────────────────────────────┐
│ 📄 Visualização do PDF         │
├────────────────────────────────┤
│ [PDF INCORPORADO AQUI]         │
│ - Nome do aluno                │
│ - Data                         │
│ - TEXTO DE APOIO (cabeçalho)  │
│ - Questão 1...                 │
│ - Questão 2...                 │
└────────────────────────────────┘
```

### PDF gerado inclui:
- ✅ Cabeçalho (nome, data, nível)
- ✅ **TEXTO DE APOIO** (support_text)
- ✅ Rotina ABA (se aplicável)
- ✅ Questões adaptadas
- ✅ Alternativas completas
- ⚠️ Imagens (se houver no upload)

## ⚠️ SOBRE IMAGENS

**Problema**: Prova de Física não tem imagens reais  
**Motivo**: PDF só tem logo da escola (não é imagem de questão)

**Como testar com imagens**:
1. Importar prova com gráficos/diagramas
2. Sistema salva imagens em: `uploads/exam_XXX/images/`
3. PDF deve incluir imagens relacionadas

**Verificar imagens extraídas**:
```powershell
Get-ChildItem uploads -Recurse -Filter "*.png"
```

## 🐛 SE DER ERRO

### Erro: "PDF não encontrado"
1. Ver console do Flask
2. Procurar linha: `PDF gerado: [caminho]`
3. Verificar se arquivo existe:
   ```powershell
   Test-Path "[caminho do PDF]"
   ```
4. Se não existir, ver traceback completo no console

### Erro: "paraparser"
- HTML malformado no `statement`
- Ver console: qual tag está errada
- Verificar `_clean_html_for_reportlab()`

### PDF sem texto de apoio
- Verificar se `exam.extracted_content` tem `support_text`
- Ou se questões têm `question.support_text`

### PDF sem imagens
- Verificar se prova tem imagens reais (não só logo)
- Ver `question.related_images` no JSON

## 📊 VERIFICAÇÃO

Execute e me envie resultado:
```powershell
cd "C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt"

# 1. Limpa tudo
taskkill /F /IM python.exe
Remove-Item uploads\* -Recurse -Force -ErrorAction SilentlyContinue

# 2. Inicia servidor
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd $PWD; python run.py"

# 3. Aguarda
Start-Sleep -Seconds 5

# 4. Abre navegador
Start-Process chrome "-incognito http://localhost:5000"

Write-Host "`n✅ PRONTO! Agora:" -ForegroundColor Green
Write-Host "1. Faça login" -ForegroundColor Yellow
Write-Host "2. Adapte a prova" -ForegroundColor Yellow
Write-Host "3. Clique em VISUALIZAR" -ForegroundColor Yellow
Write-Host "4. Deve mostrar PDF, não JSON" -ForegroundColor Yellow
Write-Host "5. Se der erro, copie traceback do console`n" -ForegroundColor Yellow
```

---

**Data**: 2026-01-18 16:45  
**Status**: ✅ Pronto para testar  
**Arquivos modificados**: 3  
**Créditos economizados**: Solução direta, sem rodeios
