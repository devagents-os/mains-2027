# Brief: coverage grading (Stage 1B, Phase 1-2)

Working folder `C:\Users\hp\Pictures\mains` (Git Bash on Windows). Read-only everywhere except your own output file.

## Task
For each question in your slice, decide which **local sources contain the answer**. This is about *containment*, not origin: does reading the source let a candidate answer the question with confidence?

Input: `research/stage-1b/_work/wb-<part>.md`. Each entry has:
- the English stem and options
- the Stage 1 answer (`ans`), seed and location. Use these as a starting lead, not as the only place to look.
- Stage 1 `loc` paths under `research/_library/ncert/...` no longer exist. The same books are now local under `ncert/`.

## Steps per question
1. **ACF.** Write the answer-critical facts: 1-4 short facts needed to pick the correct option *and* reject the others. Use the Stage 1 answer.
   - If you believe the Stage 1 answer is wrong, keep it, set `disputed=True` and explain in `note`.
   - These Stage 1 answers are already flagged as disputed: P1-Q018, P1-Q065, P1-Q100.
2. **Search.** Look for the ACF tokens across all local sources at once:
   `python research/_tools/search.py -m 4 -c 2 [-a] TOKEN ...`
   - Default roots are ncert/, books/ (Laxmikanth Indian Polity 6th ed.) and research/_library/ (Constitution, Bipan Chandra, plus new downloads that may be appearing).
   - Narrow with `-r "ncert/Class 12/History (English)"` and similar.
   - Search **English first**. English editions sit in `ncert/<Class>/<Subject> (English)/`: lehs1-3 History 12, lesy1-2 and kesy1-2 Sociology, keps2 Polity 11, kest1 Statistics 11, iemh1 and iest1 Class 9, kebt/lebt Biotech, kecs/lecs CS. Use Hindi where no English exists, e.g. lhps Pol Sci 12, lhbo Biology 12, physics, Class 10 Social Science, khec1 Indian Economic Development.
   - Also try Laxmikanth for every polity, governance or society question, including its appendices: App VII is UPSC Prelims PYQs and App VIII is practice questions, both possible C1.
3. **Read** the hit's surrounding text with Read (offset and limit), enough to judge it. A search hit alone is never C1 or C2.
4. **Grade** each source unit that has something:
   - **C1:** it contains the question itself or its exact statement set (a PYQ or practice item, or a passage the question paraphrases).
   - **C2:** it contains all the ACF; a careful reader could answer with confidence.
   - **C3:** partial; it helps eliminate options but does not settle the answer.
   - **C0:** anything else, so omit it.

   Record every C1, C2 and C3 you find. Check the obvious book families for each subject, typically 2-6 units per question.

## Unit IDs
Use the IDs from `research/stage-1b/_work/units.tsv`, column `unit`:
- NCERT chapters: `<code>-<chapter>`, e.g. `lehs2-05`, `lesy1-02`, `keps2-07`, `lhps2-01`.
- Laxmikanth chapters: `LXK-22`, `LXK-AppVII`.
- Constitution Parts: `COI-III`, `COI-IXA`, `COI-Sch7`. Map an article to its Part: Arts 12-35 Part III, 36-51 IV, 52-151 V, 152-237 VI, 243-243ZG IX/IXA, 245-263 XI, 352-360 XVIII, 368 XX.
- Library files: `LIB-<filename-without-.md>`, e.g. `LIB-bipan`.

## Output
Write ONLY your file `research/stage-1b/_work/cov-<slice>.py`. Write it incrementally: append each question as you finish it, so the work survives an interruption. Use this format:

```python
R = {}
R["P1-Q001"] = dict(ans="...", disputed=False,
  acf=["Rummindei pillar marks Lumbini, Buddha's birthplace", "Ashoka reduced the bali tax there to one-eighth"],
  cov=[dict(unit="lehs1-02", g="C2", loc="ncert/Class 12/History (English)/lehs1 - 02 - ....md · PDF page 7 · 'Ashoka ...' box", snip="verbatim <=25 words from the text"),
       dict(unit="LIB-bipan", g="C3", loc="...", snip="...")],
  note="")
```

Rules for the entries:
- The `snip` must be verbatim from the file you read, 25 words or fewer.
- The `loc` must give the repo-relative file path plus the PDF page (from the nearest `## PDF page N` heading) or the heading.
- If nothing local covers a question, use `cov=[]` and say in `note` what kind of source would be needed (current affairs, Wikipedia, judgment, coaching book…).
- Python must be valid; use double quotes and escape as needed. Run `python -c "exec(open(r'<file>',encoding='utf-8').read())"` at the end to check it.

## Final message
Keep it short: count of questions done, counts graded C1/C2 by unit (top 10), and the IDs with `cov=[]`.
