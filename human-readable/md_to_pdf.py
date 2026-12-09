#!/usr/bin/env python3
"""
Reusable Markdown -> Print-Ready B&W Ink-Saver Hindi PDF converter for MPSI Mains 2027 notes.
Uses Python-Markdown + WeasyPrint (Pango/HarfBuzz) with Noto Sans Devanagari.
Designed for zero wasted ink on black-and-white printers (white backgrounds, crisp dark borders & text).

Golden Font Scale (calibrated so 1857 Revolt page 1 fits exactly 28 points):
  body 10.5pt | h1 17.3pt | h2 12.8pt | h3 11.35pt | h4 10.7pt
  table 9.65pt | qb-q 10.0pt | mcq-opts 9.55pt | qb-ans 9.35pt | code 9.25pt | pre 9.05pt

Smart MCQ Layout:
  - Short 4-option MCQs -> single-row 4-column inline layout (table.mcq-opts-1row)
  - Medium/long 4-option MCQs -> compact 2-row x 2-column grid (table.mcq-opts-2row)

Usage:
    python3 human-readable/md_to_pdf.py <input.md> <output.pdf>
"""

import html as html_mod
import os
import re
import sys
import markdown
import weasyprint

CSS = """
@page {
    size: A4;
    margin: 13mm 13mm 15mm 13mm;
    @bottom-center {
        content: "पृष्ठ " counter(page) " / " counter(pages);
        font-family: "Noto Sans Devanagari", "DejaVu Sans", sans-serif;
        font-size: 8.5pt;
        color: #333333;
    }
}

* {
    box-sizing: border-box;
}

body {
    font-family: "Noto Sans Devanagari", "DejaVu Sans", sans-serif;
    font-size: 10.5pt;
    line-height: 1.56;
    color: #000000;
    background: #ffffff;
    margin: 0;
    padding: 0;
}

h1 {
    font-size: 17.3pt;
    font-weight: 700;
    color: #000000;
    background: #ffffff;
    border-bottom: 2px solid #000000;
    padding-bottom: 4px;
    margin: 0 0 9px 0;
    line-height: 1.32;
}

h2 {
    font-size: 12.8pt;
    font-weight: 700;
    color: #000000;
    background: #ffffff;
    border-left: 3.5px solid #000000;
    border-bottom: 1px solid #444444;
    padding: 2.5px 0 3.5px 8px;
    margin: 13px 0 7px 0;
    line-height: 1.36;
    break-after: avoid;
    page-break-after: avoid;
}

h3 {
    font-size: 11.35pt;
    font-weight: 700;
    color: #000000;
    margin: 9px 0 4px 0;
    line-height: 1.35;
    break-after: avoid;
    page-break-after: avoid;
}

h4 {
    font-size: 10.7pt;
    font-weight: 700;
    color: #111111;
    margin: 8px 0 3px 0;
    break-after: avoid;
    page-break-after: avoid;
}

p {
    margin: 0 0 6px 0;
    text-align: left;
}

strong, b {
    font-weight: 700;
    color: #000000;
}

ul, ol {
    margin: 3px 0 8px 0;
    padding-left: 19px;
}

li {
    margin-bottom: 3px;
}

li > ul, li > ol {
    margin-top: 2px;
    margin-bottom: 3px;
}

blockquote {
    background: #ffffff;
    border: 0.75px solid #666666;
    border-left: 3px solid #000000;
    border-radius: 2px;
    padding: 6px 10px;
    margin: 7px 0;
    color: #000000;
    break-inside: avoid;
    page-break-inside: avoid;
}

blockquote p:last-child {
    margin-bottom: 0;
}

hr {
    border: none;
    border-top: 1px solid #555555;
    margin: 8px 0;
}

table {
    width: 100%;
    border-collapse: collapse;
    margin: 7px 0 10px 0;
    font-size: 9.65pt;
    line-height: 1.44;
    table-layout: auto;
    background: #ffffff;
}

thead {
    display: table-header-group;
}

tr {
    break-inside: avoid;
    page-break-inside: avoid;
}

th {
    background-color: #ffffff;
    color: #000000;
    font-weight: 700;
    text-align: left;
    padding: 5px 7px;
    border: 1px solid #333333;
    border-bottom: 1.8px solid #000000;
    vertical-align: top;
}

td {
    background-color: #ffffff;
    color: #000000;
    padding: 4.5px 7px;
    border: 1px solid #777777;
    vertical-align: top;
    word-wrap: break-word;
    overflow-wrap: break-word;
}

/* Compact Question Bank & Smart MCQ Options (1-row for short, 2-row for medium/long) */
.qb-q {
    margin: 5px 0 2px 0;
    font-size: 10.0pt;
    line-height: 1.38;
    break-after: avoid;
    page-break-after: avoid;
}

.qb-q-label {
    font-weight: 700;
    color: #000000;
}

table.mcq-opts {
    width: 100%;
    border-collapse: collapse;
    margin: 1px 0 5px 0;
    font-size: 9.55pt;
    line-height: 1.34;
    break-inside: avoid;
    page-break-inside: avoid;
}

table.mcq-opts td {
    border: none;
    padding: 1px 8px 1.5px 6px;
    vertical-align: top;
}

table.mcq-opts-1row {
    table-layout: auto;
}

table.mcq-opts-1row td {
    white-space: nowrap;
    padding: 1px 10px 1.5px 6px;
}

table.mcq-opts-2row {
    table-layout: fixed;
}

table.mcq-opts-2row td {
    width: 50%;
}

.qb-ans {
    margin: 1.5px 0;
    font-size: 9.35pt;
    line-height: 1.34;
}

code {
    font-family: "DejaVu Sans Mono", "Noto Sans Devanagari", monospace;
    font-size: 9.25pt;
    background: #ffffff;
    border: 0.5px solid #888888;
    padding: 0.5px 3px;
    border-radius: 2px;
}

pre {
    background: #ffffff;
    border: 1px solid #666666;
    border-radius: 3px;
    padding: 6px 8px;
    font-size: 9.05pt;
    white-space: pre-wrap;
    break-inside: avoid;
}
"""

