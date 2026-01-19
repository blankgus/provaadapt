"""
Teste COMPLETO: Gera PDF com questões dissertativas adaptadas
"""
from app.services.adaptation.adapters.cognitive import CognitiveAdapter
from app.services.generation.pdf_builder import PDFBuilder
import os

# Questões dissertativas reais (exemplo do usuário - prova de Física)
questoes_prova_fisica = [
    {
        'number': 1,
        'type': 'essay',
        'statement': 'Explique a importância do estudo da astronomia e como ela se relaciona com a agricultura [1 ponto]',
        'text': 'Explique a importância do estudo da astronomia e como ela se relaciona com a agricultura [1 ponto]'
    },
    {
        'number': 2,
        'type': 'essay',
        'statement': 'Por que um relógio de sol apresenta preferencialmente marcações para as horas de 6h às 18h? [1 ponto]',
        'text': 'Por que um relógio de sol apresenta preferencialmente marcações para as horas de 6h às 18h? [1 ponto]'
    },
    {
        'number': 3,
        'type': 'essay',
        'statement': 'Explique como o fenômeno do eclipse lunar ajudou Aristóteles a concluir que a Terra possui forma esférica. [1 ponto]',
        'text': 'Explique como o fenômeno do eclipse lunar ajudou Aristóteles a concluir que a Terra possui forma esférica. [1 ponto]'
    }
]

print("=" * 80)
print("TESTE: Geração de PDF com Questões Dissertativas Adaptadas")
print("=" * 80)

# ETAPA 1: Adaptação
print("\n🔧 ETAPA 1: ADAPTAÇÃO COGNITIVA (Nível 8)")
print("-" * 80)
adapter = CognitiveAdapter(level=8)
content = {'questions': questoes_prova_fisica}
content_adaptado = adapter.adapt(content)

print(f"Questões adaptadas: {len(content_adaptado['questions'])}")

for q in content_adaptado['questions']:
    print(f"\nQuestão {q['number']}:")
    print(f"  Tipo: {q['type']}")
    print(f"  Statement: {q['statement'][:80]}...")
    print(f"  Tem opções? {q.get('options', 'Não')}")

# ETAPA 2: Geração de PDF
print("\n\n📄 ETAPA 2: GERAÇÃO DE PDF")
print("-" * 80)

content_adaptado['adaptation_metadata'] = {
    'student_name': 'João da Silva',
    'adaptation_level': 8,
    'adapters_used': ['CognitiveAdapter']
}

try:
    pdf_builder = PDFBuilder(output_folder='ProvaAdapt/uploads')
    pdf_path = pdf_builder.create(content_adaptado, 'Teste_Dissertativa')
    
    print(f"✅ PDF gerado com sucesso!")
    print(f"   Caminho: {pdf_path}")
    print(f"   Tamanho: {os.path.getsize(pdf_path)} bytes")
    
    # Verifica se o arquivo existe e pode ser aberto
    if os.path.exists(pdf_path):
        print(f"✅ Arquivo existe e está acessível")
    else:
        print(f"❌ Arquivo não foi criado")
        
except Exception as e:
    print(f"❌ ERRO ao gerar PDF:")
    print(f"   {type(e).__name__}: {str(e)}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 80)
print("CONCLUSÃO")
print("=" * 80)
print("Verifique se o PDF foi gerado em ProvaAdapt/uploads/")
print("Abra o arquivo para conferir a formatação das questões dissertativas.")
