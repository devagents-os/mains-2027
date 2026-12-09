# -*- coding: utf-8 -*-
"""Essence stage generator.
Inputs (read-only): research/_tools/findings.py + qmap.py (Stage 1), research/stage-1b/_work/cov-*.py, units.tsv,
testbook-breakdown.md (Stage 1B), research/essence/_work/cov-new-*.py (re-check of new sources), units-new.tsv,
overlay.py (hand corrections and classifications made in this stage).
Outputs: research/question-trace.md, research/essence/_work/stats.md, research/essence/_work/data.json
Run: python -X utf8 research/essence/_work/essence.py"""
import os, sys, glob, json, re, collections
W = os.path.dirname(os.path.abspath(__file__))
RES = os.path.abspath(os.path.join(W, "..", ".."))
ROOT = os.path.dirname(RES)
sys.path.insert(0, os.path.join(RES, "_tools"))
sys.path.insert(0, W)
from findings import F
from qmap import FOLDERS, Q
import overlay as OV

S1B = os.path.join(RES, "stage-1b", "_work")

# ---------------- units ----------------
UNITS = {}
def load_units(fp):
    for line in open(fp, encoding="utf-8").read().splitlines()[1:]:
        c = line.split("\t")
        if len(c) > 4:
            UNITS[c[0]] = dict(book=c[1], title=c[2], path=c[3], pages=c[4], lang=c[5])
load_units(os.path.join(S1B, "units.tsv"))
load_units(os.path.join(W, "units-new.tsv"))
RSA_DIR = "books/R.S. Aggarwal Quantitative Aptitude"
for f in os.listdir(os.path.join(ROOT, RSA_DIR)):
    m = re.match(r"\d{3} - (\d{2}) (.+)\.md$", f)
    if m:
        UNITS["RSA-" + m.group(1)] = dict(book="RSA", title="R.S. Aggarwal, Quantitative Aptitude: " + m.group(2).strip(),
                                         path=RSA_DIR + "/" + f, pages="", lang="English")

# ---------------- coverage ----------------
R, CONT, NOTE_NEW, ACF_NEW = {}, {}, {}, {}
for fp in sorted(glob.glob(os.path.join(S1B, "cov-*.py"))):
    if "extra" in os.path.basename(fp):
        continue
    ns = {}; exec(open(fp, encoding="utf-8").read(), ns); R.update(ns["R"])
for fp in sorted(glob.glob(os.path.join(S1B, "cov-extra*.py"))) + sorted(glob.glob(os.path.join(W, "cov-new-*.py"))):
    ns = {}; exec(open(fp, encoding="utf-8").read(), ns)
    new = "cov-new" in fp
    for q, lst in ns.get("ADD", {}).items():
        for c in lst:
            c["new"] = new
        R.setdefault(q, dict(ans="", acf=[], cov=[], note=""))["cov"].extend(lst)
    CONT.update(ns.get("CONT", {}))
    for q, kw in ns.get("UPD", {}).items():
        R.setdefault(q, dict(ans="", acf=[], cov=[], note="")).update(kw)
    NOTE_NEW.update(ns.get("NOTE", {}))
    ACF_NEW.update(ns.get("ACF", {}))
for u, d in CONT.items():
    UNITS.setdefault(u, dict(book=u, title=d.get("title", u), path=d.get("path") or d.get("url", ""),
                             pages=str(d.get("pages", "")), lang="English"))
for q, kw in OV.COV_FIX.items():          # hand corrections to coverage (e.g. drop a wrong grade)
    if q in R:
        R[q]["cov"] = [c for c in R[q]["cov"] if (c["unit"], c["g"]) not in kw.get("drop", [])]

# ---------------- Testbook mapping (Stage 1B) ----------------
TB = {}
txt = open(os.path.join(RES, "stage-1b", "testbook-breakdown.md"), encoding="utf-8").read()
sec = txt.split("## 3. Per-question mapping", 1)[1].split("\n## ", 1)[0]
for line in sec.splitlines():
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    if len(c) == 5 and re.match(r"P\d-Q\d{3}", c[0]):
        TB[c[0]] = dict(kind=c[1], exam=c[2], date=c[3], match=c[4].replace("**", ""))

