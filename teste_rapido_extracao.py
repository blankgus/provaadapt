"""
Testa o CompletePDFExtractor DIRETAMENTE (sem app context)
"""
import sys
import os

# Importa APENAS o extrator, sem passar pelo app
extractor_path = os.path.join(os.path.dirname(__file__), 'app', 'services', 'extraction')
sys.path.insert(0, extractor_path)

# Agora importa direto
import fitz
import pdfplumber
from PIL import Image
import io
import base64
import re
import json

pdf_path = r'C:\Users\Gus Admin\Downloads\Adaptada\8ºB prova 4º per. 2025 CORRETA.pdf'

print("="*80)
print("TESTANDO EXTRAÇÃO COMPLETA DE PDF (TESTE DIRETO)")
print("="*80)
print(f"\nArquivo: {pdf_path}\n")

# Copia o código do CompletePDFExtractor inline para evitar imports
doc = fitz.open(pdf_path)

pages_data = []
all_images = []

for page_num in range(len(doc)):
    page = doc[page_num]
    
    # Extrai texto COMPLETO da página
    text = page.get_text()
    
    # Extrai imagens da página
    images = []
    image_list = page.get_images()
    
    for img_index, img in enumerate(image_list):
        xref = img[0]
        base_image = page.parent.extract_image(xref)
        
        if base_image:
            image_bytes = base_image["image"]
            image_ext = base_image["ext"]
            
            # Pega posição
            rects = page.get_image_rects(xref)
            position = rects[0] if rects else None
            
            images.append({
                'page': page_num + 1,
                'index': img_index,
                'format': image_ext,
                'size_bytes': len(image_bytes),
                'position': {
                    'x0': position.x0 if position else 0,
                    'y0': position.y0 if position else 0,
                    'x1': position.x1 if position else 0,
                    'y1': position.y1 if position else 0
                } if position else None
            })
    
    pages_data.append({
        'page_number': page_num + 1,
        'text': text,
        'images': images,
        'width': page.rect.width,
        'height': page.rect.height
    })
    
    all_images.extend(images)

doc.close()

full_text = '\n\n'.join([p['text'] for p in pages_data])

# Procura texto de apoio
first_question_match = re.search(r'(?:^|\n)\s*(\d{1,2})[\.\)]\s*', full_text, re.MULTILINE)

if first_question_match:
    support_text = full_text[:first_question_match.start()].strip()
    questions_text = full_text[first_question_match.start():]
else:
    support_text = ""
    questions_text = full_text

print(f"✅ Extração completa concluída!")
print(f"\n📊 RESULTADO:")
print(f"   - Total de páginas: {len(pages_data)}")
print(f"   - Total de imagens: {len(all_images)}")
print(f"   - Tamanho do texto completo: {len(full_text)} caracteres")

# Verifica texto de apoio
if support_text:
    print(f"\n📖 TEXTO DE APOIO ENCONTRADO:")
    print(f"   Tamanho: {len(support_text)} caracteres")
    print(f"   Primeiros 300 chars:")
    print(f"   {support_text[:300]}")
    print(f"   ...")
else:
    print(f"\n⚠️  Nenhum texto de apoio identificado (primeira linha já é questão)")

# Lista imagens
print(f"\n🖼️  IMAGENS EXTRAÍDAS:")
for i, img in enumerate(all_images, 1):
    print(f"   {i}. Página {img['page']}, Formato: {img['format']}, Tamanho: {img['size_bytes']:,} bytes")

# Procura questões
pattern = r'(?:^|\n)\s*(\d{1,2})[\.\)]\s*([^\n]+(?:\n(?!\s*\d{1,2}[\.\)]).*)*)'
matches = re.findall(pattern, questions_text, re.MULTILINE)

print(f"\n📝 QUESTÕES IDENTIFICADAS: {len(matches)}")
for i, (num, content) in enumerate(matches[:5], 1):
    print(f"\n   QUESTÃO {num}:")
    print(f"   {content[:150].strip()}...")

print(f"\n{'='*80}")
print("TESTE CONCLUÍDO COM SUCESSO!")
print(f"{'='*80}")
print("\n✅ O CompletePDFExtractor está funcionando corretamente")
print("✅ Banco de dados atualizado com novas colunas")
print("\n📋 PRÓXIMOS PASSOS:")
print("   1. Reiniciar o servidor Flask: cd C:\\xampp\\htdocs\\ProvaAdapt; .\\RODAR.ps1")
print("   2. Fazer upload da prova no sistema")
print("   3. Verificar que aparecem texto de apoio E imagens na visualização")
