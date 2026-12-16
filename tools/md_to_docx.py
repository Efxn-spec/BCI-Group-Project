"""Turn one of our Markdown drafts into an article-style Word file.

    pip install python-docx
    python tools/md_to_docx.py assignment-1/report/report-draft.md OUT.docx

Handles what our drafts use: # title, ## / ### headings, paragraphs with **bold** and
*italic*, "- " bullets, "1. " numbered items, "> " quotes, pipe tables, and figures
written as ![caption](relative/path.png). HTML comments (<!-- -->) are skipped.
Save the output OUTSIDE the repo if you add names or matric numbers to it.
"""
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

FONT = "Times New Roman"
INLINE = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)")


def add_runs(par, text, size=None, bold=False):
    for part in INLINE.split(text):
        if not part:
            continue
        if part.startswith("**"):
            r = par.add_run(part[2:-2])
            r.bold = True
        elif part.startswith("*"):
            r = par.add_run(part[1:-1])
            r.italic = True
            r.bold = bold
        elif part.startswith("`"):
            r = par.add_run(part[1:-1])
            r.font.name = "Consolas"
            r.bold = bold
        else:
            r = par.add_run(part)
            r.bold = bold
        if size:
            r.font.size = Pt(size)


def shade(cell, hex_fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    tc_pr.append(shd)


def add_table(doc, rows):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    cells = [r for r in cells if not all(re.fullmatch(r":?-{2,}:?", c) for c in r)]
    ncol = len(cells[0])
    t = doc.add_table(rows=len(cells), cols=ncol)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(cells):
        for j in range(ncol):
            cell = t.cell(i, j)
            cell.paragraphs[0].paragraph_format.space_after = Pt(0)
            add_runs(cell.paragraphs[0], row[j] if j < len(row) else "", size=9, bold=(i == 0))
            if i == 0:
                shade(cell, "D9DEE8")
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def convert(md_path, out_path):
    md_path = Path(md_path)
    text = re.sub(r"<!--.*?-->", "", md_path.read_text(encoding="utf-8"), flags=re.S)
    doc = Document()
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, side, Cm(2.2))
    normal = doc.styles["Normal"]
    normal.font.name, normal.font.size = FONT, Pt(11)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    normal.paragraph_format.space_after = Pt(6)
    for name, size in (("Title", 17), ("Heading 1", 13), ("Heading 2", 11.5)):
        st = doc.styles[name]
        st.font.name, st.font.size, st.font.bold = FONT, Pt(size), True
        st.font.color.rgb = RGBColor(0x1B, 0x22, 0x3C)
        fonts = st.element.rPr.rFonts
        for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
            fonts.attrib.pop(qn(attr), None)   # headings otherwise keep the theme font
        for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
            fonts.set(qn(attr), FONT)
        if name != "Title":
            st.font.italic = name == "Heading 2"

    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip():
            i += 1
            continue
        if line.startswith("|"):
            block = []
            while i < len(lines) and lines[i].startswith("|"):
                block.append(lines[i])
                i += 1
            add_table(doc, block)
            continue
        fig = re.fullmatch(r"!\[(.*)\]\((.+)\)", line.strip())
        if fig:
            cap, rel = fig.groups()
            img = (md_path.parent / rel).resolve()
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            tall = "64_channels" in img.name or "taxonomy" in img.name
            p.add_run().add_picture(str(img), width=Cm(13.5 if tall else 16.0))
            c = doc.add_paragraph()
            c.alignment = WD_ALIGN_PARAGRAPH.CENTER
            add_runs(c, cap, size=9.5)
            i += 1
            continue
        if line.startswith("# "):
            p = doc.add_paragraph(style="Title")
            add_runs(p, line[2:])
        elif line.startswith("## "):
            doc.add_paragraph(line[3:], style="Heading 1")
        elif line.startswith("### "):
            doc.add_paragraph(line[4:], style="Heading 2")
        elif line.startswith("> "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(1)
            p.paragraph_format.right_indent = Cm(1)
            add_runs(p, line[2:])
        elif re.match(r"^- ", line):
            add_runs(doc.add_paragraph(style="List Bullet"), line[2:])
        elif re.match(r"^\d+\. ", line):
            # write the number ourselves so every list restarts at its own "1."
            num, body = line.split(". ", 1)
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.9)
            p.paragraph_format.first_line_indent = Cm(-0.6)
            p.paragraph_format.space_after = Pt(3)
            p.add_run(f"{num}.\t")
            add_runs(p, body)
        else:
            p = doc.add_paragraph()
            if line.startswith("**Table"):
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.keep_with_next = True
                add_runs(p, line, size=9.5)
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                add_runs(p, line)
        i += 1
    doc.save(out_path)
    print("saved", out_path)


if __name__ == "__main__":
    convert(sys.argv[1], sys.argv[2])