# ---------------- families ----------------
FAMMAP = [  # (regex on a Stage 1 family tag, canonical family)
    (r"^Constitution-bare-text", "COI"), (r"^NCERT-History-12", "NCERT-HIS12"), (r"^NCERT-Sociology", "NCERT-SOC"),
    (r"^NCERT-(Polity-11|PolSci-11)", "NCERT-POL11"),
    (r"^NCERT-(Biology|Biotechnology|Physics|Science)", "NCERT-SCI"), (r"^NCERT-Economics", "NCERT-ECO"),
    (r"^NCERT-(Maths|Statistics|ComputerScience|Exemplar)", "NCERT-MATH"),
    (r"^(NCERT-old|NIOS|standard-book)", "STD-HISTORY"), (r"^(LS-Rules|RS-Practice)", "PARL-RULES"),
    (r"^Laxmikanth", "LAXMIKANTH"), (r"^(SC-judgment|Admin-law)", "CASELAW"), (r"^(MoPR|Govt-official)", "GOV-REPORT"),
    (r"^MP-tribal", "MP-RESEARCH"), (r"^Census", "OFFICIAL-DATA"), (r"^CA-official", "CA-RELEASE"),
    (r"^(CA-news|Journalism)", "CA-NEWS"), (r"^QB-RS-Aggarwal", "RSA"),
    (r"^(QB-|PYQ-|QA-site|Puzzle)", "MCQ-BANK"), (r"^Coaching", "COACHING"),
    (r"^(Wikipedia|Web-|textbook-|Textbook-|Sociology-textbook|primary-travelogue|Law-blog)", "REFERENCE"),
]
FAMNAME = {
    "COI": "Constitution of India, bare text", "NCERT-HIS12": "NCERT Themes in Indian History I-III (Class 12)",
    "NCERT-SOC": "NCERT Sociology (Class 11-12)", "NCERT-POL11": "NCERT Indian Constitution at Work (Class 11)",
    "NCERT-SCI": "NCERT science (Biology/Biotech 12, Physics 11-12, Science 9)", "NCERT-ECO": "NCERT economics (Class 10-11)",
    "NCERT-MATH": "NCERT maths, statistics, computer science (Class 9-12, Exemplar)",
    "STD-HISTORY": "Old NCERT history (Bipan Chandra, R.S. Sharma), NIOS, standard history books",
    "PARL-RULES": "Lok Sabha Rules / Rajya Sabha Practice & Procedure", "LAXMIKANTH": "Laxmikanth, Indian Polity",
    "CASELAW": "Supreme Court judgments", "GOV-REPORT": "Government reports (MoPR, 2nd ARC, DoPT)",
    "MP-RESEARCH": "MP tribal research (ICMR-NIRTH Jabalpur)", "OFFICIAL-DATA": "Official data (Census, Planning Commission)",
    "CA-RELEASE": "Official current-affairs releases (PIB, MEA, UNFCCC)", "CA-NEWS": "News and explainers",
    "RSA": "R.S. Aggarwal, Quantitative Aptitude", "MCQ-BANK": "MCQ banks and other exams' PYQs (Testbook, Sanfoundry, SSC ...)",
    "COACHING": "Coaching notes (Vision IAS etc.)", "REFERENCE": "Reference works (Wikipedia, textbooks, maths/CS references)",
    "UNTRACED": "No source found",
}
def canon(tag):
    tag = tag.strip()
    for rx, fam in FAMMAP:
        if re.search(rx, tag):
            return fam
    return "UNTRACED"
def families(q, s1):
    tags = [t for t in (s1.get("fam") or "").split(";") if t.strip() and t.strip() not in ("-", "generic")]
    if q in OV.FAM:
        return OV.FAM[q]
    if not tags:
        return ("UNTRACED", "UNTRACED")
    return (canon(tags[-1]), canon(tags[0]))   # (origin family, closest-copy family)

BANKISH = ("MCQ-BANK", "RSA", "COACHING")
EL = {"back-of-chapter question": "bank item", "box-quote": "side-box", "margin-note": "remark/margin note", "-": "n/a"}

def conf(m, e):
    if m in ("M1", "M2") and e == "Verified": return "High"
    if (m == "M3" and e == "Verified") or (m in ("M1", "M2") and e == "Probable"): return "Medium"
    if m == "M0": return "None"
    return "Low"

