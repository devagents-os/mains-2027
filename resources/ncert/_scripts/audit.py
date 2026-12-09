"""Check the complete NCERT output against the download manifest and title reviews."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import unquote

import pymupdf

from convert_class import HERE, ROOT


def audit():
    inventory = json.loads((ROOT / 'manifest.json').read_text(encoding='utf-8'))
    reviewed = json.loads((HERE / 'reviewed_titles.json').read_text(encoding='utf-8'))
    for number in (9, 10, 11, 12):
        extra = json.loads((HERE / f'class{number}_titles_reviewed.json').read_text(encoding='utf-8'))
        for key, value in extra.items():
            reviewed[key] = value if isinstance(value, dict) else {
                'title': value, 'chapter': key.split('-')[-1][5:].zfill(2)
            }

    issues = []
    counts = Counter()
    expected_pdfs = set()
    expected_markdown = set()
    expected_keys = set()
    page_links = 0
    empty_pages = []
    samples = []
    for book in inventory:
        for entry in book.get('pdfs', []):
            original = ROOT / entry['file']
            key = original.stem
            expected_keys.add(key)
            counts[book['class_number']] += 1
            if key not in reviewed:
                issues.append(f'Missing manual title review: {key}')
                continue
            title = reviewed[key]
            clean_title = re.sub(r'[<>:"/\\|?*\x00-\x1f]', '-', title['title']).strip(' .')
            expected_stem = f"{book['code']} - {title['chapter']} - {clean_title}"
            pdf = original.parent / 'legacy' / (expected_stem + '.pdf')
            markdown = original.parent / (expected_stem + '.md')
            expected_pdfs.add(pdf)
            expected_markdown.add(markdown)
            if not pdf.exists() or not markdown.exists():
                issues.append(f'Missing output: {key}')
                continue
            if original.exists():
                issues.append(f'Unmoved original: {key}')
            if ROOT / entry.get('legacy_file', '') != pdf:
                issues.append(f'Incorrect PDF manifest path: {key}')
            if ROOT / entry.get('markdown_file', '') != markdown:
                issues.append(f'Incorrect Markdown manifest path: {key}')
            if entry.get('title') != title['title']:
                issues.append(f'Incorrect manifest title: {key}')
            if hashlib.sha256(pdf.read_bytes()).hexdigest() != entry['sha256']:
                issues.append(f'Original PDF hash mismatch: {key}')
            if pdf.stat().st_size != entry['bytes']:
                issues.append(f'Original PDF size mismatch: {key}')
            raw = markdown.read_bytes()
            if hashlib.sha256(raw).hexdigest() != entry.get('markdown_sha256'):
                issues.append(f'Markdown hash mismatch: {key}')
            text = raw.decode('utf-8').replace('\r\n', '\n')
            if not text.startswith(f"# {title['title']}\n"):
                issues.append(f'Incorrect Markdown heading: {key}')
            sections = re.split(r'^## PDF page (\d+)\s*\n', text, flags=re.MULTILINE)
            with pymupdf.open(pdf) as document:
                numbers = [int(sections[i]) for i in range(1, len(sections), 2)]
                if numbers != list(range(1, len(document) + 1)):
                    issues.append(f'Missing or duplicate page sections: {key}')
                for i in range(1, len(sections), 2):
                    number = int(sections[i])
                    section = sections[i + 1]
                    links = re.findall(r'^> \*\*📖 ORIGINAL PAGE (\d+) — \[OPEN PDF AT THIS PAGE\]\(([^\n]+)\)\*\*$', section, flags=re.MULTILINE)
                    if len(links) != 1:
                        issues.append(f'Missing conspicuous link: {key}, page {number}')
                        continue
                    label, target = links[0]
                    target_path, fragment = unquote(target).rsplit('#', 1)
                    if int(label) != number or fragment != f'page={number}' or (markdown.parent / target_path).resolve() != pdf.resolve():
                        issues.append(f'Incorrect page link: {key}, page {number}')
                    page_links += 1
                    body = section.split(')**', 1)[-1].strip()
                    if not body:
                        issues.append(f'Empty unmarked page: {key}, page {number}')
                    if body.startswith('[No extractable text'):
                        empty_pages.append({'file': entry['markdown_file'], 'page': number})
            if len(samples) < 4 and book['class_number'] not in [s['class'] for s in samples]:
                samples.append({'class': book['class_number'], 'file': entry['markdown_file'], 'text': sections[2][-500:]})

    actual_pdfs = set(ROOT.rglob('*.pdf'))
    actual_markdown = set(p for number in (9, 10, 11, 12) for p in (ROOT / f'Class {number}').rglob('*.md'))
    for label, actual, expected in [('PDF', actual_pdfs, expected_pdfs), ('Markdown', actual_markdown, expected_markdown)]:
        for path in actual ^ expected:
            issues.append(f'{label} inventory mismatch: {path}')
    if set(reviewed) != expected_keys:
        issues.append('Manual title table coverage differs from PDF inventory')
    if dict(counts) != {9: 57, 10: 60, 11: 217, 12: 220}:
        issues.append(f'Unexpected class counts: {dict(counts)}')
    for suffix in ('.part', '.zip', '.png', '.jpg', '.jpeg', '.webp'):
        for path in ROOT.rglob('*' + suffix):
            issues.append(f'Unexpected output artifact: {path}')
    for number in (9, 10, 11, 12):
        path = HERE / f'convert_class_{number}.py'
        if not path.exists():
            issues.append(f'Missing class script: {number}')
    for path in HERE.glob('*.py'):
        compile(path.read_text(encoding='utf-8'), str(path), 'exec')

    report = {
        'pdfs': len(actual_pdfs), 'markdown': len(actual_markdown),
        'manually_reviewed_titles': len(reviewed), 'classes': dict(counts),
        'page_links': page_links, 'pages_without_extractable_text': empty_pages,
        'issues': issues, 'samples': samples,
    }
    (HERE / 'progress-audit.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({key: value for key, value in report.items() if key not in ('samples', 'pages_without_extractable_text')}, ensure_ascii=True))
    print(f'Pages explicitly marked without extractable text: {len(empty_pages)}')
    if issues:
        raise SystemExit(1)


if __name__ == '__main__':
    audit()
