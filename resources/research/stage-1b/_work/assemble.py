# -*- coding: utf-8 -*-
"""Stage 1B assembler: _work/cov-*.py (+ cov-extra*.py) + units.tsv (+ units-extra.tsv)
-> acf.md, coverage-matrix/<part>.md, hot-chapters.md, _work/greedy.md (reading-list tables), _work/stats.json.
Run: python -X utf8 research/stage-1b/_work/assemble.py"""
import os, glob, json, re, collections
W = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(W)
ROOT = os.path.abspath(os.path.join(OUT, "..", ".."))

# ---------- units ----------
U = {}
for fn in ("units.tsv", "units-extra.tsv"):
    fp = os.path.join(W, fn)
    if not os.path.exists(fp):
        continue
    for i, line in enumerate(open(fp, encoding="utf-8")):
        if i == 0 or not line.strip():
            continue
        c = line.rstrip("\n").split("\t")
        U[c[0]] = dict(book=c[1], title=c[2], path=c[3], pages=int(c[4] or 0), lang=c[5], est=(len(c) > 6 and c[6] == "est"))
PAGE_OVERRIDE = {"LIB-bipan": (270, True),  # OCR text without page breaks; printed book ~270 pp (est.)
                 "WEB-testbook-insec-qa-2026": (8, True),  # 4 Q&A pages + 1 topic page; agent wrote 1
                 "WEB-unodc-ml-overview": (3, True)}
def apply_overrides():
    for k, (n, e) in PAGE_OVERRIDE.items():
        if k in U:
            U[k]["pages"], U[k]["est"] = n, e
apply_overrides()

def book_of(u):
    d = U.get(u)
    if not d:
        return u
    if d["book"] == "LIB":
        return u
    return d["book"]

BOOKNAME = {"LXK": "M. Laxmikanth, Indian Polity, 6th ed. (English) - books/Laxmikanth Indian Polity/",
            "COI": "Constitution of India, bare text as on 1 May 2024 (English pocket diglot PDF) - research/_library/govt-of-india/constitution-of-india/"}
for u, d in U.items():
    if u.endswith("-ps") and d["book"] not in BOOKNAME:
        t = re.sub(r"\s*-\s*(Front Matter and Contents|प्रारंभिक पृष्ठ.*)$", "", d["title"])
        BOOKNAME[d["book"]] = "NCERT %s (%s) - %s/" % (t, d["lang"], os.path.dirname(d["path"]))
def bname(b):
    if b in BOOKNAME:
        return BOOKNAME[b]
    if b in U:
        return "%s - %s" % (U[b]["title"], U[b]["path"])
    return b
def uname(u):
    d = U.get(u)
    return ("%s · %s" % (d["title"], d["path"])) if d else u

# ---------- coverage ----------
R = {}
for fp in sorted(glob.glob(os.path.join(W, "cov-*.py"))):
    if "extra" in os.path.basename(fp):
        continue
    ns = {}
    exec(open(fp, encoding="utf-8").read(), ns)
    R.update(ns["R"])
for fp in sorted(glob.glob(os.path.join(W, "cov-extra*.py"))):  # additions: {qid: [cov dicts]} and optional NOTE
    ns = {}
    exec(open(fp, encoding="utf-8").read(), ns)
    for q, lst in ns.get("ADD", {}).items():
        R.setdefault(q, dict(ans="?", acf=[], cov=[], note=""))["cov"].extend(lst)
    for u, d in ns.get("CONT", {}).items():
        if u not in U or not U[u]["pages"]:
            U[u] = dict(book="LIB" if u.startswith("LIB-") else u, title=d.get("title", u),
                        path=d.get("path") or d.get("url", ""), pages=int(d.get("pages") or 1),
                        lang="English", est=bool(d.get("est")), access=d.get("access", ""))
    for q, kw in ns.get("UPD", {}).items():
        R.setdefault(q, dict(ans="?", acf=[], cov=[], note="")).update(kw)

apply_overrides()
PARTS = {"P1-A": ["P1-Q%03d" % n for n in range(1, 51)], "P1-B": ["P1-Q%03d" % n for n in range(51, 101)],
         "P2-A": ["P2-Q%03d" % n for n in range(1, 51)]}
ALLQ = [q for v in PARTS.values() for q in v]
missing = [q for q in ALLQ if q not in R]
GR = {"C1": 1, "C2": 2, "C3": 3}

def best(q):
    """unit -> best grade for question q"""
    out = {}
    for c in R.get(q, {}).get("cov", []):
        g = c.get("g", "C0")
        if g not in GR:
            continue
        if c["unit"] not in out or GR[g] < GR[out[c["unit"]]]:
            out[c["unit"]] = g
    return out

