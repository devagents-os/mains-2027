# -*- coding: utf-8 -*-
"""Check every C1/C2 snippet against the cited source file text.
A snippet passes if >= 60% of its word 3-grams (after search.py normalisation; '...' splits segments) occur in the file.
Web units (WEB-*) are skipped (verified by fetch at grading time). Writes _work/verify.md. Run: python -X utf8 verify.py"""
import os, sys, glob, re
W = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(W, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "research", "_tools"))
from search import norm
U = {}
for fn in ("units.tsv", "units-extra.tsv"):
    fp = os.path.join(W, fn)
    if os.path.exists(fp):
        for i, l in enumerate(open(fp, encoding="utf-8")):
            c = l.rstrip("\n").split("\t")
            if i and len(c) > 3:
                U[c[0]] = c[3]
cache = {}
def text(path):
    if path not in cache:
        fp = os.path.join(ROOT, path)
        t = open(fp, encoding="utf-8", errors="replace").read() if os.path.exists(fp) else ""
        cache[path] = " ".join(re.findall(r"\w+", norm(t)))
    return cache[path]
def grams(s, n=3):
    out = []
    for seg in re.split(r"\.\.\.|…", s):
        w = re.findall(r"\w+", norm(seg))
        out += [" ".join(w[i:i + n]) for i in range(max(0, len(w) - n + 1))] or ([" ".join(w)] if w else [])
    return out
rows = []; bad = 0; tot = 0
for fp in sorted(glob.glob(os.path.join(W, "cov-*.py"))):
    ns = {}
    exec(open(fp, encoding="utf-8").read(), ns)
    items = []
    for q, r in ns.get("R", {}).items():
        items += [(q, c) for c in r.get("cov", [])]
    for q, lst in ns.get("ADD", {}).items():
        items += [(q, c) for c in lst]
    for q, c in items:
        if c.get("g") not in ("C1", "C2") or c["unit"].startswith("WEB-"):
            continue
        tot += 1
        path = U.get(c["unit"])
        if not path:
            m = re.match(r"\s*([^·|]+?\.md)", c.get("loc", ""))
            path = m.group(1).strip() if m else None
        t = text(path) if path else ""
        g = grams(str(c.get("snip", "")))
        hit = sum(1 for x in g if x and (" " + x + " ") in (" " + t + " "))
        ratio = hit / len(g) if g else 0
        ok = bool(t) and ratio >= 0.6
        if not ok:
            bad += 1
            rows.append("| %s | %s | %s | %s | %.2f | %s |" % (os.path.basename(fp), q, c["unit"], path or "?", ratio, str(c.get("snip", ""))[:120]))
with open(os.path.join(W, "verify.md"), "w", encoding="utf-8") as fh:
    fh.write("# Snippet verification\n\n%d C1/C2 local claims checked, %d failed (ratio < 0.6 or file missing).\n\n" % (tot, bad))
    fh.write("| file | Q | unit | path | ratio | snip |\n|---|---|---|---|---|---|\n" + "\n".join(rows) + "\n")
print("checked %d, failed %d" % (tot, bad))
