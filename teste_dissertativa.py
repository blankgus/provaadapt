"""
Teste para questões DISSERTATIVAS com adaptação cognitiva intensa
"""
from app.services.adaptation.adapters.cognitive import CognitiveAdapter

# Questão dissertativa real (exemplo do usuário)
questao_dissertativa = {
    'number': 1,
    'type': 'essay',
    'statement': 'Explique a importância do estudo da astronomia e como ela se relaciona com a agricultura [1 ponto]',
    'question': 'Explique a importância do estudo da astronomia e como ela se relaciona com a \nagricultura [1 ponto] \n__________________________________________________________________\n__________________________________________________________________\n__________________________________________________________________',
    'text': 'Explique a importância do estudo da astronomia e como ela se relaciona com a agricultura [1 ponto]'
}

print("=" * 80)
print("TESTE: Questão Dissertativa com Adaptação Intensa")
print("=" * 80)

print("\n📋 QUESTÃO ORIGINAL:")
print(f"Tipo: {questao_dissertativa['type']}")
print(f"Statement: {questao_dissertativa['statement'][:80]}...")
print(f"Tem alternativas? {questao_dissertativa.get('options', 'Nenhuma')}")

# Testa adaptação INTENSA (nível 8)
print("\n" + "=" * 80)
print("Adaptação INTENSA (nível 8)")
print("=" * 80)
adapter_intenso = CognitiveAdapter(level=8)
questao_adaptada = adapter_intenso._adapt_question(questao_dissertativa.copy())

print(f"\nTipo após adaptação: {questao_adaptada['type']}")
print(f"Statement adaptado:")
print(questao_adaptada.get('statement', '')[:200])
print(f"\nAlternativas criadas: {questao_adaptada.get('options', 'Nenhuma')}")

# VALIDAÇÃO
print("\n" + "=" * 80)
print("VALIDAÇÃO")
print("=" * 80)

problemas = []

# 1. Não deve converter para objetivo
if questao_adaptada['type'] == 'multiple_choice':
    problemas.append("❌ Converteu dissertativa para múltipla escolha (ERRADO para questões 'Explique')")
else:
    print("✅ Manteve como dissertativa (correto para questões 'Explique')")

# 2. Não deve ter opções genéricas
if questao_adaptada.get('options') == ['a) Sim', 'b) Não', 'c) Talvez']:
    problemas.append("❌ Criou opções genéricas para questão dissertativa")
else:
    print("✅ Não criou opções genéricas")

# 3. Statement não deve ter linhas sublinhadas no meio dos passos
statement = questao_adaptada.get('statement', '')
if '________' in statement:
    problemas.append("⚠️ Statement ainda contém linhas sublinhadas (pode atrapalhar formatação)")
else:
    print("✅ Statement sem linhas sublinhadas (limpeza ok)")

# 4. Statement não deve ter <br> sem fechar
if '<br>' in statement and '<br/>' not in statement:
    problemas.append("❌ HTML com <br> não fechado (ReportLab vai falhar)")
else:
    print("✅ Tags HTML corretas")

# 5. Deve ter simplificação de verbos
if 'descreva' in statement.lower():
    print("✅ Aplicou simplificação ('explique' → 'descreva')")
elif 'explique' in statement.lower():
    problemas.append("⚠️ Não aplicou simplificação de 'explique'")

if problemas:
    print("\n" + "=" * 80)
    print("PROBLEMAS ENCONTRADOS:")
    for p in problemas:
        print(p)
else:
    print("\n" + "=" * 80)
    print("🎉 TUDO OK! Questão dissertativa adaptada corretamente.")