covered_by_unit = collections.defaultdict(set)
partial_by_unit = collections.defaultdict(set)
for q in ALLQ:
    for u, g in best(q).items():
        (covered_by_unit if g in ("C1", "C2") else partial_by_unit)[u].add(q)
covered_by_book = collections.defaultdict(set)
for u, qs in covered_by_unit.items():
    covered_by_book[book_of(u)] |= qs
book_pages = collections.Counter()
book_est = set()
for u, d in U.items():
    b = book_of(u)
    if u.endswith("-ps") or u.startswith("LXK-x"):
        continue
    book_pages[b] += d["pages"]
    if d["est"]:
        book_est.add(b)
cov_any = {q for qs in covered_by_unit.values() for q in qs}

def pg(n, est):
    return "%d%s" % (n, " est." if est else "")

# ---------- acf.md ----------
with open(os.path.join(OUT, "acf.md"), "w", encoding="utf-8") as fh:
    fh.write("# Answer-critical facts (ACF), 150 in-scope questions\n\nAnswer = Stage 1 `fingerprints.md` answer "
             "(derived from the source; the paper files carry no key). **DISPUTED** = Stage 1 or 1B doubts the key.\n\n")
    for part, qs in PARTS.items():
        fh.write("## %s\n\n" % part)
        for q in qs:
            r = R.get(q)
            if not r:
                fh.write("### %s\n- PENDING\n\n" % q)
                continue
            fh.write("### %s%s\n- Answer: %s\n" % (q, " · **DISPUTED**" if r.get("disputed") else "", r.get("ans", "?")))
            for a in r.get("acf", []):
                fh.write("- ACF: %s\n" % a)
            if r.get("note"):
                fh.write("- Note: %s\n" % r["note"])
            fh.write("\n")

# ---------- coverage matrix (one file per part) ----------
os.makedirs(os.path.join(OUT, "coverage-matrix"), exist_ok=True)
for part, qs in PARTS.items():
    units = sorted({u for q in qs for u in best(q)}, key=lambda u: (-len(covered_by_unit[u] & set(qs)), u))
    bks = sorted({book_of(u) for u in units}, key=lambda b: -len(covered_by_book[b] & set(qs)))
    with open(os.path.join(OUT, "coverage-matrix", "%s.md" % part), "w", encoding="utf-8") as fh:
        fh.write("# Coverage matrix - %s\n\nRows = questions; columns = books (cell = chapter unit + grade). "
                 "**C1/C2 upper-case = covered**, c3 lower-case = partial; empty = C0 (not listed sources are C0 in bulk). "
                 "Locations and snippets for every C1/C2 follow the table.\n\n" % part)
        fh.write("| Q | covered? | " + " | ".join("`%s`" % b for b in bks) + " |\n|---|---|" + "---|" * len(bks) + "\n")
        for q in qs:
            bq = best(q)
            cells = []
            for b in bks:
                xs = ["%s %s" % (u.split("-", 1)[-1] if b not in ("LIB",) and not b.startswith(("LIB-", "WEB-")) else "", g if g != "C3" else "c3")
                      for u, g in sorted(bq.items()) if book_of(u) == b]
                cells.append(", ".join(x.strip() for x in xs))
            fh.write("| %s | %s | %s |\n" % (q, "yes" if q in cov_any else "**no**", " | ".join(cells)))
        fh.write("\n## Book key\n\n" + "".join("- `%s`: %s\n" % (b, bname(b)) for b in bks))
        fh.write("\n## Locations (C1/C2)\n\n")
        for q in qs:
            for c in R.get(q, {}).get("cov", []):
                if c.get("g") in ("C1", "C2"):
                    fh.write("- **%s** · %s `%s` · %s · \"%s\"\n" % (q, c["g"], c["unit"], c.get("loc", "-"), " ".join(str(c.get("snip", "")).split()[:25])))

# ---------- hot chapters ----------
hot = []
for u, qs in covered_by_unit.items():
    if len(qs) >= 2:
        n = U.get(u, {}).get("pages", 0) or 1
        hot.append((len(qs) * 100.0 / n, u, qs, n))
