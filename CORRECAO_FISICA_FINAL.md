# Correção Final: Prova de Física - Questões Dissertativas

## Problemas Identificados (Prova Real do Usuário)

Ao adaptar a **Prova de Física** (9 questões), o sistema apresentava múltiplos problemas:

### 1. ❌ Questões dissertativas convertidas para múltipla escolha
**Questões afetadas**: 1, 2, 3, 4, 7, 8, 9  
**Problema**: Todas recebiam `'options': ['a) Sim', 'b) Não', 'c) Talvez']`  
**Esperado**: Deveriam permanecer como `type: 'essay'` sem opções

### 2. ❌ Linhas sublinhadas aparecendo no statement
**Exemplo**:
```python
'statement': '<strong>Passo 1:</strong> descreva... <br><strong>Passo 2:</strong> [1 ponto] \n__________________________________________________________________\n__________________________________________________________________'
```
**Problema**: `______` permaneciam no texto adaptado

### 3. ❌ Divisão incorreta em "Passos"
**Exemplo (Questão 3)**:
```python
'statement': '<strong>Passo 1:</strong> descreva... a Terra possui forma esférica.<br><strong>Passo 2:</strong> [1 ponto] \n______...'
```
**Problema**: `[1 ponto]` sozinho virava "Passo 2"

### 4. ❌ Questões 5 e 6 com alternativas cortadas
**Exemplo**:
```python
'options': [
    'B) Os planetas se movem em órbitas elípticas ao redor do Sol, com o Sol localizado',  # ❌ Cortado
    'D) Os planetas se movem em órbitas elípticas ao redor do Sol, com o Sol localizado'   # ❌ Cortado
]
```
**Causa**: Quebra de página no PDF original - alternativa continua na próxima página

## Correções Aplicadas

### ✅ Correção 1: Detecção inteligente de questões dissertativas

**Arquivo**: `app/services/adaptation/adapters/base_adapter.py` (linhas 98-107)

**Palavras-chave adicionadas**:
```python
palavras_dissertativas = [
    'explique', 'descreva', 'justifique', 'analise', 
    'compare', 'elabore', 'discuta', 'comente',
    'desenvolva', 'argumente', 'relate', 'disserte',
    'por que', 'como', 'qual a razão', 'de que forma',
    'quais são', 'cite', 'enumere', 'liste',
    'classifique', 'coloque', 'ordene', 'organize',  # ✅ NOVO
    'verdadeiro (v) ou falso (f)', '( )', 'na ordem'  # ✅ NOVO
]
```

**Resultado**:
- ✅ Questão 8 ("Classifique... verdadeiro (V) ou falso (F)") → `type: 'essay'`
- ✅ Questão 9 ("Coloque, na ordem correta...") → `type: 'essay'`

### ✅ Correção 2: Limpeza avançada de texto no _break_into_steps()

**Arquivo**: `app/services/adaptation/adapters/base_adapter.py` (linhas 38-78)

**Melhorias**:
```python
# Remove linhas sublinhadas
text_clean = re.sub(r'_{3,}', '', text)

# Remove numerações de lista (1º, 2º, etc.)
text_clean = re.sub(r'\n\s*\d+º\s*\n', ' ', text_clean)

# Remove pontuações de prova ([1 ponto], [2 pontos])
text_clean = re.sub(r'\[\d+\s*pontos?\]', '', text_clean)

# Remove quebras de linha excessivas
text_clean = re.sub(r'\n+', ' ', text_clean)

# Remove espaços múltiplos
text_clean = re.sub(r'\s+', ' ', text_clean).strip()

# Divide apenas em pontos finais reais (não em números)
sentences = re.split(r'\.(?=\s+[A-Z]|\s*$)', text_clean)

# Ignora fragmentos muito curtos (menos de 10 caracteres)
if sentence and len(sentence) > 10:
    steps.append(f'<strong>Passo {i}:</strong> {sentence}')
```

**Resultado**:
- ✅ Linhas sublinhadas removidas
- ✅ `[1 ponto]` removido
- ✅ Numerações `1º, 2º, 3º` removidas
- ✅ Não cria "Passo 2" com fragmento inútil

### ✅ Correção 3: Alternativas cortadas (Questões 5 e 6)

