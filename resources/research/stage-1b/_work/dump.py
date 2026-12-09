# -*- coding: utf-8 -*-
"""Stage 1B workbook: question text + Stage 1 finding for the 150 in-scope questions (read-only use of Stage 1)."""
import os, sys, re
T = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "_tools"))
sys.path.insert(0, T)
from qmap import FOLDERS, Q
from findings import F
from build_structure import parse
OUT = os.path.dirname(__file__)
blocks = {p: parse(p) for p in (1, 2)}
def eng(body):
    lines = [l for l in body.split("\n") if l.strip()]
    stem = []; opts = []
    for l in lines:
        if l.startswith("- "):
            opts.append(l[2:].split(" / ")[0].strip())
        elif not re.search(r"[ऀ-ॿ]", l) and not l.startswith("**"):
            stem.append(l.strip())
    return " ".join(stem), opts
parts = {"P1-A": [(1, n) for n in range(1, 51)], "P1-B": [(1, n) for n in range(51, 101)], "P2-A": [(2, n) for n in range(1, 51)]}
for part, keys in parts.items():
    with open(os.path.join(OUT, "wb-%s.md" % part), "w", encoding="utf-8") as fh:
        for p, n in keys:
            f = F.get((p, n), {}); k, lvl, gist = Q[(p, n)]
            stem, opts = eng(blocks[p][n])
            fh.write("## P%d-Q%03d [%s] %s\n" % (p, n, FOLDERS[k][0].split('/')[-1], gist))
            fh.write("Q: %s\n" % stem)
            for i, o in enumerate(opts): fh.write("  %s) %s\n" % ("abcd"[i], o))
            fh.write("S1: %s/%s | ans: %s\n  seed: %s\n  loc: %s\n  imm: %s\n" % (f.get("m"), f.get("e"), f.get("ans"), f.get("seed"), f.get("loc"), f.get("imm")))
            if f.get("leads"): fh.write("  leads: %s\n" % f["leads"])
            fh.write("\n")
print("ok")