hot.sort(key=lambda x: (-x[0], -len(x[2])))
with open(os.path.join(OUT, "hot-chapters.md"), "w", encoding="utf-8") as fh:
    fh.write("# Hot chapters (units covering >= 2 in-scope questions at C1/C2)\n\nSorted by density = covered questions per 100 pages "
             "(PDF pages of that chapter/Part; `est.` = estimate). %d units qualify.\n\n" % len(hot))
    fh.write("| # | Unit | Chapter · file | Pages | Questions (C1/C2) | n | Density /100pp |\n|---|---|---|---|---|---|---|\n")
    for i, (d, u, qs, n) in enumerate(hot, 1):
        fh.write("| %d | `%s` | %s | %s | %s | %d | %.1f |\n" % (i, u, uname(u), pg(n, U.get(u, {}).get("est")), ", ".join(sorted(qs)), len(qs), d))

# ---------- greedy set cover ----------
def greedy(sets, pages, universe, minnew=2):
    left = set(universe)
    steps = []
    while True:
        cand = []
        for s, qs in sets.items():
            new = qs & left
            if len(new) >= minnew:
                cand.append((len(new) * 100.0 / max(pages.get(s, 1), 1), len(new), s, new))
        if not cand:
            break
        cand.sort(key=lambda x: (-x[0], -x[1], x[2]))
        d, n, s, new = cand[0]
        runner = cand[1] if len(cand) > 1 else None
        left -= new
        steps.append((s, new, d, runner))
    return steps, left

U_ALL = set(ALLQ)
upages = {u: U.get(u, {}).get("pages", 1) for u in covered_by_unit}
bsteps, bleft = greedy(covered_by_book, book_pages, U_ALL)
csteps, cleft = greedy(covered_by_unit, upages, U_ALL)

def write_steps(fh, steps, pages, namef, estf, total):
    fh.write("| # | Source | Pages | New questions covered | New | Cum. | Cum. %% of %d | Why it beats the next-best |\n|---|---|---|---|---|---|---|---|\n" % total)
    cum = 0
    cpages = 0
    for i, (s, new, d, runner) in enumerate(steps, 1):
        cum += len(new)
        cpages += pages.get(s, 0)
        why = "%.1f new/100pp" % d
        if runner:
            why += " vs next-best `%s` %.1f new/100pp (%d new)" % (runner[2], runner[0], runner[1])
        fh.write("| %d | `%s` %s | %s | %s | %d | %d | %.1f%% | %s |\n" % (i, s, namef(s), pg(pages.get(s, 0), estf(s)), ", ".join(sorted(new)), len(new), cum, cum * 100.0 / total, why))
    fh.write("\nCumulative pages: %d.\n" % cpages)

with open(os.path.join(W, "greedy.md"), "w", encoding="utf-8") as fh:
    fh.write("## Book-level greedy order\n\n")
    write_steps(fh, bsteps, book_pages, bname, lambda b: b in book_est, len(U_ALL))
    fh.write("\n## Chapter-level greedy order\n\n")
    write_steps(fh, csteps, upages, uname, lambda u: U.get(u, {}).get("est"), len(U_ALL))
    # per-part 50/75/90 (chapter level greedy restricted to part)
    fh.write("\n## Per-part minimum reading (chapter-level greedy within the part)\n\n")
    fh.write("| Part | Covered at all (any source) | 50% reached after | 75% reached after | 90% reached after |\n|---|---|---|---|---|\n")
    for part, qs in PARTS.items():
        st, lf = greedy({u: s & set(qs) for u, s in covered_by_unit.items()}, upages, set(qs), minnew=1)
        tot = len(qs); cum = 0; pp = 0; marks = {}; seq = []
        for s, new, d, r in st:
            cum += len(new); pp += upages.get(s, 0); seq.append(s)
            for t in (50, 75, 90):
                if t not in marks and cum * 100.0 / tot >= t:
                    marks[t] = "%d units, %d pp: %s" % (len(seq), pp, ", ".join("`%s`" % x for x in seq))
        maxc = len(set(qs) & cov_any)
        fh.write("| %s | %d/%d (%.0f%%) | %s | %s | %s |\n" % (part, maxc, tot, maxc * 100.0 / tot,
                 marks.get(50, "not reachable"), marks.get(75, "not reachable"), marks.get(90, "not reachable (max %.0f%%)" % (maxc * 100.0 / tot))))
    # questions covered, but only by units that add < 2 -> not picked by the greedy rule
    picked = set().union(*[n for s, n, d, r in csteps]) if csteps else set()
    single = sorted(cov_any - picked)
    fh.write("\n## Covered, but only by single-question chapters (below the >= 2 rule; cheapest covering unit shown)\n\n")
    fh.write("| Q | Cheapest covering unit | Pages | Other covering units |\n|---|---|---|---|\n")
    for q in single:
        us = sorted([u for u, g in best(q).items() if g in ("C1", "C2")], key=lambda u: U.get(u, {}).get("pages", 999))
        fh.write("| %s | `%s` %s | %s | %s |\n" % (q, us[0], uname(us[0]), pg(U.get(us[0], {}).get("pages", 0), U.get(us[0], {}).get("est")),
                 ", ".join("`%s`" % x for x in us[1:]) or "-"))
    fh.write("\nAdding these %d single-question units takes chapter-level coverage from %d to %d of %d.\n" % (len(single), len(picked), len(cov_any), len(U_ALL)))
    # alternative ordering: max new questions per step (ignores pages)
    fh.write("\n## Alternative: book-level order by absolute new questions (ignores pages)\n\n| # | Book | Pages | New | Cum. | Cum. % |\n|---|---|---|---|---|---|\n")
    left = set(U_ALL); cum = 0; i = 0
    while True:
        c = sorted(((len(qs & left), b) for b, qs in covered_by_book.items() if len(qs & left) >= 2), key=lambda x: (-x[0], x[1]))
        if not c:
            break
        n, b = c[0]; left -= covered_by_book[b]; cum += n; i += 1
        fh.write("| %d | `%s` %s | %s | %d | %d | %.1f%% |\n" % (i, b, bname(b), pg(book_pages.get(b, 0), b in book_est), n, cum, cum * 100.0 / len(U_ALL)))
    fh.write("\n## Not covered by any source (C1/C2)\n\n")
    for q in ALLQ:
        if q not in cov_any:
            r = R.get(q, {})
            fh.write("- %s: %s\n" % (q, r.get("note") or "no C1/C2 found"))

