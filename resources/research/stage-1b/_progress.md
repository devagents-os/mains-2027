# Progress log - Stage 1B (collective sources)

```
Phase: 7 - COMPLETE (done checklist below)
Parts done: P1-A, P1-B, P2-A (150/150 graded); P2-B not touched
Result: 127/150 covered (C1/C2) - 97 by local sources, 30 by Phase 4 containers; 23 uncovered (reading-list.md section 4)
Containers checked: ca (Guidely CA Mar 2026 chosen), insec (ARC 5/8 + Testbook Q&A; no single container), scitech (Sanfoundry set),
  p1b (SC Madras Bar Assn 2025), p1a (Wikipedia set), misc (P2-Q022 Testbook descriptive) - notes in _work/containers-<grp>.md
Blockers: Vision IAS internal-security/cyber PDFs return 403 here (P2-Q008/010/027/050 expected there);
  disputed keys P1-Q018, P1-Q065, P1-Q100, P2-Q025, P2-Q036 need the official ESB answer key.
Next action: Stage 1B done. Optional: user downloads the Vision IAS PDFs in a browser into research/_library/, then add an
  ADD block in _work/cov-extra-<new>.py and regenerate; fetch Raja Ram Pal judgment (P1-Q091). Then Stage 2 per stage-2-handoff-v2.md.
```

## Done checklist (goal-1b section 7)
- [x] All 150 in-scope questions have ACF (`acf.md`) and a full row in the coverage matrix (`coverage-matrix/P1-A.md`, `P1-B.md`, `P2-A.md`)
- [x] Every C1/C2 has a location and a snippet of 25 words or fewer, checked by reading:
  - local claims auto-verified against the cited file by `_work/verify.py` (140/140 pass)
  - container PDFs re-checked against their converted text (`research/_library/_container-pdfs/`)
  - web pages were read at grading time by fetch/scrape
- [x] Every uncovered question went through the Phase 4 container search (`containers.md`, five groups plus P2-Q022)
- [x] Every Testbook question is mapped to a collection and original exam, or marked "unidentifiable" with the reason (`testbook-breakdown.md`)
- [x] `reading-list.md` has book-level and chapter-level orderings with cumulative coverage, and the per-part 50/75/90% summary
- [x] No Paper-2 Part B work done; no Stage 1 output rewritten
  - `research/_tools/search.py` was extended as goal-1b instructs (books/ added)
  - new files were only added to `research/_library/`

## How to regenerate
```
python -X utf8 research/stage-1b/_work/assemble.py   # acf, coverage-matrix, hot-chapters, candidates, evidence-updates, handoff-v2, _work/greedy.md
python -X utf8 research/stage-1b/_work/build_rl.py   # reading-list.md (rl_head/rl_tail/rl_pred.md hold the hand-written parts)
python -X utf8 research/stage-1b/_work/verify.py     # snippet check -> _work/verify.md
```
Data: `_work/cov-p*.py` (Phase 2 grades + ACF) · `_work/cov-extra-*.py` (new-library pass, containers; `ADD`/`CONT`/`UPD`) ·
`_work/units.tsv` (705 units, page counts; `_work/units.py`) · `_work/wb-*.md` (question workbooks, `_work/dump.py`).
Note: hand-written numbers in `rl_head.md`/`rl_tail.md` (headline table, per-part plain-language lines) must be updated by hand if grades change.
