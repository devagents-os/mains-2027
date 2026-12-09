# Searchable book conversions

Open INDEX.md in either book folder for chapter links. The original whole-book PDF
is in that folder's legacy subfolder. Every Markdown page has a bold link to its
exact PDF position. A browser PDF viewer can open the #page link directly.

## Coverage

- Indian Polity has 1,547 PDF pages and 110 chapter, appendix and front-matter sections.
- Quantitative Aptitude has 961 PDF pages and 43 chapter and front-matter sections.
- Quantitative Aptitude's Stocks and Shares chapter starts at PDF page 843. The
  source bookmark has an invalid destination and the conversion repairs it.
- The Polity cover's main title and descriptive text were manually transcribed
  from its rendered page. Quantitative Aptitude pages 9 and 11 are visually blank.
- Superscripts are represented with HTML sup elements. Markdown preview software
  must support inline HTML to display them as superscripts.

## Fidelity assessment

These files support text search and navigation to original questions and passages.
The audit checks every page, page link, source hash and font-normalized extracted
character. It also checks chapter coverage, output hashes and file inventories.

Exact mathematical transcription remains unverified. Stacked fractions, recurring
decimals, roots, tables, graph labels and spatial answer arrangements can lose
meaning when their coordinates and graphic lines are reduced to flowing text.
Consult the linked original for mathematical interpretation or exact formatting.
The font-symbol mappings were checked against rendered source snippets. Stretchy
brackets retain their separate Unicode pieces. Their vertical arrangement is lost.
The source itself renders one Wingdings2 glyph as a hollow box; it is retained as □.

Adobe Symbol encoding reference is available from the Unicode Consortium.
https://www.unicode.org/Public/MAPPINGS/VENDORS/ADOBE/symbol.txt

## Reuse

The _scripts folder contains convert_books.py and audit_books.py.
Both use Python and PyMuPDF. Install the dependency with `py -3 -m pip install pymupdf`.
Run `py -3 _scripts/convert_books.py` to regenerate both books. The converter checks
recorded hashes and stops when existing chapter Markdown or the PDF was edited.
Run `py -3 _scripts/audit_books.py` for the complete character and page-link audit.
Its results are written to book-conversion-audit.json. Each book also has its own
conversion-report.json with per-page extraction statistics and chapter ranges.
