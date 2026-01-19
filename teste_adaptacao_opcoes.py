"""
Teste para verificar se as alternativas originais são preservadas após adaptação
"""
import sys
sys.path.insert(0, '.')

from app.services.adaptation.adapters.cognitive import CognitiveAdapter
from app.services.adaptation.adapters.base_adapter import BaseAdapter

# Questão extraída do PDF (exemplo do usuário)
questao_original = {
    'number': 1,
    'type': 'multiple_choice',
    'question': 'O inglês William Shakespeare foi um dos dramaturgos mais reconhecidos...',
    'statement': 'O inglês William Shakespeare foi um dos dramaturgos mais reconhecidos de todos os tempos. Suas peças traziam:',
    'options': [
        'A) para a cena os sentimentos humanos como o amor, a comédia e a tragédia.',
        'B) para a cena os sentimentos humanos como o amor, a melancolia, e a comédia.',
        'C) para a cena os sentimentos humanos como o amor, a melancolia e a frustração.'
    ],
    'text': 'Texto completo...'
}

print("=" * 80)
print("TESTE: Preservação de Alternativas Originais")
print("=" * 80)

print("\n📋 QUESTÃO ORIGINAL:")
print(f"Tipo: {questao_original['type']}")
print(f"Alternativas originais: {len(questao_original['options'])}")
for opt in questao_original['options']:
    print(f"  - {opt}")

# Testa adaptação LEVE (nível 3)
print("\n" + "=" * 80)
print("TESTE 1: Adaptação LEVE (nível 3) - Não deve mexer nas opções")
print("=" * 80)
adapter_leve = CognitiveAdapter(level=3)
questao_adaptada_leve = adapter_leve._adapt_question(questao_original.copy())

print(f"\nTipo após adaptação: {questao_adaptada_leve['type']}")
print(f"Alternativas após adaptação: {len(questao_adaptada_leve['options'])}")
for opt in questao_adaptada_leve['options']:
    print(f"  - {opt}")

if questao_adaptada_leve['options'] == questao_original['options']:
    print("✅ PASSOU: Alternativas preservadas no nível LEVE")
else:
    print("❌ FALHOU: Alternativas foram modificadas no nível LEVE")

# Testa adaptação MÉDIA (nível 5)
print("\n" + "=" * 80)
print("TESTE 2: Adaptação MÉDIA (nível 5) - Reduz opções mas mantém originais")
print("=" * 80)
adapter_medio = CognitiveAdapter(level=5)
questao_adaptada_medio = adapter_medio._adapt_question(questao_original.copy())

print(f"\nTipo após adaptação: {questao_adaptada_medio['type']}")
print(f"Alternativas após adaptação: {len(questao_adaptada_medio['options'])}")
for opt in questao_adaptada_medio['options']:
    print(f"  - {opt}")

# Verifica se as 3 opções mantidas são as originais
opcoes_originais_cortadas = questao_original['options'][:3]
if questao_adaptada_medio['options'] == opcoes_originais_cortadas:
    print("✅ PASSOU: Alternativas reduzidas mas mantêm texto original")
else:
    print("❌ FALHOU: Alternativas foram substituídas por genéricas")
    print(f"  Esperado: {opcoes_originais_cortadas}")
    print(f"  Recebido: {questao_adaptada_medio['options']}")

# Testa adaptação INTENSA (nível 8)
print("\n" + "=" * 80)
print("TESTE 3: Adaptação INTENSA (nível 8) - Não deve substituir opções já existentes")
print("=" * 80)
adapter_intenso = CognitiveAdapter(level=8)
questao_adaptada_intenso = adapter_intenso._adapt_question(questao_original.copy())

print(f"\nTipo após adaptação: {questao_adaptada_intenso['type']}")
print(f"Alternativas após adaptação: {len(questao_adaptada_intenso['options'])}")
for opt in questao_adaptada_intenso['options']:
    print(f"  - {opt}")

# Nível intenso ainda deve manter opções originais (não deve criar "Sim/Não/Talvez")
generico = ['a) Sim', 'b) Não', 'c) Talvez']
if questao_adaptada_intenso['options'] != generico:
    print("✅ PASSOU: Não criou opções genéricas para questão já objetiva")
else:
    print("❌ FALHOU: Substituiu alternativas reais por genéricas 'Sim/Não/Talvez'")

# Testa conversão essay -> objective (deve criar opções genéricas APENAS neste caso)
print("\n" + "=" * 80)
print("TESTE 4: Questão DISSERTATIVA sem opções - Deve criar genéricas")
print("=" * 80)
questao_dissertativa = {
    'number': 2,
    'type': 'essay',
    'statement': 'Explique o que é fotossíntese.',
    'text': 'Explique o que é fotossíntese.'
}

print("\n📋 QUESTÃO DISSERTATIVA:")
print(f"Tipo: {questao_dissertativa['type']}")
print(f"Tem opções? {questao_dissertativa.get('options', 'Nenhuma')}")

questao_convertida = adapter_intenso._adapt_question(questao_dissertativa.copy())

print(f"\nTipo após adaptação: {questao_convertida['type']}")
print(f"Alternativas após adaptação:")
for opt in questao_convertida.get('options', []):
    print(f"  - {opt}")

if questao_convertida['type'] == 'multiple_choice' and questao_convertida.get('options') == generico:
    print("✅ PASSOU: Criou opções genéricas apenas para questão dissertativa sem alternativas")
else:
    print("❌ FALHOU: Não converteu dissertativa corretamente")

print("\n" + "=" * 80)
print("RESUMO DOS TESTES")
print("=" * 80)
print("Verifique os resultados acima. Todos devem estar com ✅")
