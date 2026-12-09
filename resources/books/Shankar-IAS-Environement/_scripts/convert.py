"""Convert the collection to page-linked Markdown and move originals to legacy.

Run with Python and PyMuPDF. Existing completed conversions are checked and skipped.
"""
import argparse
from collections import Counter
import hashlib
import html
import json
from pathlib import Path
import re
from urllib.parse import quote

import pymupdf
from font_decode import page_text, is_legacy

ROOT=Path(__file__).resolve().parent.parent
MANIFEST=ROOT/'conversion-manifest.json'
EMPTY='[No extractable text on this PDF page. Open the original page above.]'


def digest(path):
    checksum=hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda:stream.read(1024*1024),b''):
            checksum.update(block)
    return checksum.hexdigest()


def save(path,data):
    temporary=path.with_name(path.name+'.part')
    temporary.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
    temporary.replace(path)


def extracted(page):
    # Keep the established NCERT decoder and reading order.
    text=page_text(page)
    text=re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]','',text).strip()
    return html.escape(text,quote=False)


def plan(path,metadata):
    relative=path.relative_to(ROOT)
    hint=str(relative).upper()
    language='HINDI' if 'HINDI' in hint else 'ENGLISH'
    item=metadata.get(path.name,{})
    if item:
        title=item['title']
        language=item['lang']
    else:
        name=path.stem
        if '.pdf ' in name:
            name=name.split('.pdf ',1)[1]
        name=re.sub(r'^[a-fA-F0-9]{5,}[-_]','',name)
        name=re.sub(r'\[(?:ENGLISH|HINDI)\]','',name,flags=re.I)
        name=re.sub(r'\b(?:english|hindi)\b','',name,flags=re.I)
        title=re.sub(r'[-_\s]+',' ',name).strip().title()
        title=title.replace('Ir Editorials','IR Editorials')
    title=re.sub(r'[<>:"/\\|?*\x00-\x1f]','-',title).strip(' .')
    md=path.parent/f'[{language}] {title}.md'
    pdf=path.parent/'legacy'/path.name
    return {'original':relative.as_posix(),'pdf':pdf.relative_to(ROOT).as_posix(),
            'markdown':md.relative_to(ROOT).as_posix(),'title':title,'language':language,
            'source_sha256':digest(path),'status':'planned'}


def content_for(document,entry):
    pdf=ROOT/entry['pdf']
    link=quote('legacy/'+pdf.name,safe='/')
    parts=[f'# {entry["title"]}',f'{entry["language"]}\n',
           '> **SOURCE NOTE** Searchable extracted text. Diagrams, tables, equations and exact layout '
           'are available in the linked original PDF. Links use PDF page positions. '
           'Some Hindi source text layers contain character errors.\n']
    pages=[]
    for number,page in enumerate(document,1):
        body=extracted(page)
        raw=html.unescape(body)
        unsupported=set()
        data=page.get_text('dict',flags=pymupdf.TEXTFLAGS_DICT & ~pymupdf.TEXT_PRESERVE_IMAGES)
        for block in data['blocks']:
            for line in block.get('lines',[]):
                for span in line['spans']:
                    if ('krutidev' in span['font'].lower() or 'chanakya' in span['font'].lower()) and not is_legacy(span['font']):
                        unsupported.add(span['font'])
        facts={'page':number,'characters':len(raw),'replacement_characters':raw.count('\ufffd'),
               'private_use_characters':sum(0xe000<=ord(c)<=0xf8ff for c in raw),
               'unsupported_legacy_fonts':sorted(unsupported)}
        pages.append(facts)
        parts.extend([f'## PDF page {number}\n',
                      f'> **📖 ORIGINAL PAGE {number} — [OPEN PDF AT THIS PAGE]({link}#page={number})**\n'])
        if facts['replacement_characters'] or facts['private_use_characters'] or unsupported:
            parts.append('> **SOURCE TEXT CHECK** Some source-font characters require checking in the original page.\n')
        parts.extend([body or EMPTY,''])
    return '\n\n'.join(parts)+'\n',pages


