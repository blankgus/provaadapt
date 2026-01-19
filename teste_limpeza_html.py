"""
Testa a limpeza de HTML para ReportLab
"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

# Importa apenas o PDFBuilder
from app.services.generation.pdf_builder import PDFBuilder

# Textos problemáticos relatados
test_cases = [
    {
        'name': 'Caso 1 - Tag <br> não fechada',
        'input': '<para><b>Passo 1:</b> descreva como o fenômeno do eclipse lunar ajudou Aristóteles a concluir que a Terra possui forma esférica.<br><b>Passo 2:</b> [1 ponto] __________________________________________________________________.</para>',
        'expected_contains': ['<br/>', '<b>Passo 1:</b>']
    },
    {
        'name': 'Caso 2 - Tags <strong> e <em>',
        'input': 'Este é um <strong>texto importante</strong> com <em>ênfase</em>.',
        'expected_contains': ['<b>texto importante</b>', '<i>ênfase</i>']
    },
    {
        'name': 'Caso 3 - Tags não suportadas',
        'input': '<div class="wrapper"><span style="color:red">Texto colorido</span></div>',
        'expected_contains': ['Texto colorido'],
        'expected_not_contains': ['<div', '<span']
    },
    {
        'name': 'Caso 4 - Caracteres especiais',
        'input': 'Temperatura & pressão < 100°C',
        'expected_contains': ['&amp;', '°C']
    },
    {
        'name': 'Caso 5 - Mix complexo',
        'input': '<p>Questão <strong>difícil</strong>:<br>a) Opção A<br/>b) Opção B</p>',
        'expected_contains': ['<b>difícil</b>', '<br/>'],
        'expected_not_contains': ['<p>', '<strong>']
    }
]

print("="*80)
print("TESTE DE LIMPEZA DE HTML PARA REPORTLAB")
print("="*80)

builder = PDFBuilder()

passed = 0
failed = 0

for test in test_cases:
    print(f"\n{'='*80}")
    print(f"TESTE: {test['name']}")
    print(f"{'='*80}")
    
    print(f"\nINPUT:")
    print(f"  {test['input'][:100]}{'...' if len(test['input']) > 100 else ''}")
    
    try:
        result = builder._clean_html_for_reportlab(test['input'])
        
        print(f"\nOUTPUT:")
        print(f"  {result[:150]}{'...' if len(result) > 150 else ''}")
        
        # Verifica se contém o esperado
        all_contains = True
        if 'expected_contains' in test:
            for expected in test['expected_contains']:
                if expected not in result:
                    print(f"\n  ❌ FALHA: Deveria conter '{expected}'")
                    all_contains = False
                else:
                    print(f"  ✓ Contém '{expected}'")
        
        # Verifica se NÃO contém indesejados
        none_contains = True
        if 'expected_not_contains' in test:
            for not_expected in test['expected_not_contains']:
                if not_expected in result:
                    print(f"\n  ❌ FALHA: NÃO deveria conter '{not_expected}'")
                    none_contains = False
                else:
                    print(f"  ✓ Não contém '{not_expected}'")
        
        if all_contains and none_contains:
            print(f"\n  ✅ TESTE PASSOU")
            passed += 1
        else:
            print(f"\n  ❌ TESTE FALHOU")
            failed += 1
            
    except Exception as e:
        print(f"\n  ❌ ERRO: {type(e).__name__}: {str(e)}")
        failed += 1

print(f"\n{'='*80}")
print(f"RESUMO DOS TESTES")
print(f"{'='*80}")
print(f"  ✅ Passaram: {passed}/{len(test_cases)}")
print(f"  ❌ Falharam: {failed}/{len(test_cases)}")

if failed == 0:
    print(f"\n  🎉 TODOS OS TESTES PASSARAM!")
    print(f"\n  ✓ PDFBuilder._clean_html_for_reportlab() está funcionando corretamente")
    print(f"  ✓ Pronto para gerar PDFs adaptados sem erros de tag HTML")
else:
    print(f"\n  ⚠️  Alguns testes falharam, verificar implementação")

print(f"\n{'='*80}")
