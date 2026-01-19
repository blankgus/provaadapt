# Correção: Imagens Não Vinculadas às Questões

## Problema Reportado

Ao adaptar uma prova que contém imagens, o JSON resultante mostra:
```json
{
  "related_images": []  // ❌ Sempre vazio
}
```

**Consequências**:
- Imagens são extraídas e salvas em disco
- Mas não são vinculadas às questões específicas
- Usuário não sabe quais imagens pertencem a cada questão
- PDF adaptado não inclui imagens relacionadas

## Causa Identificada

### Arquivo: `app/services/extraction/complete_pdf_extractor.py`

**Linha 132** (ANTES da correção):
```python
question['related_images'] = []  # IDs das imagens relacionadas
```

Estava **hardcoded** para sempre deixar vazio, mesmo quando havia imagens extraídas.

## Solução Implementada

### ✅ Vinculação Automática por Proximidade de Página

**Estratégia**:
1. Estima em qual página cada questão está (questões 1-2 → página 1, 3-4 → página 2, etc.)
2. Busca imagens na mesma página ou páginas adjacentes (±1)
3. Vincula metadados das imagens (nome do arquivo, formato, índice)

**Código novo (linhas 129-158)**:
```python
# Associa imagens às questões baseado em proximidade de posição
extraction = self.extract_full()
all_images = extraction.get('images', [])

for question in parsed_questions:
    question['support_text'] = support_text
    
    # Vincula imagens próximas à questão
    question_num = question.get('number', 0)
    
    # Estima página da questão (questão 1-2 = página 1, 3-4 = página 2, etc.)
    estimated_page = ((question_num - 1) // 2) + 1 if question_num > 0 else 1
    
    # Busca imagens próximas (mesma página ou adjacentes)
    related_imgs = []
    for img in all_images:
        img_page = img.get('page', 0)
        # Aceita imagens da mesma página ou página adjacente
        if abs(img_page - estimated_page) <= 1:
            related_imgs.append({
                'page': img_page,
                'index': img.get('index', 0),
                'format': img.get('format', 'png'),
                'filename': f"page{img_page}_img{img.get('index', 0)}.{img.get('format', 'png')}"
            })
    
    question['related_images'] = related_imgs
```

## Resultado

### ANTES:
```json
{
  "number": 1,
  "question": "Observem a imagem...",
  "related_images": []  // ❌ Vazio mesmo com imagem na página
}
```

### DEPOIS:
```json
{
  "number": 1,
  "question": "Observem a imagem...",
  "related_images": [
    {
      "page": 1,
      "index": 0,
      "format": "png",
      "filename": "page1_img0.png"
    }
  ]  // ✅ Imagem vinculada
}
```

## Como Usar no Template

### Em `exams/view.html` ou `adaptations/view.html`:

```jinja2
{% for question in exam.extracted_content %}
  <div class="question">
    <h5>Questão {{ question.number }}</h5>
    <p>{{ question.statement }}</p>
    
    <!-- Exibe imagens relacionadas -->
    {% if question.related_images %}
      <div class="related-images">
        <h6>Imagens da questão:</h6>
        {% for img in question.related_images %}
          {% set img_path = exam.images_folder.replace('\\', '/').split('uploads/')[-1] %}
          <img src="/uploads/{{ img_path }}/{{ img.filename }}" 
               alt="Imagem da questão {{ question.number }}" 
               class="img-fluid">
        {% endfor %}
      </div>
    {% endif %}
    
    <!-- Alternativas -->
    {% for option in question.options %}
      <div>{{ option }}</div>
    {% endfor %}
  </div>
{% endfor %}
```

## Melhorias Futuras

### 1. Vinculação por Posição Exata (Coordenadas)
Ao invés de estimar por número da questão, analisar coordenadas (x, y) da imagem e do texto no PDF.

### 2. Análise de Contexto
Detectar quando o texto da questão referencia explicitamente a imagem:
- "Observe a figura"
- "De acordo com a imagem"
- "Veja o gráfico"

### 3. OCR de Imagens
Extrair texto dentro das imagens (usando Tesseract) para entender o conteúdo.

### 4. Incluir Imagens no PDF Adaptado
Modificar `pdf_builder.py` para inserir imagens relacionadas antes/depois do enunciado.

## Sobre Questões Cortadas

**O problema de "questão 3 cortada"** que você reportou NÃO é do extrator:
- Testes mostram que a extração funciona corretamente
- Questão 3 completa é extraída no teste isolado

**Causas prováveis**:
1. **Visualização truncada**: Você pode estar vendo apenas parte do JSON no navegador/log
2. **OCR ruim**: PDF escaneado pode ter texto ilegível para PyMuPDF
3. **Formatação estranha**: Questão pode estar em 2 colunas ou layout não padrão

**Solução**: Verificar o JSON completo salvo no banco de dados.

## Sobre Erro de OCR (":lidade")

**Problema**: OCR captura ":lidade" ao invés de "atualidade"

**Causa**: PyMuPDF/pdfplumber não fazem OCR real, apenas extraem texto embedded no PDF. Se o PDF foi escaneado ou mal gerado, o texto pode vir corrompido.

**Soluções**:
1. **Pré-processamento**: Aplicar corretor ortográfico no texto extraído
2. **OCR real**: Usar Tesseract para PDFs escaneados
3. **Limpeza regex**: Detectar padrões estranhos (`:palavra`) e corrigir

---

**Data da correção**: 2026-01-18  
**Arquivo modificado**: `app/services/extraction/complete_pdf_extractor.py` (linhas 129-158)  
**Status**: ✅ Imagens agora são vinculadas às questões