# ---------------- build per-question records ----------------
D = {}
for (p, n), (fk, lvl, gist) in sorted(Q.items()):
    qid = "P%d-Q%03d" % (p, n)
    s1 = {k: (F.get((p, n), {}).get(k) or "") for k in ("m", "e", "ans", "imm", "seed", "loc", "snip", "tr", "leads", "el", "fam", "log")}
    r = R.get(qid, {})
    o = OV.Q.get(qid, {})
    ofam, cfam = families(qid, s1)
    part = qid[:2] + "-" + ("A" if n <= 50 else "B")
    lvl = o.get("level", lvl)
    m, e = o.get("m", s1["m"]), o.get("e", s1["e"])
    cov = r.get("cov", [])
    cov12 = [c for c in cov if c["g"] in ("C1", "C2")]
    el = o.get("el", s1["el"])
    rec = dict(id=qid, part=part, folder=fk, item=FOLDERS[fk][1], level=lvl, gist=gist, m=m, e=e,
               ans=o.get("ans") or r.get("ans") or s1["ans"], disputed=bool(r.get("disputed") or o.get("disputed")),
               dispute_note=o.get("dispute_note", ""), acf=r.get("acf") or ACF_NEW.get(qid, []),
               origin=o.get("origin") or s1["seed"], origin_fam=ofam, copy=o.get("copy") or s1["imm"], copy_fam=cfam,
               el=EL.get(el, el), tr=s1["tr"], cov=cov, covered=bool(cov12), tb=TB.get(qid),
               note_1b=r.get("note", ""), note_new=NOTE_NEW.get(qid, ""), fix=o.get("fix", ""),
               conf=o.get("conf") or conf(m, e), route=o.get("route", ""), elim=qid in OV.ELIM)
    if not rec["route"]:
        if ofam == "UNTRACED" or m in ("M0",):
            rec["route"] = "untraced"
        elif ofam in ("CA-RELEASE", "CA-NEWS") or (ofam == "CASELAW" and cfam in ("CA-NEWS", "COACHING")):
            rec["route"] = "current affairs"
        elif cfam in BANKISH and m in ("M1", "M2"):
            rec["route"] = "bank copy"
        elif m == "M4":
            rec["route"] = "topic only"
        else:
            rec["route"] = "book reworded"
    D[qid] = rec