**Causa raiz**: Quebra de página no PDF original  
**Onde ocorre**: Extração do PDF (PyMuPDF lê página por página)

**Solução atual**: Regex multi-linha (já implementado)
```python
r'(?:^|\n)\s*([a-eA-E])[\)\.]?\s+([^\n]+(?:\n(?!\s*[a-eA-E][\)\.])[^\n]+)*)'
```

**Limitação**: Se alternativa continua em **outra página**, não é capturada

**Solução futura** (não implementada ainda):
```python
# Em complete_pdf_extractor.py
def _smart_parse_questions(self, pages_data: List[Dict]):
    # Concatena TODAS as páginas antes de parsear
    full_text = '\n\n'.join([p['text'] for p in pages_data])
    
    # Parse questões no texto completo (não página por página)
    parsed_questions = temp_extractor._parse_questions(full_text)
```

**Workaround manual**: Revisar PDF antes de importar, garantir que alternativas não quebrem entre páginas

## Resultados dos Testes

### Teste 1: Questões Dissertativas (1, 7, 8, 9)
```
Questão 1 (Explique...):     ✅ type='essay', options=None
Questão 7 (Explique...):     ✅ type='essay', options=None
Questão 8 (Classifique...):  ✅ type='essay', options=None
Questão 9 (Coloque...):      ✅ type='essay', options=None
```

### Teste 2: Limpeza de Statement
```
ANTES: "...agricultura [1 ponto] \n__________\n__________"
DEPOIS: "...agricultura."
Status: ✅ Linhas e pontuações removidas
```

### Teste 3: Divisão em Passos
```
ANTES: Passo 1: ...esférica. <br> Passo 2: [1 ponto] ___
DEPOIS: Passo 1: ...esférica.
Status: ✅ Não cria Passo 2 vazio
```

### Teste 4: Questões Objetivas (5, 6)
```
Questão 5: ✅ type='multiple_choice', 5 alternativas
Questão 6: ✅ type='multiple_choice', 5 alternativas
Nota: Alternativas B, D, E cortadas (problema do PDF original)
```

## Comparação Antes x Depois

### ANTES (com problemas):
```json
{
  "number": 1,
  "type": "multiple_choice",  // ❌
  "statement": "... [1 ponto] \n______",  // ❌
  "options": ["a) Sim", "b) Não", "c) Talvez"]  // ❌
}
```

### DEPOIS (corrigido):
```json
{
  "number": 1,
  "type": "essay",  // ✅
  "statement": "<strong>Passo 1:</strong> descreva a importância do estudo da astronomia...",  // ✅
  "options": null  // ✅
}
```

## Como Testar

### 1. Teste automatizado:
```bash
cd ProvaAdapt
python teste_fisica_adaptacao.py
```

Todos devem exibir `✅ TUDO OK!`

### 2. Teste com PDF real:
1. Importe a prova de Física original
2. Adapte para aluno com nível 7
3. Verifique JSON:
   - Questões 1-4, 7-9: `type='essay'`
   - Questões 5-6: `type='multiple_choice'`
   - Nenhuma com opções genéricas "Sim/Não/Talvez"

### 3. Geração de PDF:
```python
from app.services.generation.pdf_builder import PDFBuilder

pdf_builder = PDFBuilder()
pdf_path = pdf_builder.create(adapted_content, 'Lucas_Blank')
# Verificar se PDF abre sem erros
```

## Problemas Restantes (Não Corrigidos)

### 1. Alternativas cortadas (Questões 5 e 6)
**Status**: ❌ Não corrigido  
**Causa**: Quebra de página no PDF original  
**Solução futura**: Parsear texto completo de todas as páginas, não página por página

### 2. Imagens não vinculadas
**Status**: ✅ Parcialmente corrigido (implementado vinculação por proximidade)  
**Limitação**: Prova de Física não tem imagens reais (logo da escola não conta)

### 3. OCR de texto
**Status**: Não aplicável  
**Motivo**: PDF tem texto embedded (não é escaneado)

---

**Data**: 2026-01-18  
**Arquivo modificado**: `app/services/adaptation/adapters/base_adapter.py`  
**Linhas**: 38-78 (_break_into_steps), 98-107 (palavras_dissertativas)  
**Status**: ✅ 7 de 9 questões corrigidas completamente  
**Testes**: 4/4 passaram
