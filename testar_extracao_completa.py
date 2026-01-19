"""
Testa o CompletePDFExtractor com a prova corrigida
"""
import sys
import os

# Usa o código local, NÃO o do XAMPP
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

from app.services.extraction.complete_pdf_extractor import CompletePDFExtractor
import json

pdf_path = r'C:\Users\Gus Admin\Downloads\Adaptada\8ºB prova 4º per. 2025 CORRETA.pdf'

print("="*80)
print("TESTANDO EXTRAÇÃO COMPLETA DE PDF")
print("="*80)
print(f"\nArquivo: {pdf_path}")
print()

try:
    extractor = CompletePDFExtractor(pdf_path)
    result = extractor.extract_full()
    
    print(f"✅ Extração completa concluída!")
    print(f"\n📊 RESULTADO:")
    print(f"   - Total de questões: {len(result['questions'])}")
    print(f"   - Total de páginas: {result['total_pages']}")
    print(f"   - Total de imagens: {len(result['images'])}")
    print(f"   - Tamanho do texto completo: {len(result['full_text'])} caracteres")
    
    # Verifica texto de apoio
    if result['questions'] and result['questions'][0].get('support_text'):
        support = result['questions'][0]['support_text']
        print(f"\n📖 TEXTO DE APOIO ENCONTRADO:")
        print(f"   Tamanho: {len(support)} caracteres")
        print(f"   Primeiros 200 chars: {support[:200]}...")
    else:
        print(f"\n⚠️  Nenhum texto de apoio identificado")
    
    # Lista imagens
    print(f"\n🖼️  IMAGENS EXTRAÍDAS:")
    for i, img in enumerate(result['images'][:5], 1):  # Mostra até 5
        print(f"   {i}. Página {img['page']}, Formato: {img['format']}, Tamanho: {img['size_bytes']:,} bytes")
    
    if len(result['images']) > 5:
        print(f"   ... e mais {len(result['images']) - 5} imagens")
    
    # Mostra questões
    print(f"\n📝 QUESTÕES EXTRAÍDAS:")
    for i, q in enumerate(result['questions'][:3], 1):  # Mostra até 3
        print(f"\n   QUESTÃO {q.get('number', i)}:")
        statement = q.get('statement', '')[:150]
        print(f"   {statement}...")
        if q.get('options'):
            print(f"   Alternativas: {len(q['options'])}")
    
    # Salva resultado
    output_file = r'C:\Users\Gus Admin\Downloads\Adaptada\teste_extracao_completa.json'
    
    # Remove dados base64 para não deixar arquivo gigante
    result_light = result.copy()
    result_light['images'] = [
        {k: v for k, v in img.items() if k != 'data_base64'} 
        for img in result['images']
    ]
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(result_light, f, ensure_ascii=False, indent=2)
    
    print(f"\n✅ Resultado salvo em: {output_file}")
    print(f"\n{'='*80}")
    print("TESTE CONCLUÍDO COM SUCESSO!")
    print(f"{'='*80}")
    
except Exception as e:
    print(f"\n❌ ERRO: {type(e).__name__}")
    print(f"   Mensagem: {str(e)}")
    import traceback
    traceback.print_exc()
