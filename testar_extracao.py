import sys
sys.path.insert(0, r'C:\Users\Gus Admin\Downloads\Adaptada\ProvaAdapt')

from app.services.extraction.pdf_extractor import PDFExtractor
import json

# Teste com a prova CORRETA
pdf_path = r'C:\Users\Gus Admin\Downloads\Adaptada\8ºB prova 4º per. 2025 CORRETA.pdf'

print("="*80)
print("TESTANDO EXTRAÇÃO DE PDF")
print("="*80)
print(f"\nArquivo: {pdf_path}")
print()

try:
    extractor = PDFExtractor(pdf_path)
    result = extractor.extract()
    
    print(f"✅ Extração concluída!")
    print(f"\n📊 RESULTADO:")
    print(f"   - Total de questões extraídas: {len(result['questions'])}")
    print(f"   - Páginas do PDF: {result['metadata']['pages']}")
    print(f"   - Tamanho do arquivo: {result['metadata']['file_size']:,} bytes")
    
    print(f"\n📝 QUESTÕES ENCONTRADAS:\n")
    
    for i, question in enumerate(result['questions'], 1):
        print(f"{'='*60}")
        print(f"QUESTÃO {question.get('number', i)}")
        print(f"Tipo: {question.get('type', 'unknown')}")
        print(f"{'='*60}")
        
        # Mostra o enunciado
        statement = question.get('statement') or question.get('question', '')
        if len(statement) > 200:
            print(f"Enunciado: {statement[:200]}...")
        else:
            print(f"Enunciado: {statement}")
        
        # Mostra alternativas se houver
        if question.get('options'):
            print(f"\nAlternativas ({len(question['options'])}):")
            for opt in question['options']:
                if len(opt) > 80:
                    print(f"  - {opt[:80]}...")
                else:
                    print(f"  - {opt}")
        
        print()
    
    # Mostra amostra do texto bruto
    print(f"\n{'='*80}")
    print("AMOSTRA DO TEXTO BRUTO (primeiros 500 caracteres):")
    print(f"{'='*80}")
    print(result['raw_text'][:500])
    print("...")
    
    # Salva resultado completo em JSON para análise
    output_file = r'C:\Users\Gus Admin\Downloads\Adaptada\teste_extracao.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    
    print(f"\n✅ Resultado completo salvo em: {output_file}")
    
except Exception as e:
    print(f"\n❌ ERRO: {type(e).__name__}")
    print(f"   Mensagem: {str(e)}")
    import traceback
    traceback.print_exc()
