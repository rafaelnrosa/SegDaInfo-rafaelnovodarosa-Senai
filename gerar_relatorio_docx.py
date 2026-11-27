from pathlib import Path
import re

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.shared import Inches, Pt


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "RELATORIO_SEGURANCA_CLEITHULHU.md"
OUTPUT = ROOT / "RELATORIO_SEGURANCA_CLEITHULHU.docx"


def set_document_defaults(document):
    section = document.sections[0]
    section.top_margin = Inches(0.7)
    section.bottom_margin = Inches(0.7)
    section.left_margin = Inches(0.75)
    section.right_margin = Inches(0.75)

    style = document.styles["Normal"]
    style.font.name = "Aptos"
    style.font.size = Pt(10.5)

    for style_name in ("Title", "Heading 1", "Heading 2", "Heading 3"):
        style = document.styles[style_name]
        style.font.name = "Aptos Display"


def add_table(document, header, rows):
    table = document.add_table(rows=1, cols=len(header))
    table.style = "Table Grid"

    for index, text in enumerate(header):
        table.rows[0].cells[index].text = text

    for row in rows:
        cells = table.add_row().cells
        for index, text in enumerate(row):
            cells[index].text = text


def clean_markdown_line(line):
    line = re.sub(r"\*\*(.*?)\*\*", r"\1", line)
    line = re.sub(r"`([^`]+)`", r"\1", line)
    return line


def markdown_to_docx(document, source):
    in_code = False
    code_lines = []
    lines = source.read_text(encoding="utf-8").splitlines()
    index = 0

    while index < len(lines):
        line = lines[index].rstrip()

        if line.startswith("```"):
            if in_code:
                paragraph = document.add_paragraph()
                run = paragraph.add_run("\n".join(code_lines))
                run.name = "Consolas"
                run.font.size = Pt(9)
                paragraph.style = "No Spacing"
                code_lines = []
            in_code = not in_code
            index += 1
            continue

        if in_code:
            code_lines.append(line)
            index += 1
            continue

        if not line:
            index += 1
            continue

        if line.startswith("# "):
            paragraph = document.add_heading(clean_markdown_line(line[2:]), level=1)
        elif line.startswith("## "):
            document.add_heading(clean_markdown_line(line[2:]), level=2)
        elif line.startswith("### "):
            document.add_heading(clean_markdown_line(line[4:]), level=3)
        elif line.startswith("| ") and line.endswith(" |"):
            table_lines = []
            while index < len(lines) and lines[index].strip().startswith("|"):
                table_lines.append(lines[index].strip())
                index += 1

            rows = []
            for table_line in table_lines:
                if re.fullmatch(r"\|\s*:?-+:?\s*(\|\s*:?-+:?\s*)+\|", table_line):
                    continue
                cells = [cell.strip() for cell in table_line.strip("|").split("|")]
                rows.append(cells)

            if rows:
                add_table(document, rows[0], rows[1:])
            continue
        elif line.startswith("- "):
            document.add_paragraph(
                clean_markdown_line(line[2:]), style="List Bullet"
            )
        elif re.match(r"^\d+\. ", line):
            document.add_paragraph(
                clean_markdown_line(re.sub(r"^\d+\. ", "", line)),
                style="List Number",
            )
        elif line == "---":
            paragraph = document.add_paragraph()
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = paragraph.add_run("—")
        else:
            document.add_paragraph(clean_markdown_line(line))

        index += 1


def main():
    document = Document()
    set_document_defaults(document)
    markdown_to_docx(document, SOURCE)

    title = document.paragraphs[0]
    title.style = "Title"
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    document.save(OUTPUT)
    print(f"Documento criado: {OUTPUT}")


if __name__ == "__main__":
    main()
