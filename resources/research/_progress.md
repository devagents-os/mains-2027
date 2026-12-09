# Progress log - Stage 1

```
Phase: 3 - COMPLETE (done checklist passed, see below)
Done folders: all 34 (fingerprints.md + topic-profile.md + questions.md in each)
Current folder: -
Library files added: _library/govt-of-india/constitution-of-india/2024-05-01/english/all/coi.{pdf,txt,md}
                     _library/ncert-old/modern-india-bipan-chandra/pre-2006/english/class-12/bipan.{txt,md}
                     (English NCERT copies downloaded early in session 1 were deleted at the user's request; all findings now cite local ncert/)
Issues / blockers:
  - Vision IAS 'Basics of Cyber Security' PDF: asset no longer available (user checked) -> P2-Q050 stays Probable.
  - Answer keys: paper files carry none; answers in fingerprints.md are derived from the sources. Disputed keys flagged:
    P1-Q018, P1-Q065, P1-Q100, P2-Q025, P2-Q036 (MGNREGA replaced 2025), P2-Q078.
  - Post-exam rule: Testbook ids >= 69f18e00 are copies of this paper, never sources.
Next action: Stage 1 done. Optional follow-ups: (a) buy R.S. Aggarwal + Laxmikanth to pin page numbers for Probable items;
  (b) re-check the 18 Hypothesis / 23 Probable items with those books; then Stage 2 per _overview/stage-2-handoff.md.
```

## Done checklist (§9)
- [x] 200 questions in question-register.md and exactly one questions.md each
- [x] every question has grade, evidence, level in fingerprints.md
- [x] every M0 (7) has a search log
- [x] every Verified M1-M3 fingerprint has a location + snippet (snippets capped at 25 words in reports)
- [x] all 34 topic folders have topic-profile.md with a class (21 SOURCE-ANCHORED, 13 OPEN incl. 4 with no question)
- [x] source-ledger.md, books-required.md, stage-2-handoff.md exist and are generated from the same findings
- [x] no input modified (papers, syllabus, goal.md, ncert/ untouched); outputs .md (tool scripts .py in _tools, originals beside .md in _library)

## How to regenerate
`python research/_tools/build_structure.py` (tree + questions) · `python research/_tools/build_reports.py` (all reports) ·
findings: `_tools/findings.py` + `findings_p1a/p1b/p2a/p2b.py` (web) + `ncert_*.py` (NCERT pass) · NCERT index: `build_ncert_index.py` ·
search: `python research/_tools/search.py -r ncert TOKEN`.