def convert(entry,manifest):
    original=ROOT/entry['original']
    pdf=ROOT/entry['pdf']
    markdown=ROOT/entry['markdown']
    source=original if original.exists() else pdf
    if digest(source)!=entry['source_sha256']:
        raise ValueError(f'Source PDF changed: {source}')
    if entry['status']=='converted':
        if digest(markdown)!=entry['markdown_sha256']:
            raise ValueError(f'Markdown was edited: {markdown}')
        return
    if original.exists() and pdf.exists():
        raise ValueError(f'Both original and legacy paths exist: {original}')
    with pymupdf.open(source) as document:
        text,pages=content_for(document,entry)
    if markdown.exists() and markdown.read_text(encoding='utf8')!=text:
        raise ValueError(f'Existing Markdown differs: {markdown}')
    temporary=markdown.with_suffix('.md.part')
    temporary.write_text(text,encoding='utf8')
    pdf.parent.mkdir(exist_ok=True)
    if source!=pdf:
        source.rename(pdf)
    temporary.replace(markdown)
    if digest(pdf)!=entry['source_sha256']:
        raise ValueError(f'Moved PDF hash differs: {pdf}')
    entry.update(status='converted',page_count=len(pages),pages=pages,markdown_sha256=digest(markdown))
    save(MANIFEST,manifest)
    print(json.dumps({'file':entry['markdown'],'pages':len(pages)},ensure_ascii=False),flush=True)


def main():
    global ROOT,MANIFEST
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--only',action='append',help='Convert only these original basenames')
    parser.add_argument('--root',type=Path,help='Collection folder')
    parser.add_argument('--collection',help='Display name for the collection')
    parser.add_argument('--titles',type=Path,help='Reviewed filename-to-title metadata')
    args=parser.parse_args()
    if args.root:
        ROOT=args.root.resolve()
        MANIFEST=ROOT/'conversion-manifest.json'
    manifest=json.loads(MANIFEST.read_text(encoding='utf8')) if MANIFEST.exists() else {'files':[]}
    manifest['collection']=args.collection or manifest.get('collection','Vision IAS')
    metadata={}
    report=ROOT/'download-report-gs3.json'
    if report.exists():
        metadata={entry['location']:entry for entry in json.loads(report.read_text(encoding='utf8'))['files']}
    if args.titles:
        metadata.update(json.loads(args.titles.read_text(encoding='utf8')))
    known={entry['original'] for entry in manifest['files']}
    for path in sorted(ROOT.rglob('*.pdf')):
        if 'legacy' not in path.relative_to(ROOT).parts and path.relative_to(ROOT).as_posix() not in known:
            manifest['files'].append(plan(path,metadata))
    names=[entry['markdown'].casefold() for entry in manifest['files']]
    if len(names)!=len(set(names)):
        raise ValueError('Readable Markdown filenames collide')
    save(MANIFEST,manifest)
    for entry in manifest['files']:
        if not args.only or Path(entry['original']).name in args.only:
            convert(entry,manifest)
    completed=[entry for entry in manifest['files'] if entry['status']=='converted']
    lines=[f'# {manifest["collection"]} Markdown collection','',
           'Each resource has one Markdown file. Every page links to its original PDF in `legacy`.','',
           'Hindi source text can contain character errors. Figures, equations and tables can be checked in the linked PDF.','']
    for entry in completed:
        lines.append(f'- [{entry["title"]} · {entry["language"]} · {entry["page_count"]} pages]({quote(entry["markdown"],safe="/")}) — {Path(entry["markdown"]).parent.as_posix()}')
    (ROOT/'INDEX.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
    if report.exists():
        downloads=json.loads(report.read_text(encoding='utf8'))
        converted={entry['original']:entry for entry in completed}
        for item in downloads['files']:
            original=item.get('original_download_path',item['path']).replace('\\','/')
            if original in converted:
                item.update(original_download_path=original,path=converted[original]['pdf'],
                            markdown_path=converted[original]['markdown'])
        save(report,downloads)
    print(json.dumps({'converted':len(completed),'planned':len(manifest['files']),
                      'pages':sum(entry['page_count'] for entry in completed)}),flush=True)


if __name__=='__main__':
    main()
