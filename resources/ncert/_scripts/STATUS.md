# NCERT conversion

The complete output is in C:\Users\hp\Pictures\mains\ncert.

## Checked output

- 554 manually reviewed chapter and section titles.
- Class 9 has 57 PDFs and 57 Markdown files.
- Class 10 has 60 PDFs and 60 Markdown files.
- Class 11 has 217 PDFs and 217 Markdown files.
- Class 12 has 220 PDFs and 220 Markdown files.
- Every PDF is renamed and stored in its subject's legacy subfolder.
- Every corresponding Markdown file is in the subject folder.
- All 554 original PDF hashes and byte counts match the download manifest.
- All 554 Markdown hashes, names and headings match the reviewed inventory.
- All 10,690 page sections have a bold link to the matching original PDF page.
- The audit found zero missing, extra or unmoved PDFs and chapter Markdown files.
- The output contains zero extracted image files, ZIPs or partial files.
- The four delivered class scripts passed repeat-run checks.
- All three decoder tests passed. A separate isolated refresh test passed.

## Reading and rerunning

The delivered _scripts folder contains the four class entrypoints, shared converter,
font decoder, mapping table, manual title tables, tests and audit.
READ-ME.txt in the book collection gives commands and explains page links.
The manifest retains download paths and records the renamed PDF and Markdown paths.

## Extraction limits

Fourteen pages have no extractable text. Each has an explicit marker and a source
page link. The full list is in progress-audit.json.
Some Hindi letters and word spacing remain imperfect. Equations, tables, diagrams
and reading order should be checked in the linked original page when needed.
PDF page numbers identify positions in each chapter PDF. Viewer support for the
#page fragment determines whether clicking opens directly at that position.

The old prepare.py cache is partial. The delivered title tables and manifest are
the authoritative inventory used by conversion and audit.

The closing report is _scripts/progress-audit.json in the book collection.
