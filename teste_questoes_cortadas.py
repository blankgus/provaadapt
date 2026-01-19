"""
Teste para verificar se questões estão sendo cortadas durante extração ou adaptação
"""
import sys
sys.path.insert(0, '.')

from app.services.extraction.pdf_extractor import PDFExtractor

# Simula texto real de uma prova (questão 3 que aparece cortada)
texto_pdf_completo = """
1. O tempo verbal presente predomina no texto para se referir a:
a) ( ) fatos que acontecem todo ano.
b) ( ) fatos que fazem parte da atualidade.
c) ( ) fatos que estão acontecendo no momento.

2. Na frase "[…] cantar ou tocar a música Auld Lang Syne […]", os verbos estão:
a) ( ) no infinitivo
b) ( ) no gerúndio
c) ( ) no particípio

3. Na passagem "Só que cada povo com seus costumes", a expressão destacada indica:
a) ( ) uma condição
b) ( ) uma oposição
c) ( ) uma conclusão

4. O texto é classificado como:
a) ( ) informativo
b) ( ) narrativo
c) ( ) instrucional
"""

print("=" * 80)
print("TESTE: Verificação de Questões Cortadas")
print("=" * 80)

extractor = PDFExtractor.__new__(PDFExtractor)
questoes = extractor._parse_questions(texto_pdf_completo)

print(f"\n✓ Total de questões extraídas: {len(questoes)}")

for i, q in enumerate(questoes, 1):
    print("\n" + "-" * 80)
    print(f"QUESTÃO {i} (número: {q.get('number')})")
    print("-" * 80)
    
    question_text = q.get('question', '')
    statement_text = q.get('statement', '')
    
    print(f"Type: {q.get('type')}")
    print(f"\nQuestion field ({len(question_text)} chars):")
    print(f"  {question_text[:100]}{'...' if len(question_text) > 100 else ''}")
    
    print(f"\nStatement field ({len(statement_text)} chars):")
    print(f"  {statement_text[:100]}{'...' if len(statement_text) > 100 else ''}")
    
    print(f"\nOptions: {len(q.get('options', []))}")
    for opt in q.get('options', []):
        print(f"  - {opt}")
    
    # Verifica se questão 3 está completa
    if q.get('number') == 3:
        esperado = "Só que cada povo com seus costumes"
        if esperado.lower() in question_text.lower():
            print("\n✅ Questão 3 COMPLETA - contém texto esperado")
        else:
            print("\n❌ Questão 3 CORTADA - texto esperado não encontrado")
            print(f"   Esperado: '{esperado}'")
            print(f"   Recebido: '{question_text}'")

print("\n" + "=" * 80)
print("ANÁLISE")
print("=" * 80)

if len(questoes) == 4:
    print("✅ Todas as 4 questões foram extraídas")
else:
    print(f"⚠️ Esperado 4 questões, extraídas {len(questoes)}")

# Verifica se há cortes
questoes_cortadas = []
for q in questoes:
    if len(q.get('question', '')) < 20 and len(q.get('options', [])) == 0:
        questoes_cortadas.append(q.get('number'))

if questoes_cortadas:
    print(f"❌ Questões cortadas: {questoes_cortadas}")
else:
    print("✅ Nenhuma questão cortada detectada")
