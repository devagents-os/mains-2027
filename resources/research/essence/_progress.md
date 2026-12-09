# Progress log - Essence stage

```
Status: COMPLETE (16-Nov-2026)
Outputs: research/ESSENCE.md (hand-written synthesis), research/question-trace.md (generated, all 200 questions)
Re-checks: Vision IAS, Shankar IAS Environment, English NCERT Biology 12 (P1/P2-A uncovered + weakly covered); R.S. Aggarwal + NCERT maths (all P2-B)
Coverage: 176/200 (GS 132/150, P2-B 44/50); 18 GS uncovered (11 answerable by elimination)
Superseded (banner added, not deleted): _overview/question-register.md, books-required.md, source-candidates.md, stage-2-handoff.md;
  stage-1b/reading-list.md (+ _work/rl_head.md), hot-chapters.md, stage-2-handoff-v2.md
Tool change: research/_tools/search.py default roots now include vision-ias/
```

## Regenerate
```
python -X utf8 research/essence/_work/essence.py   # -> research/question-trace.md, essence/_work/stats.md, essence/_work/data.json
```
Inputs: Stage 1 `_tools/findings*.py`, `qmap.py`; Stage 1B `stage-1b/_work/cov-*.py`, `units.tsv`, `testbook-breakdown.md`;
this stage `essence/_work/cov-new-{p1,p2sec,p2sci,p2b}.py` (agent re-checks, brief in `recheck_brief.md`), `units-new.tsv`,
`overlay.py` (hand corrections: levels, families, routes, disputed-key reasons, elimination set, coverage drops).
Snippet check: all 90 new C1/C2 snippets match their cited files (3-gram test, 0 failures).
ESSENCE.md numbers are hand-copied from `essence/_work/stats.md`; update them by hand if inputs change.
