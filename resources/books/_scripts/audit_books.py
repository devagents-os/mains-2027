"""Audit every source page, extracted character, output hash and page link."""
from collections import Counter
import hashlib
import html
import json
from pathlib import Path
import re
from urllib.parse import unquote

import pymupdf
from convert_books import ROOT, BOOKS, MANUAL_PAGES, normalize_span


def characters(text):
    return Counter(character for character in text if not character.isspace())


def audit():
    findings = []
    for folder_name in BOOKS:
        folder = ROOT / folder_name
        report = json.loads((folder / 'conversion-report.json').read_text(encoding='utf-8'))
        source = Path(report['pdf'])
        assert source.parent == folder / 'legacy'
        assert hashlib.sha256(source.read_bytes()).hexdigest() == report['source_sha256']
        checked_pages = []
        with pymupdf.open(source) as document:
            assert len(document) == report['page_count']
            for chapter in report['chapters']:
                markdown = folder / chapter['markdown']
                raw = markdown.read_bytes()
                assert hashlib.sha256(raw).hexdigest() == chapter['sha256']
                text = raw.decode('utf-8').replace('\r\n', '\n')
                assert text.startswith('# ' + chapter['title'] + '\n')
                parts = re.split(r'^## PDF page (\d+)\s*\n', text, flags=re.MULTILINE)
                numbers = [int(parts[i]) for i in range(1, len(parts), 2)]
                assert numbers == list(range(chapter['start'], chapter['end'] + 1))
                for i in range(1, len(parts), 2):
                    number = int(parts[i])
                    section = parts[i + 1]
                    links = re.findall(r'^> \*\*📖 ORIGINAL PAGE (\d+) — \[OPEN PDF AT THIS PAGE\]\(([^\n]+)\)\*\*$', section, flags=re.MULTILINE)
                    assert len(links) == 1, (markdown, number)
                    label, target = links[0]
                    path, fragment = unquote(target).rsplit('#', 1)
                    assert int(label) == number and fragment == f'page={number}'
                    assert (folder / path).resolve() == source.resolve()
                    body = section.split(')**', 1)[1].strip()
                    body = re.sub(r'^> \*\*Symbol check needed\*\*[^\n]*\n*', '', body).strip()
                    body = re.sub(r'</?sup>', '', body)
                    body = html.unescape(body)
                    flags = pymupdf.TEXTFLAGS_DICT & ~pymupdf.TEXT_PRESERVE_IMAGES
                    data = document[number - 1].get_text('dict', flags=flags)
                    original = ''.join(normalize_span(span['text'], span['font']) for block in data['blocks']
                                       for line in block.get('lines', []) for span in line['spans'])
                    if (folder_name, number) in MANUAL_PAGES:
                        assert characters(body) == characters(MANUAL_PAGES[(folder_name, number)])
                    elif original.strip():
                        assert characters(body) == characters(original), (markdown, number, 'Extracted characters differ')
                    else:
                        assert body == '[No extractable text. Open the original page above.]'
                    checked_pages.append(number)
        assert checked_pages == list(range(1, report['page_count'] + 1))
        expected = {chapter['markdown'] for chapter in report['chapters']} | {'INDEX.md'}
        assert {p.name for p in folder.glob('*.md')} == expected
        assert not list(folder.rglob('*.part'))
        assert len(list(folder.rglob('*.pdf'))) == 1
        finding = {
            'book': folder_name, 'pages_verified': len(checked_pages),
            'markdown_sections': len(report['chapters']),
            'page_links_verified': len(checked_pages),
            'source_pdf_hash_verified': True,
            'all_font_normalized_nonwhitespace_characters_preserved': True,
            'perfect_mathematical_transcription_proven': False,
            'extraction_summary': report['summary'],
        }
        findings.append(finding)
        print(json.dumps({key: value for key, value in finding.items() if key != 'extraction_summary'}), flush=True)
    (ROOT / 'book-conversion-audit.json').write_text(json.dumps(findings, indent=2), encoding='utf-8')


if __name__ == '__main__':
    audit()
