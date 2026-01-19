"""
Teste com a prova de Física real (questões 1-9)
"""
from app.services.adaptation.adapters.cognitive import CognitiveAdapter

# Questões reais da prova de Física
questoes_fisica = [
    {
        'number': 1,
        'type': 'essay',
        'statement': 'Explique a importância do estudo da astronomia e como ela se relaciona com a agricultura [1 ponto]',
        'text': 'Explique a importância do estudo da astronomia e como ela se relaciona com a \nagricultura [1 ponto] \n__________________________________________________________________'
    },
    {
        'number': 7,
        'type': 'essay',
        'statement': 'Explique, com suas palavras, como se deu a origem do universo de acordo com a teoria mais aceita pela comunidade científica. [1 ponto]',
        'text': 'Explique, com suas palavras, como se deu a origem do universo... [1 ponto] \n__________________________________________________________________'
    },
    {
        'number': 8,
        'type': 'essay',
        'statement': 'Classifique as afirmativas abaixo como verdadeiro (V) ou falso (F): [1 ponto] ( ) A Terra é o único planeta...',
        'text': 'Classifique as afirmativas abaixo como verdadeiro (V) ou falso (F): [1 ponto] \n( ) A Terra é o único planeta conhecido que possui água em estado líquido'
    },
    {
        'number': 9,
        'type': 'essay',
        'statement': 'Coloque, na ordem correta de distância em relação ao Sol, o nome dos planetas que formam o Sistema Solar. [2 pontos]',
        'text': 'Coloque, na ordem correta de distância em relação ao Sol... [2 pontos] \n1º \n2º \n3º'
    }
]

print("=" * 80)
print("TESTE: Prova de Física - Correção de Dissertativas")
print("=" * 80)

adapter = CognitiveAdapter(level=7)  # Nível 7 como no exemplo do usuário

for q in questoes_fisica:
    print(f"\n{'='*80}")
    print(f"QUESTÃO {q['number']}")
    print(f"{'='*80}")
    
    print(f"\nORIGINAL:")
    print(f"  Type: {q['type']}")
    print(f"  Statement: {q['statement'][:80]}...")
    
    q_adaptada = adapter._adapt_question(q.copy())
    
    print(f"\nADAPTADA:")
    print(f"  Type: {q_adaptada['type']}")
    print(f"  Statement: {q_adaptada.get('statement', '')[:120]}...")
    print(f"  Options: {q_adaptada.get('options', 'None')}")
    
    # VALIDAÇÃO
    problemas = []
    
    # 1. Deve manter como essay
    if q_adaptada['type'] != 'essay':
        problemas.append(f"❌ Converteu para {q_adaptada['type']} (deveria ser essay)")
    
    # 2. Não deve ter opções genéricas
    if q_adaptada.get('options') == ['a) Sim', 'b) Não', 'c) Talvez']:
        problemas.append("❌ Criou opções genéricas")
    
    # 3. Statement não deve ter linhas sublinhadas
    if '______' in q_adaptada.get('statement', ''):
        problemas.append("❌ Statement contém linhas sublinhadas")
    
    # 4. Statement não deve ter [1 ponto] como Passo separado
    statement = q_adaptada.get('statement', '')
    if '[1 ponto]' in statement or '[2 pontos]' in statement:
        problemas.append("❌ Pontuação ainda presente no statement")
    
    # 5. Não deve ter "Passo 2: [1 ponto]" sozinho
    if 'Passo 2:</strong> [' in statement or 'Passo 2:</strong> 1º' in statement:
        problemas.append("❌ Passo 2 contém apenas pontuação/numeração")
    
    if problemas:
        print("\n  PROBLEMAS:")
        for p in problemas:
            print(f"    {p}")
    else:
        print("\n  ✅ TUDO OK!")

print("\n" + "=" * 80)
print("RESUMO")
print("=" * 80)
print("Verifique se todas as questões estão com ✅ TUDO OK!")
