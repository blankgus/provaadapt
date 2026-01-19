
    def _create_support_text(self, support_text: str, styles: Dict) -> list:
        """Cria seção de texto de apoio/referência"""
        story = []
        
        story.append(Paragraph("<b>TEXTO DE APOIO</b>", styles['Question']))
        story.append(Spacer(1, 3*mm))
        
        # Limpa e formata o texto
        support_clean = self._clean_html_for_reportlab(support_text)
        support_clean = support_clean.replace('\n', '<br/>')
        
        story.append(Paragraph(support_clean, styles['Statement']))
        story.append(Spacer(1, 8*mm))
        story.append(Paragraph("━" * 50, styles['Header']))
        story.append(Spacer(1, 8*mm))
        
        return story