_MCQ_UL_RE = re.compile(
    r"<ul>\s*"
    r"<li>(\(a\)[\s\S]*?)</li>\s*"
    r"<li>(\(b\)[\s\S]*?)</li>\s*"
    r"<li>(\(c\)[\s\S]*?)</li>\s*"
    r"<li>(\(d\)[\s\S]*?)</li>\s*"
    r"</ul>",
    re.MULTILINE,
)

_QB_H3_P_RE = re.compile(
    r"<h3>(Q\d+)</h3>\s*<p>([\s\S]*?)</p>",
    re.MULTILINE,
)

_QB_ANS_P_RE = re.compile(
    r"<p>(Q\d+\s*[—–-]\s*\([a-d]\)[\s\S]*?)</p>",
    re.MULTILINE,
)

_TAG_RE = re.compile(r"<[^>]+>")
# Zero-width / combining Devanagari marks (matras, halant, nukta, chandrabindu, anusvara)
_COMBINING_RE = re.compile(r"[\u0900-\u0903\u093A-\u094F\u0951-\u0957\u0962-\u0963\u093C]")


def _visual_width(opt_html: str) -> int:
    """Estimate horizontal glyph count in Devanagari/Latin text (ignoring combining marks & HTML tags)."""
    plain = html_mod.unescape(_TAG_RE.sub("", opt_html)).strip()
    base = _COMBINING_RE.sub("", plain)
    return len(base)


def _fits_one_line(opts: tuple[str, str, str, str]) -> bool:
    """Return True when all 4 options are short enough to fit cleanly on a single A4 line at 9.55pt."""
    widths = [_visual_width(o) for o in opts]
    # At 9.55pt on 184mm A4 printable width (~80-85 base glyphs across 4 columns with padding),
    # capping sum <= 58 and max <= 22 guarantees crisp single-line rendering without overflow.
    return max(widths) <= 22 and sum(widths) <= 58


def _format_question_bank_html(html_body: str) -> str:
    # 1. Convert 4-option MCQ bullet lists into 1-row (if short) or 2-row x 2-column tables
    def _mcq_repl(m: re.Match) -> str:
        a, b, c, d = (m.group(i).strip() for i in range(1, 5))
        if _fits_one_line((a, b, c, d)):
            return (
                '<table class="mcq-opts mcq-opts-1row">'
                f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>"
                "</table>"
            )
        return (
            '<table class="mcq-opts mcq-opts-2row">'
            f"<tr><td>{a}</td><td>{b}</td></tr>"
            f"<tr><td>{c}</td><td>{d}</td></tr>"
            "</table>"
        )

    html_body = _MCQ_UL_RE.sub(_mcq_repl, html_body)

    # 2. Inline '### Q1' with its question paragraph to eliminate vertical waste
    def _q_repl(m: re.Match) -> str:
        qnum = m.group(1).strip()
        qtext = m.group(2).strip()
        return f'<p class="qb-q"><span class="qb-q-label">{qnum}.</span> {qtext}</p>'

    html_body = _QB_H3_P_RE.sub(_q_repl, html_body)

    # 3. Tighten answer-key lines ('Q1 — (b) — ...')
    html_body = _QB_ANS_P_RE.sub(r'<p class="qb-ans">\1</p>', html_body)

    return html_body


def convert_md_to_pdf(md_path: str, pdf_path: str) -> None:
    with open(md_path, "r", encoding="utf-8") as f:
        md_text = f.read()

    html_body = markdown.markdown(
        md_text,
        extensions=["tables", "fenced_code", "sane_lists", "nl2br"],
    )
    html_body = _format_question_bank_html(html_body)

    full_html = f"""<!DOCTYPE html>
<html lang="hi">
<head>
<meta charset="utf-8">
<style>{CSS}</style>
</head>
<body>
{html_body}
</body>
</html>
"""

    os.makedirs(os.path.dirname(os.path.abspath(pdf_path)), exist_ok=True)
    weasyprint.HTML(string=full_html).write_pdf(pdf_path)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 md_to_pdf.py <input.md> <output.pdf>", file=sys.stderr)
        sys.exit(1)
    convert_md_to_pdf(sys.argv[1], sys.argv[2])
    print(f"PDF generated: {sys.argv[2]}")