stats = dict(missing=missing, covered=len(cov_any), book_steps=[(s, sorted(n)) for s, n, d, r in bsteps],
             chap_steps=[(s, sorted(n)) for s, n, d, r in csteps], hot=[(u, sorted(q), n) for d, u, q, n in hot[:15]],
             uncovered=sorted(U_ALL - cov_any), top_units=sorted(((u, len(q)) for u, q in covered_by_unit.items()), key=lambda x: -x[1])[:25],
             top_books=sorted(((b, len(q), book_pages.get(b, 0)) for b, q in covered_by_book.items()), key=lambda x: -x[1])[:20])
json.dump(stats, open(os.path.join(W, "stats.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("questions graded %d/150 (missing %d); covered %d; book steps %d; chapter steps %d; hot units %d" % (
    150 - len(missing), len(missing), len(cov_any), len(bsteps), len(csteps), len(hot)))

# ---------- Phase 7: evidence updates + handoff v2 ----------
import sys
sys.path.insert(0, os.path.join(ROOT, "research", "_tools"))
from findings import F as S1
from qmap import FOLDERS, Q as QMAP
def key(q):
    return (int(q[1]), int(q[4:]))
chap_rank = {s: i for i, (s, n, d, r) in enumerate(csteps, 1)}
with open(os.path.join(OUT, "evidence-updates.md"), "w", encoding="utf-8") as fh:
    fh.write("# Evidence updates (Stage 1 -> 1B)\n\nStage 1 files are unchanged; this file records where 1B found better evidence. "
             "'Improved' = Stage 1 was not a Verified M1-M3 fingerprint, and 1B found a source that covers the answer (C1/C2, read and snippet-checked). "
             "This is containment evidence (the answer is in the source), not proof of origin.\n\n")
    fh.write("| Q | Stage 1 | 1B covering source(s) (C1/C2) | What changed |\n|---|---|---|---|\n")
    n_imp = 0
    for q in ALLQ:
        f = S1.get(key(q), {})
        s1 = "%s/%s" % (f.get("m", "?"), f.get("e", "?"))
        cov = [(u, g) for u, g in best(q).items() if g in ("C1", "C2")]
        weak = not (f.get("e") == "Verified" and f.get("m") in ("M1", "M2", "M3"))
        if weak and cov:
            n_imp += 1
            eng = [u for u, g in cov if U.get(u, {}).get("lang") == "English" and not u.startswith(("WEB-",))]
            what = "covered by " + ("English NCERT/Laxmikanth/library text" if eng else "container (web/compilation)")
            fh.write("| %s | %s | %s | %s |\n" % (q, s1, ", ".join("`%s` %s" % x for x in sorted(cov)), what))
    fh.write("\n%d questions improved. Disputed keys (unchanged; need the official ESB key): %s\n" % (
        n_imp, ", ".join(q for q in ALLQ if R.get(q, {}).get("disputed"))))
with open(os.path.join(OUT, "stage-2-handoff-v2.md"), "w", encoding="utf-8") as fh:
    fh.write("# Stage 2 handoff v2 (in-scope parts)\n\nSources per topic folder are taken from the **reading list** (chapter-level greedy order, `reading-list.md`), "
             "not from Stage 1 seeds. Rank = position in the chapter-level reading list (lower = read earlier); "
             "units outside the list still cover the question but were not needed by the greedy cover. "
             "Language: use the English edition where one exists (the setter works from English); Hindi only where no English edition is local.\n\n")
    fh.write("| Folder | Questions | Mine these (rank · unit · questions covered here) | Uncovered here |\n|---|---|---|---|\n")
    byf = collections.defaultdict(list)
    for (p, n), (k, lvl, gist) in QMAP.items():
        q = "P%d-Q%03d" % (p, n)
        if q in U_ALL:
            byf[k].append(q)
    for k, (path, label) in FOLDERS.items():
        qs = sorted(byf.get(k, []))
        if not qs:
            if k.startswith(("1", "2A")):
                fh.write("| `%s` | none | no 2026 question; see reading-list.md section 'Syllabus items with no question' | - |\n" % path)
            continue
        us = collections.defaultdict(set)
        for q in qs:
            for u, g in best(q).items():
                if g in ("C1", "C2"):
                    us[u].add(q)
        ordered = sorted(us.items(), key=lambda kv: (chap_rank.get(kv[0], 999), -len(kv[1])))
        cell = "; ".join("%s `%s` (%s)" % ("#%d" % chap_rank[u] if u in chap_rank else "-", u, ", ".join(sorted(v))) for u, v in ordered) or "none local"
        unc = [q for q in qs if q not in cov_any]
        fh.write("| `%s` | %d | %s | %s |\n" % (path, len(qs), cell, ", ".join(unc) or "-"))
    fh.write("\n**Paper-2 Part B** (out of scope for 1B): maths: question bank + v2 notes from scratch; reasoning: none.\n")
print("phase 7 files written")

# ---------- candidates.md ----------
part_by_book = collections.defaultdict(set)
for u, qs in list(covered_by_unit.items()) + list(partial_by_unit.items()):
    part_by_book[book_of(u)] |= qs
partial_by_book = collections.defaultdict(set)
for u, qs in partial_by_unit.items():
    partial_by_book[book_of(u)] |= qs
SISTERS = {"lhps2": "sister of keps2 (Politics in India since Independence)", "lhps1": "sister of keps2", "kesy2": "sister of kesy1",
           "lesy2": "sister of lesy1", "lehs1": "History 12 set", "lehs2": "History 12 set", "lehs3": "History 12 set",
           "khec1": "sister of kest1 (Indian Economic Development)", "iest1": "Class 9 Social Science (new)", "lebt1": "Biotech 12 (English)",
           "kebt1": "Biotech 11 (English)", "lecs1": "CS 12 (English)", "kecs1": "CS 11 (English)", "lhbo1": "Biology 12 (Hindi only)"}
cand_books = set(covered_by_book) | set(partial_by_book) | set(SISTERS) | {"LXK", "COI"}
with open(os.path.join(OUT, "candidates.md"), "w", encoding="utf-8") as fh:
    fh.write("# Candidate collective sources (Phase 1)\n\nEvery source that could plausibly be collective, with its graded result. Covered = questions at C1/C2 (verified by reading); "
             "partial = C3 only. Unit-level detail: `coverage-matrix/`. Pages = PDF pages (`est.` = estimate).\n\n")
    fh.write("## 1. Graded sources (local and containers)\n\n| Source (book) | Language | Pages | Covered C1/C2 | Partial C3 (not covered) | Notes |\n|---|---|---|---|---|---|\n")
    rows = []
    for b in cand_books:
        cov = covered_by_book.get(b, set()); par = partial_by_book.get(b, set()) - cov
        lang = next((d["lang"] for u, d in U.items() if book_of(u) == b), "English")
        rows.append((-len(cov), -len(par), b, lang, cov, par))
    for _, _, b, lang, cov, par in sorted(rows):
        fh.write("| `%s` %s | %s | %s | %d | %d | %s |\n" % (b, bname(b), lang, pg(book_pages.get(b, U.get(b, {}).get("pages", 0)), b in book_est or U.get(b, {}).get("est")),
                 len(cov), len(par), SISTERS.get(b, "")))
print("candidates.md written")
_t = os.path.join(W, "candidates_tail.md")
if os.path.exists(_t):
    open(os.path.join(OUT, "candidates.md"), "a", encoding="utf-8").write(open(_t, encoding="utf-8").read())
