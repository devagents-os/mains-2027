# -*- coding: utf-8 -*-
"""Generate fingerprints.md + topic-profile.md per folder, question-register.md and source-ledger.md
from qmap.py + findings.py.  Run: python research/_tools/build_reports.py
Hand-written parts of topic profiles live in profiles.py (optional)."""
import os, sys, collections
sys.path.insert(0, os.path.dirname(__file__))
from qmap import FOLDERS, Q
from findings import F
try:
    from profiles import PROFILE
except ImportError:
    PROFILE = {}

RES = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
qid = lambda p, n: "P%d-Q%03d" % (p, n)
C = collections.Counter

def fams(f):
    """return (immediate families, upstream families)"""
    raw = f.get("fam", "")
    parts = [x.strip() for x in raw.split(";")]
    if len(parts) == 2:
        return [parts[0]], [parts[1]]
    return ([parts[0]], [parts[0]]) if parts[0] else ([], [])

def main():
    byfolder = collections.defaultdict(list)
    for key in sorted(Q):
        byfolder[Q[key][0]].append(key)

    # ---- per folder -------------------------------------------------------------------------
    folder_stats = {}
    for k, (path, label) in FOLDERS.items():
        d = os.path.join(RES, path)
        keys = byfolder.get(k, [])
        with open(os.path.join(d, "fingerprints.md"), "w", encoding="utf-8") as fh:
            fh.write("# Fingerprints - %s\n\n" % label)
            if not keys:
                fh.write("No question in the 29-Apr-2026 papers maps to this syllabus item, so there is nothing to fingerprint.\n")
            for key in keys:
                _, lvl, gist = Q[key]
                f = F.get(key)
                fh.write("### %s\n- Gist: %s\n- Level: %s\n" % (qid(*key), gist, lvl))
                if not f:
                    fh.write("- Match: PENDING | Evidence: -\n- Status: not yet searched (see `_progress.md`)\n\n")
                    continue
                fh.write("- Match: %s | Evidence: %s\n" % (f["m"], f["e"]))
                if f.get("ans"):
                    fh.write("- Answer (derived; key not in the paper file): %s\n" % f["ans"])
                fh.write("- Immediate source: %s\n" % f.get("imm", "unknown"))
                fh.write("- Upstream seed: %s\n" % f.get("seed", "unknown"))
                fh.write("- Location: %s\n" % f.get("loc", "-"))
                sn = str(f.get("snip", "-")).split()
                fh.write("- Snippet: \"%s\"\n" % (" ".join(sn[:25]) + (" …" if len(sn) > 25 else "")))
                fh.write("- Transformation: %s\n" % f.get("tr", "-"))
                if f.get("leads"):
                    fh.write("- Other leads: %s\n" % f["leads"])
                if f.get("log"):
                    fh.write("- Search log: %s\n" % f["log"])
                fh.write("\n")

        ms = C(F[x]["m"] if x in F else "PENDING" for x in keys)
        ev = C(F[x]["e"] for x in keys if x in F)
        lv = C(Q[x][1] for x in keys)
        fp = [x for x in keys if x in F and F[x]["e"] == "Verified" and F[x]["m"] in ("M1", "M2", "M3")]
        src = C()
        els = C()
        for x in fp:
            imm, up = fams(F[x])
            for s in set(imm + up):
                src[s] += 1
            els[F[x].get("el", "?")] += 1
        done = [x for x in keys if x in F]
        cls = "-"
        if keys and len(done) == len(keys):
            cls = "SOURCE-ANCHORED" if len(fp) * 2 > len(keys) else "OPEN"
        elif keys:
            cls = "UNDECIDED (search incomplete)"
        folder_stats[k] = dict(n=len(keys), ms=ms, ev=ev, lv=lv, fp=len(fp), src=src, els=els, cls=cls, done=len(done))
        pr = PROFILE.get(k, {})
        with open(os.path.join(d, "topic-profile.md"), "w", encoding="utf-8") as fh:
            fh.write("# Topic profile - %s\n\n" % label)
            if not keys:
                fh.write("- **Counts:** 0 questions in the 29-Apr-2026 papers.\n- **Topic class:** `OPEN` - no question, so no source evidence. "
                         "Stage 2/3 must rely on the syllabus wording and the source families that proved productive in neighbouring folders.\n")
                if pr.get("mine"):
                    fh.write("- **What Stage 2 should mine:** %s\n" % pr["mine"])
                continue
            fh.write("- **Counts:** %d questions · %s · searched %d/%d · Verified %d / Probable %d / Hypothesis %d · verified fingerprints (M1-M3): %d\n" % (
                len(keys), " / ".join("%s %d" % (m, ms.get(m, 0)) for m in ("M1", "M2", "M3", "M4", "M0", "PENDING")),
                len(done), len(keys), ev.get("Verified", 0), ev.get("Probable", 0), ev.get("Hypothesis", 0), len(fp)))
            fh.write("- **Level distribution:** %s\n" % " · ".join("%s %d" % (l, lv.get(l, 0)) for l in ("L1", "L2", "L3", "L4", "L5")))
            fh.write("- **Source mix (verified fingerprints, by source family):** %s\n" % (", ".join("%s -> %d" % kv for kv in src.most_common()) or "none yet"))
            fh.write("- **Element-type mix:** %s\n" % (", ".join("%s %d" % kv for kv in els.most_common()) or "none yet"))
            fh.write("- **Topic class:** `%s`%s\n" % (cls, (" - " + pr["why"]) if pr.get("why") else ""))
            fh.write("- **What Stage 2 should mine:** %s\n" % pr.get("mine", "to be written when the folder's search is complete"))
            fh.write("- **Open leads:** %s\n" % pr.get("open", "; ".join(
                "%s: %s" % (qid(*x), F[x]["leads"]) for x in keys if x in F and F[x].get("leads")) or "none"))

    # ---- register -----------------------------------------------------------------------------
    ov = os.path.join(RES, "_overview")
    with open(os.path.join(ov, "question-register.md"), "w", encoding="utf-8") as fh:
        fh.write("# Question register\n\n200 questions (P1 = Paper-1, P2 = Paper-2; papers sat 29-Apr-2026). "
                 "Last three columns come from `_tools/findings.py`; PENDING = not yet searched.\n\n")
        fh.write("| ID | Syllabus item | Folder | Level | Gist | Match | Evidence | Source (short) |\n|---|---|---|---|---|---|---|---|\n")
        for key in sorted(Q):
            k, lvl, gist = Q[key]
            path, label = FOLDERS[k]
            f = F.get(key)
            short = "-"
            if f:
                imm, up = fams(f)
                short = " ; ".join(dict.fromkeys(imm + up)) or "-"
            fh.write("| %s | %s | `%s` | %s | %s | %s | %s | %s |\n" % (
                qid(*key), label.split(" ", 2)[0] + " " + label.split(" ", 2)[1], path.split("/", 2)[-1], lvl, gist,
                f["m"] if f else "PENDING", f["e"] if f else "-", short))

    # ---- ledger -------------------------------------------------------------------------------
    imm_c, up_c = collections.defaultdict(list), collections.defaultdict(list)
    seeds = collections.defaultdict(list)
    els = C()
    part_tot = collections.defaultdict(lambda: C())
    for key, f in sorted(F.items()):
        part = "P%d-%s" % (key[0], "A" if key[1] <= 50 else "B")
        part_tot[part][f["m"] + ("" if f["e"] == "Verified" else "*")] += 1
        if f["e"] != "Verified" or f["m"] not in ("M1", "M2", "M3"):
            continue
        imm, up = fams(f)
        if not f.get("imm", "").lower().startswith(("unknown", "same as upstream")):
            for s in imm:
                imm_c[s].append((key, f["m"]))
        for s in up:
            up_c[s].append((key, f["m"]))
        seeds[f.get("seed", "?").split(" · p.")[0].split(" · chapter-PDF")[0].split(" · printed")[0]].append((key, f["m"]))
        els[f.get("el", "?")] += 1
    nfp = sum(1 for f in F.values() if f["e"] == "Verified" and f["m"] in ("M1", "M2", "M3"))
    with open(os.path.join(ov, "source-ledger.md"), "w", encoding="utf-8") as fh:
        fh.write("# Source ledger\n\n")
        fh.write("**Status: %d of 200 questions searched; %d verified fingerprints (Verified M1-M3).** "
                 "Headline shares and edition findings: section 7-8 at the end.\n\n" % (len(F), nfp))
        fh.write("## 1. Upstream seeds by source family (verified M1-M3)\n\n| Source family | Questions | Count |\n|---|---|---|\n")
        for s, v in sorted(up_c.items(), key=lambda kv: -len(kv[1])):
            fh.write("| %s | %s | %d |\n" % (s, ", ".join("%s (%s)" % (qid(*k), m) for k, m in v), len(v)))
        fh.write("\n## 2. Immediate sources by family (verified M1-M3; only where a printed intermediate was identified)\n\n| Source family | Questions | Count |\n|---|---|---|\n")
        for s, v in sorted(imm_c.items(), key=lambda kv: -len(kv[1])):
            fh.write("| %s | %s | %d |\n" % (s, ", ".join("%s (%s)" % (qid(*k), m) for k, m in v), len(v)))
        fh.write("\n## 3. Master table: specific source (book · edition · class · chapter · section) -> questions\n\n| Source | Questions |\n|---|---|\n")
        for s, v in sorted(seeds.items(), key=lambda kv: -len(kv[1])):
            fh.write("| %s | %s |\n" % (s, ", ".join("%s (%s)" % (qid(*k), m) for k, m in v)))
        fh.write("\n## 4. Totals per paper/part (searched questions; * = not Verified)\n\n| Part | Searched | Breakdown |\n|---|---|---|\n")
        for part in ("P1-A", "P1-B", "P2-A", "P2-B"):
            c = part_tot[part]
            fh.write("| %s | %d / 50 | %s |\n" % (part, sum(c.values()), ", ".join("%s %d" % kv for kv in sorted(c.items()))))
        fh.write("\n## 5. Element-type totals (verified fingerprints)\n\n%s\n" % (", ".join("%s %d" % kv for kv in els.most_common()) or "none"))
        fh.write("\n## 6. Topic classification\n\n| Folder | Questions | Searched | Verified fingerprints | Class |\n|---|---|---|---|---|\n")
        for k, (path, label) in FOLDERS.items():
            st = folder_stats[k]
            fh.write("| `%s` | %d | %d | %d | %s |\n" % (path, st["n"], st["done"], st["fp"], st["cls"] if st["n"] else "OPEN (no question)"))
        extra = os.path.join(os.path.dirname(__file__), "ledger_notes.md")
        if os.path.exists(extra):
            fh.write("\n" + open(extra, encoding="utf-8").read())
    print("searched %d/200, verified fingerprints %d" % (len(F), nfp))

if __name__ == "__main__":
    main()
