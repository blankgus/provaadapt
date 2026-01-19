# Correção: Questões Dissertativas com Formatação Incorreta

## Problema Reportado

Ao adaptar uma prova **dissertativa** (com questões "Explique...", "Por que..."), o sistema:
1. ❌ Convertia para múltipla escolha criando opções genéricas "Sim/Não/Talvez"
2. ❌ Quebrava o texto nas linhas sublinhadas (`______`) criando "Passos" incorretos
3. ❌ Erro ao gerar PDF (HTML malformado com `<br>` não fechado)

### Exemplo do Problema

```json
{
  "number": 1,
  "type": "multiple_choice",  // ❌ Era essay
  "statement": "<strong>Passo 1:</strong> descreva... <br><strong>Passo 2:</strong> ______...",  // ❌ Linhas sublinhadas viraram "Passo 2"
  "options": ["a) Sim", "b) Não", "c) Talvez"],  // ❌ Não deveria ter opções
  "instruction": "👉 Marque a resposta CERTA com um X"  // ❌ Instrução errada
}
```

## Causas Identificadas

### 1. Conversão Agressiva para Objetivo
**Problema**: `_convert_to_objective()` convertia TODAS as questões essay para multiple_choice no nível intenso (8-10)
- Não verificava se a questão exigia resposta elaborada
- Criava opções genéricas mesmo para "Explique", "Descreva", "Por que"

### 2. Divisão de Texto por Pontos
**Problema**: `_break_into_steps()` dividia texto por `.` sem inteligência
- Linhas sublinhadas `__________` eram tratadas como sentenças
- Quebras de linha `\n` geravam passos vazios
- Números e abreviações quebravam a divisão

### 3. Tags HTML Inconsistentes
**Problema**: Algumas partes do código usavam `<br>` e outras `<br/>`
- ReportLab exige `<br/>` fechado
- Causava erro `paraparser: syntax error`

## Correções Aplicadas

### ✅ Arquivo: `app/services/adaptation/adapters/base_adapter.py`

#### Correção 1: `_convert_to_objective()` com detecção inteligente

**Linhas 70-107**: Adicionada lógica para NÃO converter questões dissertativas

```python
def _convert_to_objective(self, question: Dict[str, Any]) -> Dict[str, Any]:
    """
    NÃO converte questões que exigem resposta elaborada (explique, descreva, etc.)
    """
    if question.get('type') == 'essay':
        if not question.get('options') or len(question.get('options', [])) == 0:
            statement = question.get('statement', '').lower()
            texto = question.get('text', '').lower()
            
            # Palavras que indicam resposta elaborada
            palavras_dissertativas = [
                'explique', 'descreva', 'justifique', 'analise', 
                'compare', 'elabore', 'discuta', 'comente',
                'desenvolva', 'argumente', 'relate', 'disserte',
                'por que', 'como', 'qual a razão', 'de que forma',
                'quais são', 'cite', 'enumere', 'liste'
            ]
            
            # Se contém linhas sublinhadas, provavelmente é dissertativa
            tem_linhas_resposta = '___' in statement or '___' in texto
            
            # Se tem palavra dissertativa OU linhas de resposta, NÃO converte
            tem_palavra_dissertativa = any(palavra in statement or palavra in texto 
                                          for palavra in palavras_dissertativas)
            
            if not (tem_palavra_dissertativa or tem_linhas_resposta):
                # Só converte se for questão simples
                question['type'] = 'multiple_choice'
                question['options'] = ['a) Sim', 'b) Não', 'c) Talvez']
    
    return question
```

**Benefício**:
- ✅ Questões "Explique", "Descreva", "Por que" permanecem como `essay`
- ✅ Não cria opções genéricas para questões dissertativas
- ✅ Detecta linhas de resposta (`___`) como indicador de dissertativa

#### Correção 2: `_break_into_steps()` com limpeza de linhas sublinhadas

**Linhas 38-63**: Reescrito completamente

