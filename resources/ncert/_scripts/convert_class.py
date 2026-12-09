"""Convert manually reviewed titles only. No OCR or original-PDF rewriting.

Usage: py -3 convert_class.py 9 --apply
Without --apply, prints the planned paths only.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import quote
import pymupdf
from font_decode import page_text

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent if (HERE.parent/'manifest.json').exists() else Path(r'C:\Users\hp\Pictures\mains\ncert')

def convert(cls, apply=False, refresh=False, book_codes=None):
    titles=json.loads((HERE/'reviewed_titles.json').read_text(encoding='utf-8'))
    extra=HERE/f'class{cls}_titles_reviewed.json'
    if extra.exists():
        for key,value in json.loads(extra.read_text(encoding='utf-8')).items():
            suffix=key.split('-')[-1][5:]
            titles[key]={'title':value if isinstance(value,str) else value['title'],
                         'chapter':suffix.zfill(2) if isinstance(value,str) else value['chapter'],'reviewed':True,
                         'evidence':'Manually reviewed first/second-page printed headings; special sections explicitly named.'}
    inventory=json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))
    rows=[]
    for book in inventory:
        if book.get('status')!='ok' or book['class_number']!=cls:continue
        if book_codes and book['code'] not in book_codes:continue
        for entry in book['pdfs']:
            old=ROOT/entry['file']
            key=old.stem
            if key not in titles or not titles[key].get('reviewed'):continue
            title=titles[key]
            name=re.sub(r'[<>:"/\\|?*\x00-\x1f]','-',title['title']).strip(' .')
            name=f"{book['code']} - {title['chapter']} - {name}"
            legacy=old.parent/'legacy'/(name+'.pdf')
            markdown=old.parent/(name+'.md')
            source=old if old.exists() else legacy
            if not source.exists():raise ValueError('Missing source '+str(old))
            digest=hashlib.sha256(source.read_bytes()).hexdigest()
            if digest!=entry['sha256']:raise ValueError('Source hash changed '+str(source))
            if apply and not refresh and entry.get('markdown_file') and markdown.exists():
                rows.append({'source':entry['file'],'legacy':str(legacy),'markdown':str(markdown),'already_converted':True})
                continue
            with pymupdf.open(source) as doc:
                parts=[f"# {title['title']}\n",f"Class {cls} · {book['subject']} · {book['language']}\n",
                       '> **SOURCE NOTE:** Searchable extracted text. Diagrams, tables, equations and exact layout remain authoritative in the linked original PDF. Page links use PDF page positions, not printed textbook numbering.\n']
                for number,page in enumerate(doc,1):
                    link=quote('legacy/'+legacy.name,safe='/')+f'#page={number}'
                    parts.extend([f'\n## PDF page {number}\n',
                                  f'> **📖 ORIGINAL PAGE {number} — [OPEN PDF AT THIS PAGE]({link})**\n',
                                  page_text(page).strip() or '[No extractable text on this PDF page. Open the original page above.]', '\n'])
                content='\n'.join(parts)
                count=len(doc)
            # Close the Windows file handle before renaming the original.
            if apply:
                legacy.parent.mkdir(exist_ok=True)
                if old.exists() and legacy.exists():raise ValueError('Both old and legacy paths exist')
                if markdown.exists() and markdown.read_text(encoding='utf-8')!=content and not refresh:
                    raise ValueError('Refusing to overwrite edited Markdown '+str(markdown))
                if refresh and markdown.exists() and entry.get('markdown_sha256'):
                    existing_hash=hashlib.sha256(markdown.read_bytes()).hexdigest()
                    if existing_hash!=entry['markdown_sha256']:
                        raise ValueError('Markdown was edited since conversion '+str(markdown))
                temporary=markdown.with_suffix('.md.part')
                temporary.write_text(content,encoding='utf-8')
                if old.exists():old.rename(legacy)
                temporary.replace(markdown)
                if hashlib.sha256(legacy.read_bytes()).hexdigest()!=digest:raise ValueError('Moved PDF hash mismatch')
                entry['legacy_file']=str(legacy.relative_to(ROOT))
                entry['markdown_file']=str(markdown.relative_to(ROOT))
                entry['title']=title['title']
                entry['markdown_sha256']=hashlib.sha256(markdown.read_bytes()).hexdigest()
            rows.append({'source':entry['file'],'legacy':str(legacy),'markdown':str(markdown),'pages':count})
    if apply:
        temporary=ROOT/'manifest.json.part'
        temporary.write_text(json.dumps(inventory,indent=2,ensure_ascii=False),encoding='utf-8')
        temporary.replace(ROOT/'manifest.json')
        report_path=HERE/f'class-{cls}-converted.json'
        report_rows=rows
        if book_codes and report_path.exists():
            updated={row['source'] for row in rows}
            report_rows=[row for row in json.loads(report_path.read_text(encoding='utf-8')) if row['source'] not in updated]+rows
        report_path.write_text(json.dumps(report_rows,indent=2,ensure_ascii=False),encoding='utf-8')
    print(json.dumps({'class':cls,'reviewed':len(rows),'newly_converted':sum(not r.get('already_converted') for r in rows),'apply':apply}))
    return rows

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('class_number',type=int,choices=[9,10,11,12])
    parser.add_argument('--apply',action='store_true')
    parser.add_argument('--book',action='append',help='Restrict conversion to these book codes')
    parser.add_argument('--refresh',action='store_true',help='Regenerate existing Markdown with the current decoder')
    args=parser.parse_args()
    convert(args.class_number,args.apply,args.refresh,args.book)
