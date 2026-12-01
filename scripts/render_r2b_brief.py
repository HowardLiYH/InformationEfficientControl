#!/usr/bin/env python3
"""Render the two-page R2B Markdown brief; document production, not scientific work.

Requires reportlab and pypdf (bundled document runtime). No numerical model imports.
"""
from pathlib import Path
import re
from xml.sax.saxutils import escape
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader

root=Path(__file__).resolve().parents[1]
source=root/'research/SUPERVISOR_DISCUSSION_BRIEF.md'
output=source.with_suffix('.pdf')
fonts=Path('/System/Library/Fonts/Supplemental')
pdfmetrics.registerFont(TTFont('Brief',str(fonts/'Arial Unicode.ttf')))
pdfmetrics.registerFont(TTFont('BriefBold',str(fonts/'Arial Bold.ttf')))
pdfmetrics.registerFontFamily('Brief',normal='Brief',bold='BriefBold',italic='Brief',boldItalic='BriefBold')
body=ParagraphStyle('Body',fontName='Brief',fontSize=9.5,leading=12.7,spaceAfter=7,textColor=HexColor('#24354A'))
heading=ParagraphStyle('Heading',parent=body,fontName='BriefBold',fontSize=13.2,leading=16.2,spaceBefore=6,spaceAfter=11,textColor=HexColor('#12334E'))
title=ParagraphStyle('Title',parent=heading,fontSize=19,leading=22,spaceAfter=8)
meta=ParagraphStyle('Meta',parent=body,fontSize=8.5,leading=11,textColor=HexColor('#52677A'),spaceAfter=12)
equation=ParagraphStyle('Equation',parent=body,fontSize=9.1,leading=12,leftIndent=8,rightIndent=8,spaceBefore=1,spaceAfter=8,backColor=HexColor('#F0F4F7'),borderPadding=5)

def markup(text):
    # Equivalent plain-letter notation for mathematical script glyphs absent in the PDF font.
    text=text.replace('𝒦','K').replace('𝓕','F').replace('−','-').replace('–','-').replace('—','-')
    text=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'\1',text)
    text=escape(text)
    submap=str.maketrans('₀₁₂₃₄₅₆₇₈₉₊₋ₜ','0123456789+-t')
    text=re.sub(r'[₀₁₂₃₄₅₆₇₈₉₊₋ₜ]+',lambda m:'<sub>'+m.group().translate(submap)+'</sub>',text)
    text=text.replace('ᵀ','<super>T</super>').replace('K̂','K_hat')
    text=text.replace('xH','x<sub>H</sub>').replace('Qf','Q<sub>f</sub>')
    text=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',text)
    return text.replace('`','')

content=source.read_text()
# The delivery note is useful in Markdown but redundant in its own PDF.
content=re.sub(r'This document has two explicit page sections\..*?promoted\.\n','',content)
story=[]
for block in content.strip().split('\n\n'):
    block=block.strip()
    if not block.strip(): continue
    if block.strip()=='<!-- PAGEBREAK -->': story.append(PageBreak()); continue
    if block.startswith('# '): style=title;block=block[2:]
    elif block.startswith('## '): style=heading;block=block[3:]
    elif block.startswith('**Supervisor discussion'): style=meta
    elif block.startswith('`'): style=equation
    else: style=body
    story.append(Paragraph(markup(block.replace('\n',' ')),style))

def page(c,doc):
    c.setStrokeColor(HexColor('#CFD9E2'));c.line(43,42,569,42)
    c.setFont('Brief',8);c.setFillColor(HexColor('#52677A'))
    c.drawString(43,29,'InformationEfficientControl  |  R2B scientific review  |  Private')
    c.drawRightString(569,29,f'{doc.page} / 2')

class StableCanvas(canvas.Canvas):
    def __init__(self,*args,**kwargs):
        kwargs['invariant']=1
        super().__init__(*args,**kwargs)

doc=SimpleDocTemplate(str(output),pagesize=(612,792),leftMargin=43,rightMargin=43,topMargin=34,bottomMargin=52,
    title='Satisfactory control and the need for relative guarantees',author='Yuhao Li - R2B research review',pageCompression=1)
doc.build(story,onFirstPage=page,onLaterPages=page,canvasmaker=StableCanvas)
reader=PdfReader(str(output))
assert len(reader.pages)==2, f'Expected two pages, got {len(reader.pages)}'
assert 'Page 1' in reader.pages[0].extract_text() and 'Page 2' in reader.pages[1].extract_text()
print(f'Wrote {output}; verified {len(reader.pages)} pages.')
