# Guia de Correção Completa - ProvaAdapt

## Problema Atual

1. ❌ Visualização mostra JSON cru (não HTML)
2. ⚠️ PDF gerado mas sem imagens
3. ❌ Erro ao baixar PDF

## Correções Aplicadas

### 1. Template Auto-Reload (config.py)
```python
TEMPLATES_AUTO_RELOAD = True
SEND_FILE_MAX_AGE_DEFAULT = 0
```

### 2. Tratamento de Erro Melhorado (adaptations.py)
- Verifica se PDF foi criado
- Logs detalhados de erro no console
- Flash message com erro específico

### 3. Visualização HTML (view.html)
- Cards para cada questão
- HTML renderizado (`|safe`)
- Radio buttons para alternativas
- Espaço para dissertativas

## Como Aplicar (PASSO A PASSO)

### Passo 1: Parar Servidor Completamente
```powershell
taskkill /F /IM python.exe
```

### Passo 2: Limpar Cache
```powershell
cd ProvaAdapt
Remove-Item -Recurse -Force __pycache__, app/__pycache__, app/*/__pycache__ -ErrorAction SilentlyContinue
```

### Passo 3: Iniciar Servidor
```powershell
cd ProvaAdapt
python run.py
```

### Passo 4: Abrir em Modo Anônimo
```
Ctrl+Shift+N (Chrome)
http://localhost:5000
```

### Passo 5: Testar
1. **Importar prova** (se não tiver)
2. **Adaptar** para um aluno
3. **Verificar console** se há erros durante geração de PDF
4. **Ver adaptação** - deve mostrar HTML, não JSON
5. **Baixar PDF** - deve funcionar

## Verificação

### Se visualização ainda mostra JSON:

1. **Ctrl+Shift+R** (hard reload) na página
2. **Verificar console do Flask** - deve mostrar:
   ```
   * Debug mode: on
   * Restarting with stat
   * Debugger is active!
   ```
3. **Abrir DevTools** (F12) → Network → Recarregar → Ver se `view.html` foi recarregado

### Se erro ao gerar PDF:

1. **Olhar console do Flask** - vai mostrar traceback completo
2. **Verificar pasta uploads** - deve ter PDF:
   ```powershell
   Get-ChildItem uploads -Recurse -Filter "*.pdf"
   ```
3. **Erros comuns**:
   - `ReportLab paraparser error` → HTML malformado no statement
   - `FileNotFoundError` → Pasta uploads não existe
   - `PermissionError` → PDF aberto em outro programa

### Se imagens não aparecem:

1. **Verificar imagens extraídas**:
   ```powershell
   Get-ChildItem uploads -Recurse -Filter "*.png"
   ```
2. **Problema**: Prova de Física não tem imagens reais (só logo)
3. **Solução**: Importar prova com imagens de gráficos/diagramas

## Teste Manual

Execute no PowerShell:
```powershell
cd ProvaAdapt

# 1. Para servidor
taskkill /F /IM python.exe

# 2. Limpa cache
Remove-Item -Recurse -Force __pycache__, app/__pycache__ -ErrorAction SilentlyContinue

# 3. Inicia servidor
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd $PWD; python run.py"

# 4. Aguarda 5 segundos
Start-Sleep -Seconds 5

# 5. Abre navegador
Start-Process chrome "-incognito http://localhost:5000"

Write-Host "`n✅ Servidor iniciado e navegador aberto!" -ForegroundColor Green
Write-Host "Faça login e teste a adaptação.`n" -ForegroundColor Yellow
```

## Logs Importantes

Ao adaptar, console deve mostrar:
```
Adaptação criada com sucesso
PDF gerado: uploads/prova_adaptada_Lucas_Blank_20260118_HHMMSS.pdf
```

Se houver erro, mostrará:
```
================================================================================
ERRO AO ADAPTAR PROVA:
================================================================================
[Detalhes completos do erro]
================================================================================
```

## Próximos Passos

Após aplicar correções:
1. ✅ Reiniciar servidor
2. ✅ Testar adaptação
3. ✅ Verificar visualização HTML
4. ✅ Baixar PDF
5. ✅ Reportar erro específico (se houver)

---

**Última atualização**: 2026-01-18 16:20  
**Status**: Aguardando teste do usuário
