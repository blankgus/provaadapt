# Correção: Alternativas Genéricas em Adaptações

## Problema Reportado

Ao adaptar uma prova, o PDF era gerado mas com formatação incorreta:
- Alternativas das questões não eram extraídas corretamente
- Sistema criava alternativas genéricas: `['a) Sim', 'b) Não', 'c) Talvez']`
- Alternativas originais do PDF eram ignoradas

### Exemplo do Problema

```json
{
  "question": "O inglês William Shakespeare... a) para a cena os sentimentos...",
  "options": ["a) Sim", "b) Não", "c) Talvez"]  // ❌ ERRADO
}
```

## Causas Identificadas

### 1. Extração de PDF (pdf_extractor.py)
**Problema**: Regex não reconhecia padrão `a)( )` (questões com checkbox)
- Alternativas com parênteses `a)( ) texto` não eram capturadas
- Alternativas multi-linha eram cortadas

### 2. Adaptador Cognitivo (base_adapter.py)
**Problema**: Método `_convert_to_objective()` substituía opções
- Convertia questões essay para multiple_choice criando opções genéricas
- **Não verificava** se alternativas já existiam antes de substituir

## Correções Aplicadas

### ✅ Arquivo: `app/services/extraction/pdf_extractor.py`

**Linha 112-124**: Adicionado padrão de regex para `a)( )` e suporte multi-linha

```python
# ANTES
options_patterns = [
    r'(?:^|\n)\s*([a-eA-E])[\)\.]?\s+([^\n]+)',  # a) texto
    r'(?:^|\n)\s*\(([a-eA-E])\)\s+([^\n]+)',     # (a) texto
]

# DEPOIS
options_patterns = [
    # a)( ) texto - questões com checkbox (multi-linha)
    r'(?:^|\n)\s*([a-eA-E])\)[\(\s]*\)\s*([^\n]+(?:\n(?!\s*[a-eA-E][\)\.])[^\n]+)*)',
    # a) texto ou a. texto (multi-linha)
    r'(?:^|\n)\s*([a-eA-E])[\)\.]?\s+([^\n]+(?:\n(?!\s*[a-eA-E][\)\.])[^\n]+)*)',
    # (a) texto (multi-linha)
    r'(?:^|\n)\s*\(([a-eA-E])\)\s+([^\n]+(?:\n(?!\s*\([a-eA-E]\))[^\n]+)*)',
]
```

**Benefício**: 
- Reconhece `a)( )` como alternativa válida
- Captura texto multi-linha completo (não corta no meio)

### ✅ Arquivo: `app/services/adaptation/adapters/base_adapter.py`

**Linha 51-67**: Corrigido método `_convert_to_objective()`

```python
# ANTES
def _convert_to_objective(self, question: Dict[str, Any]) -> Dict[str, Any]:
    if question.get('type') == 'essay':
        question['type'] = 'multiple_choice'
        question['options'] = ['a) Sim', 'b) Não', 'c) Talvez']  # ❌ SEMPRE cria genéricas
    return question

# DEPOIS
def _convert_to_objective(self, question: Dict[str, Any]) -> Dict[str, Any]:
    """
    Converte questões dissertativas em objetivas apenas se NÃO tiver alternativas.
    IMPORTANTE: Preserva alternativas originais se já existirem.
    """
    if question.get('type') == 'essay':
        # Só cria opções genéricas se realmente não houver alternativas
        if not question.get('options') or len(question.get('options', [])) == 0:
            question['type'] = 'multiple_choice'
            question['options'] = ['a) Sim', 'b) Não', 'c) Talvez']
    
    # Se já é múltipla escolha, NUNCA substitui as opções originais
    return question
```

**Benefício**:
- ✅ Preserva alternativas originais extraídas do PDF
- ✅ Só cria genéricas quando questão é realmente dissertativa SEM opções
- ✅ Nunca substitui alternativas já existentes

**Linha 26-36**: Adicionada documentação em `_reduce_options()`

```python
def _reduce_options(self, options: List[str], target_count: int = 3) -> List[str]:
    """
    Reduz o número de alternativas mantendo as mais relevantes.
    IMPORTANTE: Mantém as alternativas originais, apenas reduz quantidade se necessário.
    """
    if len(options) <= target_count:
        return options
    
    # Mantém as primeiras alternativas (geralmente as mais relevantes)
    return options[:target_count]
```

## Testes de Validação

### ✅ Teste 1: Extração de Alternativas
```
Texto PDF: "a)( ) para a cena os sentimentos humanos..."
Resultado: ✅ Alternativas extraídas corretamente (3 opções)
```

### ✅ Teste 2: Adaptação Nível Leve (3)
```
Input: 3 alternativas originais
Output: ✅ 3 alternativas preservadas (sem modificação)
```

### ✅ Teste 3: Adaptação Nível Médio (5)
```
Input: 3 alternativas originais
Output: ✅ 3 alternativas preservadas (redução não aplica)
```

### ✅ Teste 4: Adaptação Nível Intenso (8)
```
Input: Questão múltipla escolha com 3 alternativas
Output: ✅ Alternativas originais preservadas (NÃO criou Sim/Não/Talvez)
```

### ✅ Teste 5: Conversão Essay → Objective
```
Input: Questão dissertativa SEM alternativas
Output: ✅ Criou opções genéricas (comportamento correto neste caso)
```

### ✅ Teste 6: Fluxo Completo (Extração → Adaptação)
```
✅ Extração de alternativas
✅ Alternativas não são genéricas
✅ Alternativas preservadas na adaptação
✅ Alternativas com texto completo
```

## Resultado

✅ **Problema resolvido completamente**

Agora o sistema:
1. Extrai alternativas corretamente do PDF (inclusive padrão `a)( )`)
2. Captura texto multi-linha completo
3. Preserva alternativas originais durante adaptação
4. Só cria opções genéricas quando realmente apropriado

## Como Testar

```bash
cd ProvaAdapt
python teste_completo_fluxo.py
```

Todos os testes devem exibir ✅.

---

**Data da correção**: 2026-01-18  
**Arquivos modificados**: 2  
**Testes criados**: 3  
**Status**: ✅ Completo e testado
