"""Page-linked Markdown conversion of the two locally supplied textbooks."""
from collections import Counter
import hashlib
import html
import json
from pathlib import Path
import re
from urllib.parse import quote

import pymupdf

ROOT = Path(r'C:\Users\hp\Pictures\mains\books')
BOOKS = {
    'Laxmikanth Indian Polity': 'Indian Polity - M. Laxmikanth - Sixth Edition',
    'R.S. Aggarwal Quantitative Aptitude': 'Quantitative Aptitude - R. S. Aggarwal - 2017',
}

MANUAL_PAGES = {
    ('Laxmikanth Indian Polity', 1):
        'Sixth Edition\nINDIAN POLITY\nFor Civil Services and Other State Examinations\n'
        'M LAXMIKANTH\n6 new chapters\nUpdates in all chapters\nMcGraw Hill Education',
}

# Adobe Symbol's stretchy delimiter pieces have assigned Unicode equivalents.
SYMBOL_PARTS = dict(zip(
    '\uf8eb\uf8ec\uf8ed\uf8f6\uf8f7\uf8f8\uf8ee\uf8ef\uf8f0\uf8f9\uf8fa\uf8fb\uf8f1\uf8f2\uf8f3\uf8fc\uf8fd\uf8fe\uf8f4\uf8e7',
    '⎛⎜⎝⎞⎟⎠⎡⎢⎣⎤⎥⎦⎧⎨⎩⎫⎬⎭⎪⎯'))


def normalize_span(text, font):
    if font in ('Symbol', 'SymbolMT'):
        return text.translate(str.maketrans(SYMBOL_PARTS))
    if font == 'MT-Extra':
        text = re.sub('\uf031\uf034*\uf032\uf034*\uf033', '⏟', text)
        return text.translate(str.maketrans({'\uf051': '∵', '\uf067': '˙', '\uf026': '˙', '\uf04c': '⋯', '\uf03b': '≃'}))
    if font == 'MathB':
        return text.translate(str.maketrans({'\uf08c': '∵', '\uf08b': '∴', '\uf06c': '₹'}))
    if font == 'Wingdings2':
        return text.translate(str.maketrans({'\uf050': '✓', '\uf0fc': '□'}))
    if font == 'Wingdings-Regular':
        return text.replace('\uf0fc', '✓')
    return text


def extract_page(page):
    flags = pymupdf.TEXTFLAGS_DICT & ~pymupdf.TEXT_PRESERVE_IMAGES
    data = page.get_text('dict', flags=flags)
    lines = [line for block in data['blocks'] for line in block.get('lines', [])]
    middle = page.rect.width / 2
    left = [line for line in lines if line['bbox'][2] <= middle]
    right = [line for line in lines if line['bbox'][0] >= middle and line not in left]
    crossing = [line for line in lines if line not in left and line not in right]
    columns = len(left) > 8 and len(right) > 8 and len(crossing) < len(lines) * 0.12
    if columns:
        # Full-width headings precede both columns. Cross-column tables retain rows.
        top = min(min(line['bbox'][1] for line in left), min(line['bbox'][1] for line in right))
        headings = [line for line in crossing if line['bbox'][3] <= top + 10]
        remaining = [line for line in crossing if line not in headings]
        ordered = sorted(headings, key=lambda line: (line['bbox'][1], line['bbox'][0]))
        ordered += sorted(left, key=lambda line: (line['bbox'][1], line['bbox'][0]))
        ordered += sorted(right, key=lambda line: (line['bbox'][1], line['bbox'][0]))
        ordered += sorted(remaining, key=lambda line: (line['bbox'][1], line['bbox'][0]))
    else:
        ordered = sorted(lines, key=lambda line: (line['bbox'][1], line['bbox'][0]))
    output = []
    private = 0
    superscripts = 0
    for line in ordered:
        parts = []
        previous = None
        for span in line['spans']:
            raw = normalize_span(span['text'], span['font'])
            private += sum(0xE000 <= ord(character) <= 0xF8FF for character in raw)
            text = html.escape(raw, quote=False)
            if previous and span['bbox'][0] - previous['bbox'][2] > span['size'] * 0.2:
                parts.append(' ')
            if span['flags'] & 1 and raw.strip():
                text = '<sup>' + text + '</sup>'
                superscripts += 1
            parts.append(text)
            previous = span
        output.append(''.join(parts))
    raw_characters = sum(len(span['text']) for line in lines for span in line['spans'])
    assert len(ordered) == len(lines)
    return '  \n'.join(output), {
        'text_characters': raw_characters, 'two_columns': columns,
        'private_use_characters': private, 'superscript_spans': superscripts,
    }


