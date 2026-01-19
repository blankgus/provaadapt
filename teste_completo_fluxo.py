"""
Teste COMPLETO: Extração + Adaptação de questões
Simula o fluxo completo do sistema
"""
from app.services.extraction.pdf_extractor import PDFExtractor
from app.services.adaptation.adapters.cognitive import CognitiveAdapter

# Texto real extraído de PDF (exemplo do usuário)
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
"""

print("=" * 80)
print("TESTE COMPLETO: EXTRAÇÃO → ADAPTAÇÃO → PDF")
print("=" * 80)

# ETAPA 1: Extração
print("\n🔍 ETAPA 1: EXTRAÇÃO DO PDF")
print("-" * 80)
extractor = PDFExtractor.__new__(PDFExtractor)
questoes_extraidas = extractor._parse_questions(texto_pdf)

print(f"Questões extraídas: {len(questoes_extraidas)}")
q1 = questoes_extraidas[0]

print(f"\n📄 Questão 1 extraída:")
print(f"  Tipo: {q1['type']}")
print(f"  Statement: {q1['statement'][:80]}...")
print(f"  Alternativas: {len(q1.get('options', []))}")
for opt in q1.get('options', []):
    print(f"    - {opt[:70]}...")

# ETAPA 2: Adaptação Cognitiva (nível 8 - intenso)
print("\n\n🔧 ETAPA 2: ADAPTAÇÃO COGNITIVA (Nível 8)")
print("-" * 80)
adapter = CognitiveAdapter(level=8)

# Simula o conteúdo que vem do banco
content = {'questions': questoes_extraidas}
content_adaptado = adapter.adapt(content)

q1_adaptada = content_adaptado['questions'][0]

print(f"\n📝 Questão 1 adaptada:")
print(f"  Tipo: {q1_adaptada['type']}")
print(f"  Statement: {q1_adaptada['statement'][:120]}...")
print(f"  Alternativas: {len(q1_adaptada.get('options', []))}")
for opt in q1_adaptada.get('options', []):
    print(f"    - {opt[:70]}...")

# VALIDAÇÃO FINAL
print("\n\n✅ VALIDAÇÃO FINAL")
print("=" * 80)

validacoes = []

# 1. Alternativas foram extraídas?
if q1.get('options') and len(q1['options']) >= 3:
    validacoes.append(("Extração de alternativas", True))
else:
    validacoes.append(("Extração de alternativas", False))

# 2. Alternativas não são genéricas?
generico = ['a) Sim', 'b) Não', 'c) Talvez']
if q1_adaptada.get('options') != generico:
    validacoes.append(("Alternativas não são genéricas", True))
else:
    validacoes.append(("Alternativas não são genéricas", False))

# 3. Alternativas foram preservadas na adaptação?
if q1.get('options') == q1_adaptada.get('options'):
    validacoes.append(("Alternativas preservadas na adaptação", True))
else:
    validacoes.append(("Alternativas preservadas na adaptação", False))

# 4. Alternativas têm texto completo?
primeira_alternativa = q1_adaptada['options'][0] if q1_adaptada.get('options') else ""
if len(primeira_alternativa) > 30:  # Texto substancial
    validacoes.append(("Alternativas com texto completo", True))
else:
    validacoes.append(("Alternativas com texto completo", False))

# Imprime resultados
for teste, passou in validacoes:
    status = "✅" if passou else "❌"
    print(f"{status} {teste}")

# Verifica se tudo passou
tudo_passou = all(v[1] for v in validacoes)

print("\n" + "=" * 80)
if tudo_passou:
    print("🎉 SUCESSO! Todos os testes passaram.")
    print("O problema de alternativas genéricas foi corrigido.")
else:
    print("⚠️ ATENÇÃO! Alguns testes falharam.")
    print("Verifique os itens marcados com ❌ acima.")
print("=" * 80)