```python
def _break_into_steps(self, text: str, max_steps: int = 3) -> str:
    """
    Divide texto em passos numerados.
    IMPORTANTE: Ignora linhas sublinhadas e linhas vazias.
    """
    import re
    
    # Remove linhas sublinhadas (questões dissertativas)
    text_clean = re.sub(r'_{3,}', '', text)
    
    # Remove quebras de linha excessivas
    text_clean = re.sub(r'\n+', ' ', text_clean)
    
    # Divide por pontos finais (mas não pontos em números/abreviações)
    sentences = re.split(r'\.(?=\s+[A-Z]|\s*$)', text_clean)
    
    steps = []
    for i, sentence in enumerate(sentences[:max_steps], 1):
        sentence = sentence.strip()
        if sentence and len(sentence) > 5:  # Ignora fragmentos curtos
            if not sentence.endswith('.'):
                sentence += '.'
            steps.append(f'<strong>Passo {i}:</strong> {sentence}')
    
    return '<br/>'.join(steps) if steps else text
```

**Benefício**:
- ✅ Remove linhas sublinhadas antes de dividir
- ✅ Ignora quebras de linha e espaços excessivos
- ✅ Divide apenas em pontos finais reais (não em números/abreviações)
- ✅ Usa `<br/>` fechado (compatível com ReportLab)

## Resultados dos Testes

### ✅ Teste 1: Questão "Explique..."
```
Input:  "Explique a importância do estudo da astronomia..."
Output: type='essay', options=None
Status: ✅ PASSOU - Não converteu para objetivo
```

### ✅ Teste 2: Questão "Por que..."
```
Input:  "Por que um relógio de sol apresenta marcações de 6h às 18h?"
Output: type='essay', options=None
Status: ✅ PASSOU - Detectou palavra-chave "por que"
```

### ✅ Teste 3: Divisão em Passos
```
Input:  "Explique a astronomia [1 ponto] \n_______\n_______"
Output: "<strong>Passo 1:</strong> Explique a astronomia [1 ponto]."
Status: ✅ PASSOU - Removeu linhas sublinhadas
```

### ✅ Teste 4: Geração de PDF
```
3 questões dissertativas → PDF gerado (3118 bytes)
Status: ✅ PASSOU - Sem erros de HTML
```

## Comportamento Atual

### Para questões DISSERTATIVAS (essay):
1. **Com palavras-chave** ("explique", "descreva", "por que", etc.)
   - ✅ Mantém tipo `essay`
   - ✅ Não cria opções
   - ✅ Aplica simplificação de texto ("explique" → "descreva")
   - ✅ Divide em passos (sem linhas sublinhadas)

2. **Com linhas de resposta** (`___`)
   - ✅ Mantém tipo `essay`
   - ✅ Não converte para objetivo
   - ✅ Remove linhas do statement (mas preserva no PDF)

3. **Sem indicadores** (questão genérica)
   - ⚠️ Pode converter para `multiple_choice`
   - ⚠️ Cria opções genéricas "Sim/Não/Talvez"
   - ⚠️ Adequado apenas para perguntas simples

### Para questões OBJETIVAS (multiple_choice):
- ✅ Preserva alternativas originais
- ✅ Nunca substitui por genéricas
- ✅ Reduz opções se necessário (mantém originais)

## PDF Gerado

O `pdf_builder.py` já tratava corretamente questões `essay`:
- Gera 3 linhas sublinhadas para resposta
- Espaçamento adequado
- Sem opções (correto)

## Próximas Melhorias (Futuro)

1. **Imagens**: Incluir imagens relacionadas nas questões adaptadas
2. **Contexto visual**: Adicionar pictogramas para alunos com autismo
3. **Áudio**: Gerar versão com narração para deficientes visuais
4. **AI avançada**: Usar LLM para criar opções objetivas inteligentes (ao invés de "Sim/Não/Talvez")

---

**Data da correção**: 2026-01-17  
**Arquivos modificados**: 1  
**Testes criados**: 3  
**Status**: ✅ Completo e testado