def sections(document, quantitative):
    boundaries = {1: 'Front Matter'}
    for level, title, page in document.get_toc():
        if quantitative and title.startswith('29 '):
            title, page = '29 Stocks and Shares', 843
        if not quantitative and level == 3 and not title.startswith('Appendix '):
            continue
        if level > (2 if quantitative else 3) or page < 1:
            continue
        title = title.replace('Cistems', 'Cisterns').replace('Compond', 'Compound')
        boundaries[page] = title
    starts = sorted(boundaries)
    return [(start, starts[i + 1] - 1 if i + 1 < len(starts) else len(document), boundaries[start])
            for i, start in enumerate(starts)]


def convert(folder_name, title):
    folder = ROOT / folder_name
    legacy = folder / 'legacy'
    destination = legacy / (title + '.pdf')
    candidates = list(folder.glob('*.pdf'))
    if len(candidates) > 1:
        raise ValueError(f'Multiple input PDFs in {folder}')
    source = candidates[0] if len(candidates) == 1 else destination
    if not source.exists():
        raise ValueError(f'Missing or ambiguous input in {folder}')
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    previous_report = folder / 'conversion-report.json'
    if previous_report.exists():
        previous = json.loads(previous_report.read_text(encoding='utf-8'))
        if digest != previous['source_sha256']:
            raise ValueError(f'Source PDF has changed in {folder}')
        for chapter in previous['chapters']:
            existing = folder / chapter['markdown']
            if existing.exists() and hashlib.sha256(existing.read_bytes()).hexdigest() != chapter['sha256']:
                raise ValueError(f'Markdown has been edited: {existing}')
    report = {'title': title, 'pdf': str(destination), 'source_sha256': digest, 'chapters': [], 'pages': []}
    quantitative = folder_name.startswith('R.S.')
    with pymupdf.open(source) as document:
        report['page_count'] = len(document)
        for ordinal, (start, end, heading) in enumerate(sections(document, quantitative), 1):
            filename = re.sub(r'[<>:"/\\|?*\x00-\x1f]', '-', heading).strip(' .')
            markdown = folder / f'{ordinal:03} - {filename}.md'
            parts = [f'# {heading}', f'{title}\n',
                     '> **Reading note** This searchable transcription retains source-page links. '
                     'Consult the PDF for fractions, diagrams, tables and exact typography. '
                     'Links identify PDF page positions.\n']
            for number in range(start, end + 1):
                text, stats = extract_page(document[number - 1])
                if (folder_name, number) in MANUAL_PAGES:
                    text = MANUAL_PAGES[(folder_name, number)]
                    stats['manually_transcribed'] = True
                stats['page'] = number
                report['pages'].append(stats)
                link = quote('legacy/' + destination.name, safe='/') + f'#page={number}'
                parts += [f'\n## PDF page {number}\n',
                          f'> **📖 ORIGINAL PAGE {number} — [OPEN PDF AT THIS PAGE]({link})**\n',
                          '> **Symbol check needed** This page contains an unresolved font-specific symbol. See the original page.' if stats['private_use_characters'] else '',
                          text.strip() or '[No extractable text. Open the original page above.]']
            content = '\n\n'.join(parts) + '\n'
            temporary = markdown.with_suffix('.md.part')
            temporary.write_text(content, encoding='utf-8')
            temporary.replace(markdown)
            report['chapters'].append({'title': heading, 'start': start, 'end': end,
                                       'markdown': markdown.name,
                                       'sha256': hashlib.sha256(markdown.read_bytes()).hexdigest()})
            print(f'{folder_name}: {ordinal} / pages {start}-{end}', flush=True)
    legacy.mkdir(exist_ok=True)
    if source != destination:
        if destination.exists():
            raise ValueError(f'Destination already exists: {destination}')
        source.rename(destination)
    assert hashlib.sha256(destination.read_bytes()).hexdigest() == digest
    report['summary'] = {
        'chapters_and_sections': len(report['chapters']),
        'pages_without_text': [p['page'] for p in report['pages'] if p['text_characters'] == 0 and not p.get('manually_transcribed')],
        'manually_transcribed_pages': [p['page'] for p in report['pages'] if p.get('manually_transcribed')],
        'pages_with_private_use_symbols': [p['page'] for p in report['pages'] if p['private_use_characters']],
        'two_column_pages': sum(p['two_columns'] for p in report['pages']),
    }
    (folder / 'conversion-report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    contents = [f'# {title}', '', '> **Extraction limits** Mathematical layout and private-use symbols require the linked original PDF.', '']
    contents += [f"- [{chapter['title']}]({quote(chapter['markdown'])}) · PDF pages {chapter['start']}–{chapter['end']}"
                 for chapter in report['chapters']]
    (folder / 'INDEX.md').write_text('\n'.join(contents) + '\n', encoding='utf-8')
    print(json.dumps({key: len(value) if isinstance(value, list) else value for key, value in report['summary'].items()}), flush=True)


if __name__ == '__main__':
    for folder_name, title in BOOKS.items():
        convert(folder_name, title)
