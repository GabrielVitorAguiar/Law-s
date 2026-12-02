from pathlib import Path
import re
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "Documentacao_Completa_Laws.md"
OUTPUT = ROOT / "Documentacao_Completa_Laws.docx"

doc = Document()
section = doc.sections[0]
section.top_margin = Inches(.78)
section.bottom_margin = Inches(.75)
section.left_margin = Inches(.85)
section.right_margin = Inches(.85)

styles = doc.styles
styles['Normal'].font.name = 'Aptos'
styles['Normal'].font.size = Pt(10.5)
styles['Normal'].font.color.rgb = RGBColor(10, 15, 44)
styles['Normal'].paragraph_format.space_after = Pt(6)
styles['Normal'].paragraph_format.line_spacing = 1.08
for name, size, color in [('Title', 28, '0A0F2C'), ('Heading 1', 19, '0052FF'), ('Heading 2', 14, '0A0F2C'), ('Heading 3', 11, '0052FF')]:
    style = styles[name]
    style.font.name = 'Aptos Display'
    style.font.size = Pt(size)
    style.font.bold = True
    style.font.color.rgb = RGBColor.from_string(color)
    style.paragraph_format.space_before = Pt(13 if name != 'Title' else 0)
    style.paragraph_format.space_after = Pt(6)

header = section.header.paragraphs[0]
header.text = "LAW’S  |  DOCUMENTAÇÃO DO SISTEMA"
header.style = styles['Caption']
header.runs[0].font.color.rgb = RGBColor(90, 108, 140)
footer = section.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
run = footer.add_run('Law’s  •  Página ')
run.font.size = Pt(9)
run.font.color.rgb = RGBColor(90, 108, 140)
field = OxmlElement('w:fldSimple'); field.set(qn('w:instr'), 'PAGE'); footer._p.append(field)

def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), fill); tcPr.append(shd)

def set_cell_margins(cell, top=90, start=100, bottom=90, end=100):
    tc = cell._tc; tcPr = tc.get_or_add_tcPr()
    margins = OxmlElement('w:tcMar')
    for key, val in [('top', top), ('start', start), ('bottom', bottom), ('end', end)]:
        el = OxmlElement('w:' + key); el.set(qn('w:w'), str(val)); el.set(qn('w:type'), 'dxa'); margins.append(el)
    tcPr.append(margins)

def inline(p, text):
    # Render Markdown bold and inline code without carrying markup into the document.
    parts = re.split(r'(\*\*.*?\*\*|`[^`]+`|\[[^\]]+\]\([^)]+\))', text)
    for part in parts:
        if not part: continue
        if part.startswith('**') and part.endswith('**'):
            p.add_run(part[2:-2]).bold = True
        elif part.startswith('`') and part.endswith('`'):
            r = p.add_run(part[1:-1]); r.font.name = 'Consolas'; r.font.size = Pt(9)
        elif part.startswith('['):
            m = re.match(r'\[([^\]]+)\]\(([^)]+)\)', part)
            if m:
                r = p.add_run(m.group(1)); r.font.color.rgb = RGBColor(0, 82, 255)
            else: p.add_run(part)
        else: p.add_run(part)

lines = SOURCE.read_text(encoding='utf-8').splitlines()
i = 0
first_h1 = True
while i < len(lines):
    line = lines[i].strip()
    if not line:
        i += 1; continue
    if line.startswith('|'):
        rows = []
        while i < len(lines) and lines[i].strip().startswith('|'):
            cells = [x.strip() for x in lines[i].strip().strip('|').split('|')]
            if not all(re.fullmatch(r':?-{3,}:?', x.replace(' ', '')) for x in cells): rows.append(cells)
            i += 1
        if rows:
            table = doc.add_table(rows=0, cols=max(map(len, rows)))
            table.alignment = WD_TABLE_ALIGNMENT.CENTER
            table.style = 'Table Grid'
            for ri, row in enumerate(rows):
                cells = table.add_row().cells
                for ci, cell in enumerate(cells):
                    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
                    set_cell_margins(cell)
                    if ri == 0: shade(cell, 'EAF1FF')
                    p = cell.paragraphs[0]; p.paragraph_format.space_after = Pt(1)
                    inline(p, row[ci] if ci < len(row) else '')
                    for r in p.runs:
                        r.font.size = Pt(8.7)
                        if ri == 0: r.bold = True
            doc.add_paragraph().paragraph_format.space_after = Pt(1)
        continue
    if line.startswith('# '):
        p = doc.add_paragraph(style='Title' if first_h1 else 'Heading 1')
        inline(p, line[2:]); first_h1 = False; i += 1; continue
    if line.startswith('## '):
        p = doc.add_paragraph(style='Subtitle' if first_h1 else 'Heading 2')
        inline(p, line[3:]); i += 1; continue
    if line.startswith('### '):
        p = doc.add_paragraph(style='Heading 2'); inline(p, line[4:]); i += 1; continue
    if line.startswith('#### '):
        p = doc.add_paragraph(style='Heading 3'); inline(p, line[5:]); i += 1; continue
    if line.startswith('> '):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(.2)
        p.paragraph_format.right_indent = Inches(.15)
        p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(9)
        inline(p, line[2:])
        for r in p.runs: r.italic = True; r.font.color.rgb = RGBColor(70, 86, 117)
        i += 1; continue
    if re.match(r'^[-*] ', line):
        p = doc.add_paragraph(style='List Bullet'); inline(p, line[2:]); i += 1; continue
    if re.match(r'^\d+\. ', line):
        p = doc.add_paragraph(style='List Number'); inline(p, re.sub(r'^\d+\. ', '', line)); i += 1; continue
    p = doc.add_paragraph(); inline(p, line); i += 1

doc.core_properties.title = 'Documentação completa do Law’s'
doc.core_properties.subject = 'Visão do sistema, operação e manual do usuário'
doc.core_properties.author = 'Projeto Law’s'
doc.save(OUTPUT)
print(OUTPUT)