json.dump(D, open(os.path.join(W, "data.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---------------- stats ----------------
PARTS = ["P1-A", "P1-B", "P2-A", "P2-B"]
def fp_ok(r):  # verified fingerprint
    return r["m"] in ("M1", "M2", "M3") and r["e"] == "Verified"
S = []
S.append("# Essence stats (generated by essence.py; do not edit)\n")
S.append("Verified fingerprint = Stage 1 match M1-M3 with evidence Verified (after this stage's corrections in overlay.py).\n")
for p in PARTS + ["ALL"]:
    rs = [r for r in D.values() if p == "ALL" or r["part"] == p]
    S.append("\n## %s (%d questions)\n" % (p, len(rs)))
    fam = collections.Counter(r["origin_fam"] for r in rs if fp_ok(r))
    famall = collections.Counter(r["origin_fam"] for r in rs)
    S.append("| Origin family | Verified fingerprints | All leads (any grade) | Questions (verified) |\n|---|---|---|---|")
    for f, _ in famall.most_common():
        qs = ", ".join(r["id"][3:] for r in rs if r["origin_fam"] == f and fp_ok(r))
        S.append("| %s | %d | %d | %s |" % (f, fam.get(f, 0), famall[f], qs))
    S.append("\n| Route | n |\n|---|---|")
    for k, v in collections.Counter(r["route"] for r in rs).most_common():
        S.append("| %s | %d |" % (k, v))
    S.append("\n| Level | n |\n|---|---|")
    for k, v in sorted(collections.Counter(r["level"] for r in rs).items()):
        S.append("| %s | %d |" % (k, v))
    S.append("\n| Source part (element) | n (verified) | n (all) |\n|---|---|---|")
    ea = collections.Counter(r["el"] for r in rs); ev = collections.Counter(r["el"] for r in rs if fp_ok(r))
    for k, v in ea.most_common():
        S.append("| %s | %d | %d |" % (k, ev.get(k, 0), v))
    cv = sum(r["covered"] for r in rs)
    S.append("\nAnswerable by elimination: %d/%d · uncovered: %d, of which answerable by elimination: %d · uncovered ids: %s" % (
        sum(r["elim"] for r in rs), len(rs), sum(1 for r in rs if not r["covered"]),
        sum(1 for r in rs if r["elim"] and not r["covered"]), " ".join(r["id"] for r in rs if not r["covered"])))
    S.append("\nCovered (some source contains the answer, C1/C2): %d/%d. Confidence: %s" %
             (cv, len(rs), dict(collections.Counter(r["conf"] for r in rs))))
    cu = collections.Counter()
    for r in rs:
        for b in {(lambda d, u: u if (not d or d["book"] in ("LIB", "VIS")) else d["book"])(UNITS.get(c["unit"]), c["unit"]) for c in r["cov"] if c["g"] in ("C1", "C2")}:
            cu[b] += 1
    S.append("\nTop containing books (questions with C1/C2): " + ", ".join("%s %d" % kv for kv in cu.most_common(15)))
by_item = collections.defaultdict(list)
for r in D.values():
    by_item[r["folder"]].append(r)
S.append("\n## Per syllabus item\n\n| Item | n | levels | origin families (verified) | covered |\n|---|---|---|---|---|")
for fk, (path, label) in FOLDERS.items():
    rs = by_item.get(fk, [])
    lv = dict(sorted(collections.Counter(r["level"] for r in rs).items()))
    fam = collections.Counter(r["origin_fam"] for r in rs if fp_ok(r))
    S.append("| %s | %d | %s | %s | %d |" % (label, len(rs), lv, dict(fam.most_common()), sum(r["covered"] for r in rs)))
new = [(r["id"], c["unit"], c["g"], c.get("lift", "")) for r in D.values() for c in r["cov"] if c.get("new")]
S.append("\n## New-source grades (this stage)\n")
for x in new:
    S.append("- %s %s %s %s" % x)
open(os.path.join(W, "stats.md"), "w", encoding="utf-8").write("\n".join(S) + "\n")

# ---------------- question-trace.md ----------------
def unit_label(u):
    d = UNITS.get(u)
    return ("%s (`%s`)" % (d["title"], u)) if d else "`%s`" % u
def esc(s):
    return (s or "").replace("|", "/").replace("\n", " ").strip()
L = []
L.append("# Question trace: all 200 questions of MPSI Mains 2025 (papers sat 29-Apr-2026)\n")
L.append("One record per question. It answers two things: why the question existed (its **origin** and the closest **printed copy**), "
         "and where else you could have learned the answer (**contained in**). Read `ESSENCE.md` first for the patterns; this file is the evidence.\n")
L.append("**Generated** by `research/essence/_work/essence.py` from Stage 1 (`_tools/findings*.py`), Stage 1B (`stage-1b/_work/cov-*.py`) and this stage's "
         "re-checks (`essence/_work/cov-new-*.py`) and corrections (`essence/_work/overlay.py`). Do not hand-edit; change the inputs and re-run.\n")
L.append("**Keys**\n")
L.append("- **Depth** L1 basic NCERT/common GK · L2 standard reference-book depth · L3 UPSC-prelims detail · L4 obscure specific (exact figure, sub-clause, peripheral example).")
L.append("- **Match** (origin): M1 exact lift · M2 near lift · M3 concept lift (specific seed, restructured) · M4 topic only · M0 nothing found. **Evidence**: Verified / Probable / Hypothesis.")
L.append("- **Confidence** in the origin: High = Verified M1-M2 · Medium = Verified M3 or Probable M1-M2 · Low = M4 or weaker · None = M0.")
L.append("- **Answerable by elimination**: three options are absurd or absolute, so general sense finds the key without the fact (judgement made in this stage).")
L.append("- **Route**: book reworded · bank copy (the stem exists, near-identical, in a question bank or another exam) · current affairs · topic only · untraced.")
L.append("- **Contained in**: C1 the source carries the question or the passage it paraphrases · C2 it carries every answer-critical fact · (C3 partial sources are only counted). "
         "Pre-exam / post-exam matters only for origin; for 2027 study any containing source is fine.")
L.append("- Paths are relative to `C:\\Users\\hp\\Pictures\\mains`. `PDF page N` = the `## PDF page N` heading in the converted file. Web sources give a URL.\n")
order = collections.OrderedDict()
for fk in FOLDERS:
    order[fk] = sorted(by_item.get(fk, []), key=lambda r: r["id"])
cur_part = None
for fk, rs in order.items():
    part = FOLDERS[fk][1].split(" (")[0]
    if part != cur_part:
        L.append("\n---\n\n# %s\n" % {"P1-A": "Paper 1 Part A: History and Indian Society", "P1-B": "Paper 1 Part B: Constitution, Polity, Governance",
                                       "P2-A": "Paper 2 Part A: Current affairs, S&T, Economy, Environment, Security",
                                       "P2-B": "Paper 2 Part B: Reasoning and Numeracy"}[part])
        cur_part = part
    L.append("\n## %s (%d question%s)\n" % (FOLDERS[fk][1], len(rs), "" if len(rs) == 1 else "s"))
    if not rs:
        L.append("_No 2025 question. Likely sources and 2027 weight: see ESSENCE.md, section 'Every syllabus item'._\n")
    for r in rs:
        L.append("### %s · %s\n" % (r["id"], esc(r["gist"])))
        a = "**Answer:** %s" % esc(r["ans"])
        if r["disputed"]:
            a += " · ⚠ **disputed**" + (": " + esc(r["dispute_note"]) if r["dispute_note"] else " (needs the official ESB key)")
        L.append("- " + a)
        L.append("- **Depth** %s · **Match** %s/%s · **Confidence** %s · **Route** %s · **Source part** %s%s" %
                 (r["level"], r["m"], r["e"], r["conf"], r["route"], r["el"], " · **Answerable by elimination**" if r["elim"] else ""))
        method_note = False
        if r["acf"]:
            L.append("- **Facts needed:** " + "; ".join(esc(x) for x in r["acf"]))
        elif r["part"] == "P2-B" and r["note_new"]:
            L.append("- **Part B check (method / where printed):** " + esc(r["note_new"]))
            method_note = True
        org = esc(r["origin"]) or "not found"
        if org.lower().startswith("same as immediate"):
            org = "the printed item itself (see closest printed copy)" + org[len("same as immediate"):]
        if r["origin_fam"].startswith("NCERT") and ("Hindi" in r["origin"] or "हिंदी" in r["origin"] or re.search(r"[ऀ-ॿ]", r["origin"])):
            eng = []
            for c in sorted(r["cov"], key=lambda c: (c["g"], c["unit"])):
                if c["g"] in ("C1", "C2") and UNITS.get(c["unit"], {}).get("lang") == "English"                         and re.match(r"^(le|ke|ie|je)", c["unit"]) and c["unit"] not in eng:
                    eng.append(c["unit"])
            if eng:
                org = "English edition: %s. (Stage 1 cited the Hindi copy, which carries the same text: %s)" % (
                    "; ".join("%s · %s" % (UNITS[u]["title"], UNITS[u]["path"]) for u in eng), org)
        L.append("- **Original source** (%s): %s" % (FAMNAME.get(r["origin_fam"], r["origin_fam"]), org))
        cp = esc(r["copy"]) or "none found"
        if cp.lower().startswith("same as upstream"):
            cp = "none: the question was taken straight from the original source" + cp[len("same as upstream"):]
        pre = [c for c in r["cov"] if c.get("new") and c.get("lift") in ("verbatim", "close") and "2026" not in c["unit"]]
        for c in pre:
            cp += " · close wording also in pre-exam %s (%s)" % (UNITS.get(c["unit"], {}).get("title", c["unit"]), c["unit"])
        if r["tb"]:
            t = r["tb"]
            cp += " · Testbook: %s, %s (page dated %s, %s)" % (t["kind"], t["exam"], t["date"], t["match"])
        L.append("- **Closest printed copy:** " + cp)
        if r["tr"]:
            L.append("- **How it was changed:** " + esc(r["tr"]))
        c12 = [c for c in r["cov"] if c["g"] in ("C1", "C2")]
        seen = set()
        if c12:
            L.append("- **Contained in:**")
            for c in sorted(c12, key=lambda c: (c["g"], c["unit"])):
                k = (c["unit"], c["g"], c.get("loc", ""))
                if k in seen:
                    continue
                seen.add(k)
                extra = (" · lift: %s" % c["lift"]) if c.get("lift") and c["lift"] != "topic" else ""
                L.append("  - %s %s · %s · “%s”%s" % (c["g"], unit_label(c["unit"]), esc(c.get("loc", "")), esc(c.get("snip", "")), extra))
        else:
            L.append("- **Contained in:** no source found that carries every fact (%d partial)." % sum(1 for c in r["cov"] if c["g"] == "C3"))
        n3 = sum(1 for c in r["cov"] if c["g"] == "C3")
        notes = [x for x in (r["fix"], "" if method_note else r["note_new"]) if x]
        if n3 and c12:
            notes.append("%d further partial source(s) in stage-1b/coverage-matrix." % n3)
        if notes:
            L.append("- **Notes:** " + " ".join(esc(x) for x in notes))
        L.append("")
open(os.path.join(RES, "question-trace.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
print("questions", len(D), "covered", sum(r["covered"] for r in D.values()), "new grades", len(new))
