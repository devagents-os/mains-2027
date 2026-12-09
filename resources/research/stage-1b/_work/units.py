# -*- coding: utf-8 -*-
"""Registry of source units (chapters) with page counts -> _work/units.tsv.
NCERT/Laxmikanth/new _library: pages = number of '## PDF page' headings. COI: Part page ranges from coi.txt form-feeds."""
import os, re, glob
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
rows = []
def pages(fp):
    return len(re.findall(r"(?m)^#+\s*\**\s*PDF page \d+", open(fp, encoding="utf-8", errors="replace").read()))
for fp in sorted(glob.glob(os.path.join(ROOT, "ncert", "Class *", "*", "*.md"))):
    b = os.path.basename(fp)
    m = re.match(r"([a-z]+\d)\s*-\s*(\w+)\s*-\s*(.+)\.md$", b)
    if not m: continue
    code, ch, title = m.groups()
    rel = os.path.relpath(fp, ROOT).replace("\\", "/")
    lang = "English" if "(English)" in rel or code[1] == "e" else "Hindi"
    rows.append(("%s-%s" % (code, ch), code, title, rel, pages(fp), lang))
for fp in sorted(glob.glob(os.path.join(ROOT, "books", "Laxmikanth Indian Polity", "*.md"))):
    b = os.path.basename(fp)
    m = re.match(r"(\d{3}) - (.+)\.md$", b)
    if not m: continue
    n, title = m.groups()
    mm = re.match(r"(\d+) ", title); ma = re.match(r"Appendix ([IVX]+)", title)
    uid = "LXK-%02d" % int(mm.group(1)) if mm else ("LXK-App%s" % ma.group(1) if ma else "LXK-x%s" % n)
    rows.append((uid, "LXK", title, os.path.relpath(fp, ROOT).replace("\\", "/"), pages(fp), "English"))
COI = "research/_library/govt-of-india/constitution-of-india/2024-05-01/english/all/coi.md"
parts = [("I", 33, 34), ("II", 35, 36), ("III", 37, 51), ("IV", 52, 56), ("V", 57, 100), ("VI", 101, 141), ("VII", 142, 142),
         ("VIII", 143, 149), ("IX", 150, 157), ("IXA", 158, 167), ("IXB", 168, 173), ("X", 174, 175), ("XI", 176, 182), ("XII", 183, 201),
         ("XIII", 202, 203), ("XIV", 204, 216), ("XV", 217, 219), ("XVI", 220, 233), ("XVII", 234, 238), ("XVIII", 239, 249),
         ("XIX", 250, 258), ("XX", 259, 260), ("XXI", 261, 282), ("XXII", 283, 293), ("Sch2-4", 294, 306), ("Sch5-6", 307, 340),
         ("Sch7", 341, 355), ("Sch8-12", 356, 402)]
for p, a, b in parts:
    rows.append(("COI-" + p, "COI", "Constitution Part/Schedule %s (pocket diglot PDF p.%d-%d)" % (p, a, b), COI, b - a + 1, "English"))
for fp in sorted(glob.glob(os.path.join(ROOT, "research", "_library", "**", "*.md"), recursive=True)):
    if "constitution-of-india" in fp or os.path.basename(fp).startswith("_"): continue
    rel = os.path.relpath(fp, ROOT).replace("\\", "/")
    n = pages(fp)
    rows.append(("LIB-" + os.path.splitext(os.path.basename(fp))[0], "LIB", rel.split("/")[3] if rel.count("/") > 3 else rel, rel, n, "English"))
with open(os.path.join(os.path.dirname(__file__), "units.tsv"), "w", encoding="utf-8") as fh:
    fh.write("unit\tbook\ttitle\tpath\tpages\tlang\n")
    for r in rows: fh.write("\t".join(map(str, r)) + "\n")
print(len(rows), "units")
