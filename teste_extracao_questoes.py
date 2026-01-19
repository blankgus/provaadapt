"""
Teste para verificar se a extração de questões do PDF está separando alternativas corretamente
"""
from app.services.extraction.pdf_extractor import PDFExtractor

# Simula o texto extraído de um PDF real (exemplo fornecido pelo usuário)
texto_pdf = """
Assinale a alternativa correta.(1,0) 
O inglês William Shakespeare foi um dos dramaturgos mais reconhecidos de 
todos os tempos. Suas peças traziam: 
a)( ) para a cena os sentimentos humanos como o amor, a comédia e a 
tragédia. 
b)( ) para a cena os sentimentos humanos como o amor, a melancolia, e a 
comédia. 
c)( ) para a cena os sentimentos humanos como o amor, a melancolia e a 
frustração.

2. Qual é a capital do Brasil?
a) São Paulo
b) Rio de Janeiro
c) Brasília
d) Salvador

3) Complete a frase: O Brasil foi descoberto em _____.
a. 1500
b. 1492
c. 1822
d. 1889
"""

print("=" * 80)
print("TESTE: Extração e Parsing de Questões do PDF")
print("=" * 80)

extractor = PDFExtractor.__new__(PDFExtractor)  # Cria sem __init__

# Testa parsing direto
questoes = extractor._parse_questions(texto_pdf)

print(f"\n✓ Total de questões encontradas: {len(questoes)}")

for i, q in enumerate(questoes, 1):
    print("\n" + "=" * 80)
    print(f"QUESTÃO {i}")
    print("=" * 80)
    print(f"Número: {q.get('number')}")
    print(f"Tipo: {q.get('type')}")
    print(f"\nStatement (enunciado):")
    print(f"  {q.get('statement', '')[:100]}...")
    
    print(f"\nAlternativas extraídas: {len(q.get('options', []))}")
    for opt in q.get('options', []):
        print(f"  - {opt}")
    
    # Validação
    if q.get('type') == 'multiple_choice':
        if q.get('options') and len(q.get('options')) >= 2:
            print("\n✅ Alternativas extraídas corretamente")
        else:
            print("\n❌ PROBLEMA: Alternativas não foram extraídas!")
            print(f"   Campo 'question' completo:\n   {q.get('question', '')}")

print("\n" + "=" * 80)
print("ANÁLISE DO PROBLEMA REPORTADO PELO USUÁRIO")
print("=" * 80)

# O usuário relatou que questões tinham este formato problemático:
exemplo_usuario = {
    'question': '''Assinale a alternativa correta.(1,0) 
O inglês William Shakespeare foi um dos dramaturgos mais reconhecidos de 
todos os tempos. Suas peças traziam: 
a)( ) para a cena os sentimentos humanos como o amor, a comédia e a 
tragédia. 
b)( ) para a cena os sentimentos humanos como o amor, a melancolia, e a 
comédia. 
c)( ) para a cena os sentimentos humanos como o amor, a melancolia e a 
frustração.''',
    'options': ['a) Sim', 'b) Não', 'c) Talvez']  # PROBLEMA: opções genéricas
}

print("\nFormato ERRADO reportado pelo usuário:")
print(f"  - Campo 'question' continha alternativas: {len(exemplo_usuario['question'].split('a)')) > 1}")
print(f"  - Campo 'options' tinha genéricas: {exemplo_usuario['options']}")

print("\n\nDepois da correção:")
if questoes and questoes[0].get('options'):
    opcoes_extraidas = questoes[0].get('options', [])
    tem_genericas = opcoes_extraidas == ['a) Sim', 'b) Não', 'c) Talvez']
    
    if not tem_genericas and len(opcoes_extraidas) >= 3:
        print(f"  ✅ Alternativas extraídas do texto original:")
        for opt in opcoes_extraidas:
            print(f"     - {opt[:60]}...")
    else:
        print(f"  ❌ Ainda tem problema! Opções: {opcoes_extraidas}")
