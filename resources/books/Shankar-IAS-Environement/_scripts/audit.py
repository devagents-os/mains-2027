"""Check every Markdown body, original hash, page link and file inventory."""
import argparse
import html
import json
from pathlib import Path
import re
from urllib.parse import unquote

import pymupdf
from convert import ROOT, MANIFEST, EMPTY, digest, extracted, save


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--allow-pending',action='store_true')
    args=parser.parse_args()
    manifest=json.loads(MANIFEST.read_text(encoding='utf8'))
    completed=[entry for entry in manifest['files'] if entry['status']=='converted']
    if not args.allow_pending:
        assert len(completed)==len(manifest['files']),'Some PDFs remain unconverted'
    links=0
    empty=[]
    warning_pages=[]
    for entry in completed:
        pdf=ROOT/entry['pdf']
        md=ROOT/entry['markdown']
        assert pdf.parent.name=='legacy'
        assert not (ROOT/entry['original']).exists()
        assert digest(pdf)==entry['source_sha256'],pdf
        assert digest(md)==entry['markdown_sha256'],md
        text=md.read_text(encoding='utf8')
        parts=re.split(r'^## PDF page (\d+)\s*\n',text,flags=re.M)
        numbers=[int(parts[i]) for i in range(1,len(parts),2)]
        assert numbers==list(range(1,entry['page_count']+1)),md
        with pymupdf.open(pdf) as document:
            assert len(document)==entry['page_count']
            for i in range(1,len(parts),2):
                number=int(parts[i])
                section=parts[i+1].strip()
                match=re.match(r'> \*\*📖 ORIGINAL PAGE (\d+) — \[OPEN PDF AT THIS PAGE\]\(([^\n]+)\)\*\*',section)
                assert match and int(match[1])==number,(md,number)
                target,fragment=unquote(match[2]).rsplit('#',1)
                assert fragment==f'page={number}'
                assert (md.parent/target).resolve()==pdf.resolve()
                body=section[match.end():].strip()
                body=re.sub(r'^> \*\*SOURCE TEXT CHECK\*\*[^\n]*\n*','',body).strip()
                # read_text applies universal-newline decoding to standalone
                # carriage returns present in some publisher text spans.
                actual=extracted(document[number-1]).replace('\r','\n')
                assert body==(actual or EMPTY),(md,number,'Source text differs')
                facts=entry['pages'][number-1]
                if not actual:
                    empty.append({'markdown':entry['markdown'],'page':number})
                if facts['replacement_characters'] or facts['private_use_characters'] or facts['unsupported_legacy_fonts']:
                    warning_pages.append({'markdown':entry['markdown'],**facts})
                links+=1
    expected_pdfs={((ROOT/entry['pdf']) if entry['status']=='converted' else (ROOT/entry['original'])).resolve() for entry in manifest['files']}
    assert {path.resolve() for path in ROOT.rglob('*.pdf')}==expected_pdfs
    expected_md={(ROOT/entry['markdown']).resolve() for entry in completed}|{(ROOT/'INDEX.md').resolve()}
    assert {path.resolve() for path in ROOT.rglob('*.md')}==expected_md
    index=(ROOT/'INDEX.md').read_text(encoding='utf8')
    index_links=re.findall(r'^- \[[^\n]+\]\(([^\n]+)\) — ',index,flags=re.M)
    assert len(index_links)==len(completed)
    assert {(ROOT/unquote(link)).resolve() for link in index_links}==expected_md-{(ROOT/'INDEX.md').resolve()}
    downloads=ROOT/'download-report-gs3.json'
    if downloads.exists():
        for item in json.loads(downloads.read_text(encoding='utf8'))['files']:
            if item['status'] in ('downloaded','existing'):
                assert (ROOT/item['path']).exists()
                assert (ROOT/item['markdown_path']).exists()
                assert digest(ROOT/item['path'])==item['sha256']
    assert not list(ROOT.rglob('*.part'))
    report={'pdfs':len(completed),'markdown_files':len(completed),'pages_and_links':links,
            'all_original_hashes_match':True,'all_page_text_and_links_match':True,
            'image_only_or_blank_pages':empty,'pages_with_source_character_warnings':warning_pages}
    save(ROOT/('conversion-sample-audit.json' if args.allow_pending else 'conversion-audit.json'),report)
    print(json.dumps({key:len(value) if isinstance(value,list) else value for key,value in report.items()}))


if __name__=='__main__':
    main()
