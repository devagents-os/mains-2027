# Brief for source-hunt sub-agents (Stage 1, MPSI Mains, papers sat 29-Apr-2026)

Mission: for each assigned question, find WHERE the examiner took it from. Record the **immediate source** (closest printed match: a PYQ, question bank, coaching PDF, MCQ site page) and the **upstream seed** (original material: NCERT, official document, standard book). Do not analyse style or strategy; do not write notes.

Inputs (read-only): `C:\Users\hp\Pictures\mains\mpsi-mains-papers\mpsi-mains-1.md` (Paper-1) and `mpsi-mains-2.md` (Paper-2). Questions are `### Q<n>`. Question IDs: `P1-Q001`, `P2-Q057` etc.

## Hard rules
- Write ONLY your own output file (named in your task). Do not edit any other file.
- Do NOT open, index or download anything from `C:\Users\hp\Pictures\mains\ncert\` and do NOT download NCERT textbooks (the user's local library has them; NCERT matching is done later). When you think an NCERT book is the seed, record it as a lead: `leads="NCERT seed to check: Class X <subject> Ch N '<title>' <section>"`.
- You MAY read the already-downloaded texts under `C:\Users\hp\Pictures\mains\research\_library\` (NCERT Sociology 11/12 English, Constitution of India 2024 `coi.txt`, old NCERT Modern India `bipan.txt`).
- Testbook pages whose id starts with `6af5b6` (e.g. `...--6af5b798...`) are post-exam uploads of THIS paper. They are NOT sources. Ignore them.
- Scripted scraping of DuckDuckGo/Bing is blocked; use the search/fetch tools (tinyfish search / fetch_content preferred; WebSearch / WebFetch also OK). Respect blocks; never try to bypass a CAPTCHA.
- Never present an unverified claim as a finding.

## Definitions
Match grade: **M1** exact lift (same question/fact/example, near-identical wording/numbers) · **M2** near lift (numbers changed, reordered, re-translated, format changed) · **M3** concept lift (a specific example/table/box/exercise is clearly the seed but restructured) · **M4** topic-only (topic covered, no specific seed) · **M0** not found after the protocol.
Evidence: **Verified** = you saw the actual source text (fetched page / PDF / search snippet that shows the source's own full sentence or the full question with options) and quote it · **Probable** = strong secondary signal not read in full · **Hypothesis** = inference only.
Depth level is already assigned; do not change it.
Element types: main-text, worked-example, side-box, table, figure/caption/map, exercise, activity, summary/key-points, glossary, back-of-chapter question (use this also for an MCQ on a question-bank/PYQ page).

## Search protocol per question (do all applicable steps; don't stop at the first hit)
1. Exact-phrase search of the distinctive part of the English stem (in quotes); also the options if distinctive.
2. Distinctive tokens (numbers, names, unusual terms), English and Hindi.
3. Translation artifacts: odd Hindi wording may reveal an English source.
4. PYQ check: UPSC, MPPSC, MP ESB, SSC, state PSCs, other exams (Testbook "previously asked in ..." lines are good evidence of a PYQ).
5. Question-bank check: Sanfoundry, IndiaBIX, EduRev, R.S. Aggarwal mirrors, coaching PDFs (Vision IAS, Drishti, etc.).
6. Primary source for facts/schemes/current affairs (PIB, ministry, MEA, RBI...).
Minimum before M0: steps 1, 2, 4, 5 done and listed in `log`. Budget: about 3-5 searches per question; skip quickly when the stem is generic/conceptual and nothing matches.

## Output format (Python file; one `add(...)` call per question, ALL assigned questions must appear)
```python
# -*- coding: utf-8 -*-
# findings from sub-agent <name>
def register(add):
    add(2, 26, m="M1", e="Verified", ans="End-effector velocity to joint velocities",
        imm="<closest printed match: site/book + exam/set name>  | or 'unknown'",
        seed="<upstream original: book · edition · class · chapter · section · element> | or 'same as immediate'",
        el="back-of-chapter question", fam="<short family tag, e.g. QB-Sanfoundry, PYQ-SSC, PYQ-UPSC, QB-RS-Aggarwal, NCERT-Maths-10, CA-official-release, Coaching-VisionIAS, Wikipedia, ->",
        loc="<URL or file path>", snip="<= 25 words quoted from the source>",
        tr="<how the question differs from the source>", leads="<optional>", log="<required for M0/M4: queries run and where>")
```
- `ans` = the correct answer as you derive it from the source (the paper file has no key).
- If immediate and upstream families differ, write `fam="<immediate family> ; <upstream family>"`.
- For maths: if the exact numbers appear in a book/website exercise, that is M1/M2; if only the same problem type, M4. Solve only to confirm.
- Keep strings on one line; escape double quotes inside strings with \" .
- At the end, run `python -c "import importlib.util,sys;s=importlib.util.spec_from_file_location('m',r'<your file>');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);m.register(lambda *a,**k:None);print('ok')"` to check it parses.

Return a short summary (<= 15 lines): counts by grade, the productive source families, and any source that supplied 2+ questions.

## Post-exam rule (added by main session)
Testbook question ids are MongoDB ObjectIds: the first 8 hex digits are a Unix timestamp. Any id >= `69f18e00` (= 29 Apr 2026, the exam date) was created after the exam and can NOT be a source. Decode with `int(id[:8],16)`.
