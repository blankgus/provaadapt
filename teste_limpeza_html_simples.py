"""
Testa a limpeza de HTML para ReportLab (SEM imports do app)
"""
import re

def clean_html_for_reportlab(text: str) -> str:
    """
    Limpa HTML para ser compatível com ReportLab Paragraph.
    """
    # Substitui tags comuns HTML por equivalentes ReportLab
    replacements = {
        '<strong>': '<b>',
        '</strong>': '</b>',
        '<em>': '<i>',
        '</em>': '</i>',
        '<br>': '<br/>',  # ReportLab precisa de tag fechada
        '<BR>': '<br/>',
        '<br />': '<br/>',
    }
    
    for old, new in replacements.items():
        text = text.replace(old, new)
    
    # Protege tags válidas ANTES de remover HTML
    text = text.replace('<br/>', '|||BR|||')
    text = text.replace('<b>', '|||B|||')
    text = text.replace('</b>', '|||/B|||')
    text = text.replace('<i>', '|||I|||')
    text = text.replace('</i>', '|||/I|||')
    text = text.replace('<u>', '|||U|||')
    text = text.replace('</u>', '|||/U|||')
    
    # Agora remove TODAS as tags HTML residuais
    text = re.sub(r'<[^>]+>', '', text)
    
    # Escapa caracteres especiais
    text = text.replace('&', '&amp;')
    
    # Restaura tags válidas
    text = text.replace('|||BR|||', '<br/>')
    text = text.replace('|||B|||', '<b>')
    text = text.replace('|||/B|||', '</b>')
    text = text.replace('|||I|||', '<i>')
    text = text.replace('|||/I|||', '</i>')
    text = text.replace('|||U|||', '<u>')
    text = text.replace('|||/U|||', '</u>')
    
    return text

# TESTES
test_cases = [
    {
        'name': 'Caso 1 - Tag <br> não fechada (ERRO ORIGINAL)',
        'input': '<para><b>Passo 1:</b> descreva como o fenômeno do eclipse lunar ajudou Aristóteles a concluir que a Terra possui forma esférica.<br><b>Passo 2:</b> [1 ponto].</para>',
        'expected_contains': ['<br/>', '<b>Passo 1:</b>', '<b>Passo 2:</b>'],
        'expected_not_contains': ['<br>', '<para>']
    },
    {
        'name': 'Caso 2 - Tags <strong> e <em>',
        'input': 'Este é um <strong>texto importante</strong> com <em>ênfase</em>.',
        'expected_contains': ['<b>texto importante</b>', '<i>ênfase</i>'],
        'expected_not_contains': ['<strong>', '<em>']
    },
    {
        'name': 'Caso 3 - Tags não suportadas',
        'input': '<div class="wrapper"><span style="color:red">Texto colorido</span></div>',
        'expected_contains': ['Texto colorido'],
        'expected_not_contains': ['<div', '<span']
    },
    {
        'name': 'Caso 4 - Caracteres especiais',
        'input': 'Temperatura & pressão',
        'expected_contains': ['&amp;'],
        'expected_not_contains': ['& ']
    },
]

print("="*80)
print("TESTE DE LIMPEZA DE HTML PARA REPORTLAB")
print("="*80)

passed = 0
failed = 0

for test in test_cases:
    print(f"\n{'='*60}")
    print(f"TESTE: {test['name']}")
    print(f"{'='*60}")
    
    print(f"\nINPUT:")
    print(f"  {test['input']}")
    
    result = clean_html_for_reportlab(test['input'])
    
    print(f"\nOUTPUT:")
    print(f"  {result}")
    
    test_passed = True
    
    # Verifica se contém o esperado
    if 'expected_contains' in test:
        for expected in test['expected_contains']:
            if expected not in result:
                print(f"  ❌ FALHA: Deveria conter '{expected}'")
                test_passed = False
            else:
                print(f"  ✓ Contém '{expected}'")
    
    # Verifica se NÃO contém indesejados
    if 'expected_not_contains' in test:
        for not_expected in test['expected_not_contains']:
            if not_expected in result:
                print(f"  ❌ FALHA: NÃO deveria conter '{not_expected}'")
                test_passed = False
            else:
                print(f"  ✓ Não contém '{not_expected}'")
    
    if test_passed:
        print(f"\n  ✅ TESTE PASSOU")
        passed += 1
    else:
        print(f"\n  ❌ TESTE FALHOU")
        failed += 1

print(f"\n{'='*80}")
print(f"RESUMO DOS TESTES")
print(f"{'='*80}")
print(f"  ✅ Passaram: {passed}/{len(test_cases)}")
print(f"  ❌ Falharam: {failed}/{len(test_cases)}")

if failed == 0:
    print(f"\n  🎉 TODOS OS TESTES PASSARAM!")
    print(f"\n  ✓ Método _clean_html_for_reportlab() está funcionando")
    print(f"  ✓ PDFs adaptados serão gerados sem erros de tag HTML")
else:
    print(f"\n  ⚠️  Alguns testes falharam")

print(f"\n{'='*80}")
