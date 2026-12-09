# NCERT-phase brief (local library only)

Task: for each assigned question, check the LOCAL NCERT library `C:\Users\hp\Pictures\mains\ncert\` (Hindi-medium mostly, converted .md, one file per chapter, `## PDF page N` headings) for the seed of the question. This is protocol step 1 (§6.3 of goal.md). Web work is already done; do NOT search the web and do NOT download anything. Never edit `ncert/`.

Read first:
- the question (Hindi + English) in `C:\Users\hp\Pictures\mains\mpsi-mains-papers\mpsi-mains-1.md` / `-2.md` (`### Q<n>`);
- the existing finding for it in the folder's `fingerprints.md` under `C:\Users\hp\Pictures\mains\research\paper-*\...` (it may already name an NCERT book, often the ENGLISH edition, which must now be confirmed in the local Hindi file);
- `C:\Users\hp\Pictures\mains\research\_overview\ncert-index.md` to find the right books.

Search tool (normalises Hindi; prints file, line, PDF page):
`PYTHONIOENCODING=utf-8 python C:/Users/hp/Pictures/mains/research/_tools/search.py -r "C:/Users/hp/Pictures/mains/ncert/Class 12/History" -c 2 -m 3 "token1" "token2"`
(`-a` = all tokens near each other; `-x` = regex; omit `-r` to search all of ncert plus research/_library). Use distinctive tokens in Hindi AND English (names, numbers, technical terms, Hindi phrases from the question). The Hindi .md has conversion artifacts (doubled matras, split conjuncts): prefer short tokens / word stems, and grep with regex if needed. Open the hit and read the surrounding element (main text, box, table, exercise, activity, caption). Peripheral elements matter.

Grades / evidence as in goal.md §4 (M1 exact · M2 near · M3 concept seed · M4 topic only · M0 none). "Verified" only if you read the local text and quote it.

## Output: a Python file (name given in your task)
```python
# -*- coding: utf-8 -*-
def register(nc):
    nc(1, 23, mode="confirm", m="M2", e="Verified",
       seed="NCERT · भारतीय समाज (Indian Society) · old/rationalised · Class 12 · Hindi · Ch 3 'सामाजिक संस्थाएँ - निरंतरता एवं परिवर्तन' · §3.1 · main-text",
       loc="ncert/Class 12/Sociology/lhsy1 - 03 - सामाजिक संस्थाएँ - निरंतरता एवं परिवर्तन.md line 210 (PDF page 4)",
       snip="<= 25 words quoted from the local Hindi text", el="main-text", fam="NCERT-Sociology-12",
       tr="how the question differs", note="optional")
```
`mode`:
- `confirm` — the existing finding already names this NCERT seed (maybe English edition); you located it in the local Hindi file. Keep the existing grade unless the Hindi text shows otherwise (then set m).
- `upgrade` — NCERT is a better/new seed than the existing finding (e.g. existing is M4/M0/Hypothesis, or a web page that itself copies NCERT). Give full fields.
- `none` — no NCERT seed found; give `note="tokens searched: ...; books checked: ..."` (m/e/seed may be omitted).
Every assigned question must have exactly one `nc(...)` call. Escape inner double quotes. Write the file after every 5 questions (so a crash loses nothing). Check it parses:
`python -c "import importlib.util as u;s=u.spec_from_file_location('m',r'<file>');m=u.module_from_spec(s);s.loader.exec_module(m);m.register(lambda *a,**k:None);print('ok')"`

Return <= 10 lines: counts by mode, which books/chapters supplied 2+ questions, edition/language observations (e.g. a question that matches the English wording but not the Hindi, or the new NCF-2023 edition).
