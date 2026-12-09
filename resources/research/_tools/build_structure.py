# -*- coding: utf-8 -*-
"""Phase 1: build folder tree, questions.md (verbatim), question-register.md, syllabus-map.md.
Reads the papers read-only. Run: python research/_tools/build_structure.py"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from qmap import FOLDERS, Q

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RES = os.path.join(ROOT, "research")
PAPERS = {1: "mpsi-mains-papers/mpsi-mains-1.md", 2: "mpsi-mains-papers/mpsi-mains-2.md"}

def qid(p, n):
    return "P%d-Q%03d" % (p, n)

def parse(p):
    text = open(os.path.join(ROOT, PAPERS[p]), encoding="utf-8").read()
    parts = re.split(r"(?m)^### Q(\d+)\s*$", text)
    out = {}
    for i in range(1, len(parts), 2):
        n = int(parts[i])
        body = parts[i + 1]
        body = re.split(r"(?m)^## Section", body)[0]
        body = re.sub(r"(?m)^---\s*$", "", body).strip()
        out[n] = body
    return out

def main():
    blocks = {p: parse(p) for p in (1, 2)}
    for p in (1, 2):
        assert sorted(blocks[p]) == list(range(1, 101)), "paper %d parse" % p
    byfolder = {k: [] for k in FOLDERS}
    for (p, n), (f, lvl, gist) in sorted(Q.items()):
        byfolder[f].append((p, n))
    assert sum(len(v) for v in byfolder.values()) == 200

    for k, (path, label) in FOLDERS.items():
        d = os.path.join(RES, path)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "questions.md"), "w", encoding="utf-8") as fh:
            fh.write("# Questions - %s\n\n" % label)
            fh.write("Copied verbatim from `%s`. " % " / ".join(sorted({PAPERS[p] for p, _ in byfolder[k]}) or ["(none)"]))
            fh.write("The source files are candidate response sheets: an answer line is printed only where the file has one; "
                     "otherwise the key is not in the file (see `fingerprints.md` for the answer derived from the source).\n\n")
            if not byfolder[k]:
                fh.write("**No question in the 29-Apr-2026 papers maps to this syllabus item.**\n")
            for p, n in byfolder[k]:
                fh.write("## %s\n\n%s\n\n---\n\n" % (qid(p, n), blocks[p][n]))

    ov = os.path.join(RES, "_overview")
    os.makedirs(ov, exist_ok=True)
    for sub in ("_tools", "_library"):
        os.makedirs(os.path.join(RES, sub), exist_ok=True)

    with open(os.path.join(ov, "syllabus-map.md"), "w", encoding="utf-8") as fh:
        fh.write("# Syllabus map\n\nSyllabus item -> folder -> question IDs. 200 questions (100 per paper, 50 per part).\n\n")
        fh.write("Split: `01-indian-history` held 31 questions, so it is split into `ancient` / `medieval` / `modern`.\n\n")
        fh.write("| Syllabus item | Folder | Count | Question IDs |\n|---|---|---|---|\n")
        for k, (path, label) in FOLDERS.items():
            ids = ", ".join(qid(p, n) for p, n in byfolder[k]) or "-"
            fh.write("| %s | `%s` | %d | %s |\n" % (label, path, len(byfolder[k]), ids))
        fh.write("\n## Cross-references (question spans two items)\n\n"
                 "- P1-Q002, P1-Q015 (poverty) sit in P1-A (v); they also fit P1-B (vii) poverty and hunger, which has no question of its own.\n"
                 "- P1-Q027, P1-Q049 (sex ratio, MMR) sit in P1-A (iv) demography; also fit (v) population issues.\n"
                 "- P1-Q033 (Jains) sits in (iii) diversity; also fits (iv) demography.\n"
                 "- P2-Q038 (COP28) sits in P2-A (vii) energy; also fits (iv) environment.\n"
                 "- P2-Q044 (NavIC) and P2-Q017 (GPS) sit in (vi); also fit (iii) space.\n"
                 "- P2-Q027 (online radicalisation) sits in (x); also fits (xi) and (xii).\n"
                 "- P2-Q098 (max product) sits in P2-B (i); also fits (vi) reasoning.\n")

    print("folders:", len(FOLDERS), "questions:", sum(len(v) for v in byfolder.values()))
    for k, v in byfolder.items():
        print(k, len(v))

if __name__ == "__main__":
    main()
