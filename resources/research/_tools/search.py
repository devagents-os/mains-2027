# -*- coding: utf-8 -*-
"""Local source search (NCERT library + research/_library).

Usage:
  python research/_tools/search.py [-r ROOT ...] [-c N] [-m MAX] [-a] TOKEN [TOKEN ...]

  TOKEN   plain text (Hindi or English) or, with -x, a regular expression.
  -a      require ALL tokens within the context window (default: any token).
  -c N    context lines before/after (default 2).
  -m MAX  max hits printed per file (default 3).
  -r ROOT search root(s); default = ncert/, books/ and research/_library/ (only .md and .txt files).
  -x      treat tokens as regular expressions.

Normalisation before matching (both query and text): Unicode NFC -> strip nukta (U+093C),
chandrabindu->anusvara, Devanagari digits -> ASCII digits, zero-width joiners removed, lower-case,
runs of whitespace collapsed. Output: file, nearest heading above the hit (markdown '#' line),
page number (count of form-feeds for pdftotext .txt files), and the surrounding lines.
"""
import argparse, os, re, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
# Stage 1B: books/ (Laxmikanth etc.) added; research/_library/ already covers new downloads.
# Essence stage: vision-ias/ added (2025-26 Vision IAS sets; '## PDF page N' headings give the page).
DEFAULT_ROOTS = [os.path.join(ROOT, "ncert"), os.path.join(ROOT, "books"), os.path.join(ROOT, "research", "_library"),
                 os.path.join(ROOT, "vision-ias")]
SKIP_DIRS = ("_scripts", "__pycache__")
DIG = {ord(c): str(i) for i, c in enumerate("०१२३४५६७८९")}
# precomposed nukta letters -> base letters
NUKTA = {0x0958: "क", 0x0959: "ख", 0x095A: "ग", 0x095B: "ज", 0x095C: "ड", 0x095D: "ढ", 0x095E: "फ", 0x095F: "य"}

def norm(s):
    s = unicodedata.normalize("NFC", s)
    s = s.translate(NUKTA).translate(DIG)
    s = s.replace("़", "").replace("ँ", "ं").replace("‍", "").replace("‌", "")
    s = s.replace(" ", " ")
    # PDF-conversion artifacts: duplicated matras/halant/anusvara (हैैं, सर््व) collapse to one
    s = re.sub(r"([ऀ-ःऺ-ॏ॑-ॗॢॣ])\1+", r"\1", s)
    # drop stray halant before a vowel sign / space, and the dotted-circle placeholder
    s = s.replace("◌", "")
    return re.sub(r"[ \t]+", " ", s.lower())

def files(roots):
    for r in roots:
        for d, ds, fs in os.walk(r):
            ds[:] = [x for x in ds if x not in SKIP_DIRS]
            for f in fs:
                if f in ("INDEX.md", "CONVERSION-NOTES.md"):
                    continue
                if f.lower().endswith((".md", ".txt")):
                    yield os.path.join(d, f)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tokens", nargs="+")
    ap.add_argument("-r", action="append")
    ap.add_argument("-c", type=int, default=2)
    ap.add_argument("-m", type=int, default=3)
    ap.add_argument("-a", action="store_true")
    ap.add_argument("-x", action="store_true")
    a = ap.parse_args()
    pats = [re.compile(norm(t) if a.x else re.escape(norm(t))) for t in a.tokens]
    nfiles = nhits = 0
    for fp in files(a.r or DEFAULT_ROOTS):
        try:
            raw = open(fp, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        lines = raw.split("\n")
        nl = [norm(x) for x in lines]
        shown = 0
        page = 1
        heading = ""
        for i, ln in enumerate(nl):
            page += lines[i].count("\f")
            mp = re.match(r"\s*#+\s*\**\s*PDF page (\d+)", lines[i])
            if mp:
                page = int(mp.group(1))
            if lines[i].lstrip().startswith("#"):
                heading = lines[i].strip()
            if not any(p.search(ln) for p in pats):
                continue
            lo, hi = max(0, i - a.c), min(len(lines), i + a.c + 1)
            win = " ".join(nl[lo:hi])
            if a.a and not all(p.search(win) for p in pats):
                continue
            if shown == 0:
                nfiles += 1
            shown += 1
            nhits += 1
            if shown > a.m:
                continue
            rel = os.path.relpath(fp, ROOT).replace("\\", "/")
            print("--- %s | line %d | page %d | %s" % (rel, i + 1, page, heading[:80]))
            for j in range(lo, hi):
                print(("  > " if j == i else "    ") + lines[j].replace("\f", "").rstrip()[:220])
    print("== %d hit(s) in %d file(s)" % (nhits, nfiles))

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
