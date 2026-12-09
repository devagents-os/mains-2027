import unittest
import json
from font_decode import decode_walkman, decode_span, page_text
import pymupdf
from pathlib import Path

ROOT=Path(r'C:\Users\hp\Pictures\mains\ncert')

class FirstTests(unittest.TestCase):
    def test_legacy_title(self):
        self.assertEqual(decode_walkman('okLrfod la[;k,¡'),'वास्तविक संख्याएँ')
    def test_english_and_unicode_untouched(self):
        self.assertEqual(decode_span('Photosynthesis 2x + 3','Bookman'),'Photosynthesis 2x + 3')
        self.assertEqual(decode_span('सत्ता की साझेदारी','Kokila'),'सत्ता की साझेदारी')
        self.assertEqual(decode_span("f'k{kd osQ fy, funsZ'k",'WalkmanChanakyaBoldx901N'),'शिक्षक के लिए निर्देश')
        self.assertEqual(decode_span('Hkkjr HkkSfrd i;kZoj.k','WalkmanChanakyaBoldx902Normal'),'भारत भौतिक पर्यावरण')
        self.assertEqual(decode_span('nks /kzqoh;rk dk var','TT6FAT00'),'दो ध्रुवीयता का अंत')
        self.assertEqual(decode_span('bl vè;k; esa---','KrutiDev500'),'इस अध्याय में...')
    def test_three_real_pdfs(self):
        cases=[('jhmh1-jhmh101.pdf','वास्तविक संख्याएँ'),
               ('jhss4-jhss401.pdf','सत्ता'),('iest1-iest101.pdf','Understanding Social Science')]
        for name,expected in cases:
            manifest=json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))
            entry=next(f for b in manifest for f in b.get('pdfs',[]) if Path(f['file']).name==name)
            path=ROOT/entry.get('legacy_file',entry['file'])
            with self.subTest(name=name),pymupdf.open(path) as doc:
                self.assertIn(expected,page_text(doc[0]))

if __name__=='__main__':unittest.main()
