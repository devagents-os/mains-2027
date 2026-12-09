# Brief: re-check questions against sources that arrived after Stage 1B

Working folder `C:\Users\hp\Pictures\mains` (Git Bash on Windows). Read-only everywhere except your own output file.
Never modify `vision-ias/`, `books/`, `ncert/`, `mpsi-mains-papers/` or any existing `research/` file.

## Why
Stage 1B graded which sources **contain** the answer to each question (C1/C2 = covered). Three new local sources were never checked:
- `vision-ias/` – Vision IAS PT/Mains-365 sets. **Dates matter:** the exam was sat on 29-Apr-2026.
  - `2025/` folders and `vision-ias/[ENGLISH] Cyber Security.md` were published **before** the exam (Jul–Aug 2025 or earlier).
  - `2026/` folders were published **after** the exam (Jun–Aug 2026). They can *contain* an answer (useful for 2027), but they can **never be the origin** of a 2026 question.
- `books/Shankar-IAS-Environement/[ENGLISH] Environment - Shankar IAS Academy - Sixth Edition.md` (401 pp, English).
- `ncert/Class 12/Biology/ENGLISH/lebo1 - NN - ….md` (English NCERT Biology 12; Stage 1B only had the Hindi edition `lhbo1`).

Unit IDs for these files are in `research/essence/_work/units-new.tsv` (column `unit`, e.g. `VIS-2025-security`, `VIS-cyber-security`, `SHANKAR`, `lebo1-09`). For older sources use the IDs in `research/stage-1b/_work/units.tsv`.

## Input per question
`research/essence/_work/data.json` → key `q` → question ID. Useful fields: `gist`, `ans` (the official key answer), `acf` (answer-critical facts from Stage 1B; may be empty), `cov` (what Stage 1B already found), `s1.seed`/`s1.imm` (Stage 1 origin leads). The full English stem and options are in `research/stage-1b/_work/wb-P1-A.md`, `wb-P1-B.md` or `wb-P2-A.md` (search for the ID).

## Steps per question
1. If `acf` is empty, write 1–4 answer-critical facts (enough to pick the key answer and reject the others).
2. Search the new sources:
   `python research/_tools/search.py -m 4 -c 2 [-a] -r vision-ias -r books/Shankar-IAS-Environement -r "ncert/Class 12/Biology/ENGLISH" TOKEN ...`
   (Without `-r` it searches ncert/, books/, research/_library/ and vision-ias/ together.) Try 2–4 phrasings, English first; Vision IAS Hindi files only if English fails.
3. **Read** the surrounding text (Read with offset/limit) before grading. A search hit alone is never C1/C2. Some Vision IAS pages say "No extractable text" – skip those.
4. Grade each new unit that has something: **C1** contains the question or the exact passage it paraphrases; **C2** contains all the ACF; **C3** partial. Omit C0.
5. Also judge **lift**: does the new source's wording look like where the examiner took the question from? `lift="verbatim"` (stem or key sentence nearly word-for-word), `"close"` (same specific framing/example), `"topic"` (only the topic). Only a pre-exam file (2025 folders, Cyber Security) can be an origin; for 2026 files still record lift, it shows the topic is a standing coaching theme.
6. If you think the key answer is wrong, say so in `note` with the evidence.

## Output
Write ONLY `research/essence/_work/cov-new-<slice>.py`, appending each question as you finish it:

```python
ADD = {}
ADD["P2-Q008"] = [dict(unit="VIS-2025-security", g="C2", lift="close",
    loc="vision-ias/GS-paper-3/internal-security/2025/ENGLISH/[ENGLISH] Security.md · PDF page 23 · 'Information warfare' box",
    snip="verbatim <=25 words copied from the file")]
NOTE = {}
NOTE["P2-Q008"] = "one line: what was searched, what was found; if nothing, what kind of source would still be needed"
ACF = {}   # only for questions whose data.json acf is empty
ACF["P2-Q008"] = ["fact 1", "fact 2"]
```
Rules: `snip` verbatim from the file, ≤25 words. `loc` = repo-relative path + `PDF page N` (nearest `## PDF page N` heading above the hit). Every question in your slice gets a `NOTE`, even when `ADD` is empty. Valid Python: check with `python -X utf8 -c "exec(open(r'<file>',encoding='utf-8').read())"`.

## Final message (short)
Questions done; which ones gained a C1/C2 from a new source (ID → unit, grade, lift); any `verbatim`/`close` lifts from pre-exam files; any disputed keys.
