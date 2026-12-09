"""Font-scoped legacy Hindi decoding; original PDFs are never modified."""
import json
from pathlib import Path
import re
import unicodedata
from functools import lru_cache

MAPPING = Path(__file__).with_name('walkman905-map.json')
CONSONANTS = 'कखगघङचछजझञटठडढणतथदधनपफबभमयरलळवशषसहक़ख़ग़ज़ड़ढ़फ़य़ऱऩ'

@lru_cache(maxsize=1)
def mapping_pairs():
    return json.loads(MAPPING.read_text(encoding='utf-8'))['pairs']

def decode_walkman(text):
    pairs = mapping_pairs()
    # In the publisher's Walkman font, /kz is the single ध्र conjunct.
    text = text.replace('/kz','ध्र')
    text = re.sub(r' ([kzsSqwWa¡`±ZQ+‚¨®sS©h¢ˇ%•∙·~ÈÊ›õ])', r'\1', text)
    for marker in ('Q', '+'):
        text = re.sub(r'([ZzsSqwa¡`]+)' + re.escape(marker), lambda m: marker+m[1], text)
    text = re.sub(r'([ZzsSqwa¡`]+)ª', r'्र\1', text)
    for before, after in pairs:
        # Ordered table: some replacements intentionally feed later replacements.
        while before in text:
            updated = text.replace(before, after)
            if updated == text:
                break
            text = updated
    text = text.replace('¯', 'f').replace('Ł', 'र्f')
    text = re.sub(r'([fŻ])(['+CONSONANTS+'])', r'\2\1', text)
    text = re.sub(r'([fŻ])((्['+CONSONANTS+'])+)', r'\2\1', text)
    text = text.replace('f', 'ि').replace('Ż', 'िं').replace('±', 'Zं')
    text = re.sub(r'(['+CONSONANTS+'])([ािीुूृेैोौंँ]*)(Z)', r'\3\1\2', text)
    text = re.sub(r'((['+CONSONANTS+']्)+)(Z)', r'\3\1', text)
    text = text.replace('Z', 'र्')
    text = re.sub(r'([ंँ॰])([ािीुूृेैोौ])', r'\2\1', text)
    text = re.sub(r'([ािीुूृेैोौंँ])([ािीुूृेैोौ])', r'\1', text)
    text = re.sub(r'([0-9])ण्', r'\1.', text)
    text = re.sub(r'ण्([0-9])', r'.\1', text)
    return unicodedata.normalize('NFC', text)

def decode_span(text, font):
    if is_legacy(font):
        return decode_walkman(text)
    return text

def is_legacy(font):
    normalized=re.sub(r'[^a-z0-9]','',font.lower())
    if normalized in ('tt6fat00','krutidev500','krutidev500bold'):
        return True
    return 'chanakya' in normalized and any(n in normalized for n in ('905','901','902'))

def page_text(page):
    lines = []
    import pymupdf
    flags=pymupdf.TEXTFLAGS_DICT & ~pymupdf.TEXT_PRESERVE_IMAGES
    for block in page.get_text('dict', sort=True, flags=flags)['blocks']:
        for line in block.get('lines', []):
            spans = line['spans']
            # Join adjacent legacy-font spans before decoding to retain split matras.
            runs = []
            for span in spans:
                legacy = is_legacy(span['font'])
                if runs and runs[-1][0] == legacy:
                    runs[-1][1] += span['text']
                else:
                    runs.append([legacy, span['text']])
            lines.append(''.join(decode_walkman(t) if legacy else t for legacy,t in runs))
        if block.get('lines'):
            lines.append('')
    return '\n'.join(lines)
