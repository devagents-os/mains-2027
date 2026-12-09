# HANDOFF — MPSI Mains 2027 notes project

Read this first. It describes the project, what is finished, how it was built, the rules, and what is open, so another agent can take over without the old conversation.

---

## 1. The user and the goal

- The user is preparing for **MPSI Mains 2027** (MP ESB Subedar / Sub-Inspector, main exam).
- The exam is all MCQ: **+4 for a correct answer, −1 for a wrong one**, in **Hindi**, with English terms in brackets.
- So **accuracy beats volume.** A wrong fact in the notes costs the user twice (the +4 missed and the −1 lost).
- The syllabus is in `resources/syllabus.md`:
  - **Paper I:** history and Indian society; polity.
  - **Paper II:** current affairs, science and technology, environment, economy, energy, internal security; maths and reasoning.
- The user reads Hindi. Write notes in Hindi, with English only in brackets for key technical terms.
- The user's own instruction for the latest stage: *"From now on I'll read only these [final notes], never v1 or v2 separately."*

---

## 2. Project history (stages)

| Stage | Brief file | What it did | Main outputs |
|---|---|---|---|
| 1 | (brief no longer kept) | Traced every 2025 Mains question to its source book, chapter and page (the "question factory") | `resources/research/` (`ESSENCE.md`, `question-trace.md`, …) |
| 1B | (brief no longer kept) | Found the "collective sources" (reading list) that cover the most questions | `resources/research/` (reading list) |
| 2 | (brief no longer kept) | Wrote v2 notes as an add-on to v1, plus question banks | merged into `final-prep/` |
| 2-clean | (user goal) | Cleaned v2 notes and question banks; 8 subject folders, zipped | `question-bank/`; the v2 notes were merged into `final-prep/` |
| **3 — Final** | (user goal, quoted in §4) | **Merged v1 into v2** to make one set of final study notes | **`final-prep/`** ✅ **COMPLETE** |

The other folders were built in earlier stages or by the user, and this final stage did not use them:
- `resources/books/`, `resources/ncert/`, `resources/vision-ias/` — source material.
- `resources/exam-papers-2025/` — the 2025 papers.

---

## 3. Folder map

```
C:\Users\hp\Pictures\mains\
├── handoff.md                 # this file
├── final-prep\                # ★ FINAL STUDY NOTES — the only notes the user reads
│   ├── 01-itihas\ … 08-ganit\         (59 .md files, plus 1 user PDF)
│   ├── 01-itihas.zip … 08-ganit.zip   (one zip per subject folder)
│   └── _done.txt                      (one line per finished file, plus one line per zip)
├── question-bank\             # practice MCQ banks, 8 subject folders + zips (was question-bank-clean)
├── resources\                 # source material for improving or changing the notes
│   ├── syllabus.md            # official syllabus (was mpsi-mains-syllabus.md)
│   ├── exam-papers-2025\      # the 2025 Mains papers (was mpsi-mains-papers)
│   ├── research\              # examiner analysis: ESSENCE.md, question-trace.md, source library
│   ├── books\                 # Laxmikanth, R.S. Aggarwal, Shankar IAS Environment, … (converted to md)
│   ├── ncert\                 # NCERT Class 9–12 (converted)
│   └── vision-ias\            # Vision IAS GS papers 1–3 (converted)
```

**Old paths.** Paths quoted inside `resources/research/` (e.g. `ncert/…`, `research/…`) were written when these folders sat at the project root; read them relative to `resources/`. The v1 notes (`mains-notes.v1`), the v2 notes (`notes-v2`, `notes-v2-clean`), the raw question bank, old print/PDF builds and the earlier stage briefs no longer exist — the final notes replace them.

File naming:
- **v1 and v2 source files** (no longer kept) carried a number prefix:
  - `11 xx` = Paper 1 Part A (history and society).
  - `12 xx` = Paper 1 Part B (polity).
  - `21 xx` = Paper 2 Part A.
  - A file in v2 had the same name as its v1 match. `_done.txt` still records each source number.
- **Final files** are named `final-<subject>-<topic>.md`.

---

## 4. Final stage — the exact brief (user's words, summarised)

**Inputs (read only these; no subagents, no web, no checking passes):**
- v2: `notes-v2-clean\<subject>\<file>.md` was the base and stayed unchanged.
- v1: `mains-notes.v1\<same filename>.md`.
- Both input folders have since been deleted.

**For each topic:**
1. Start from v2, unchanged.
2. Add every exam-useful fact from v1 that v2 lacks (names, places, rivers, dates, numbers, dimensions, "first/only/largest" facts, quick-reference tables, memory tricks).
   - Put each fact into the matching v2 section, or into a new section if none fits.
   - Mark likely-asked facts with ★, and add the most important ones to the **"सबसे ज़रूरी"** block.
3. Leave out v1 fluff and its MCQ/PYQ sections, but keep any fact from them that v2 lacks.
4. When v1 and v2 disagree, **v2 wins.**
   - Never bring in a v1 fact that v2's corrections table marks wrong.
   - Fix wrong-fact tricks.
5. Remove the "ये नोट्स v1 के साथ पढ़ें" note and every v1/v2 reference.
   - Turn **"v1 में सुधार"** into **"सावधान — आम गलत तथ्य"**, with columns **"आम धारणा | सही तथ्य"**.
   - Label discovery vs excavation dates.

**Output:**
- `final-prep\<subject>\final-<subject>-<topic>.md`, in the same 8 subject folders.
- A v2 file with no v1 match goes in as v2, cleaned.
- **Maths (`08-ganit`) is copied unchanged.**
- Zip each subject folder as `final-prep\<subject>.zip`.
- Log one line per file in `final-prep\_done.txt`.
- No planning docs or reports. Do not modify the inputs.

---

## 5. Status: ✅ ALL DONE

| Folder | Files | Built from |
|---|---|---|
| 01-itihas | 14 (+ `final-itihas-harappa.pdf` made by the user) | 11 01–11 14 |
| 02-samaj | 7 | 11 15–11 19 (11 18 is split into 18.1, 18.2, 18.3) |
| 03-rajvyavastha | 13 | 12 01–12 12; 12 09 is split into 09a (Parliament) and 09b (State Legislature), both built from v1's single 12 09 file |
| 04-samsamayiki | 1 | 21 01 (no v1 match; v2 cleaned) |
| 05-vigyan-takniki | 9 | 21 02–21 09, 21 12 |
| 06-paryavaran-arthvyavastha-urja | 3 | 21 10, 21 11, 21 13 |
| 07-antarik-suraksha | 6 | 21 14–21 19 |
| 08-ganit | 6 | copied unchanged |

`final-prep/_done.txt` has the full source-to-output mapping, for example:
`03-rajvyavastha/final-rajvyavastha-sansad.md — done (from 12 09a)`.

All 8 zips exist and are current. 01-itihas.zip was re-zipped after the late fixes listed in §7.

### Final-file structure (every topic file)
1. `# Title` (with " — v2 पूरक नोट्स" removed).
2. `## सबसे ज़रूरी (अंतिम दोहराव के लिए)` — a numbered ★ list; the v1 additions are appended at its end.
3. `## 0. सावधान — आम गलत तथ्य` — a table with columns `आम धारणा | सही तथ्य`.
4. Numbered `## N.` content sections. v2's sections come first, and new sections from v1 are inserted where they fit. Sections were renumbered in order.
5. `## N. भ्रम वाले जोड़े (Confusion Pairs)` — v2's table plus extra v1 rows.
6. `## याद रखने की ट्रिक्स` — v2's tricks plus v1 tricks, corrected where they taught a wrong fact.

---

## 6. How the files were built (method, for any rebuild or extension)

A helper script, `build.py`, was used. It lived in the session scratchpad, which has since been **cleared**, so rewrite it if you need it. It was about 100 lines of Python and worked from one spec file per topic.

**Spec file format** (`sXXXX.py`, a Python dict):
```python
SRC = r"01-itihas\11 13 Samvidhan_Nirman_MPESB_SI_Mains.md"  # relative to notes-v2-clean
DST = r"01-itihas\final-itihas-samvidhan-nirman.md"          # relative to final-prep
REPLACE = [("exact old text", "new text"), ...]   # error if the old text is not found
TOP = ["fact 1", "fact 2"]   # appended to the सबसे ज़रूरी list, auto-numbered, with ★ added
EDITS = [ dict(mode=..., anchor=..., text=...), ... ]
```

**Edit modes:**
- `after` / `before` — insert after or before the first line that contains the anchor.
- `section_end` — the anchor matches a `## ` heading; insert at the end of that section, before trailing blank lines or `---`.
- `sub_end` — the anchor matches a `### ` heading; the subsection ends at the next `###` or `##`.
- `new_before` — insert a whole new `## ` section, followed by `---`, before the `## ` heading that contains the anchor.

**Automatic cleanups:**
- Strip " — v2 पूरक नोट्स" from the title.
- Delete the `> ये नोट्स v1 के साथ पढ़ें…` line and the "इस विषय के v1 नोट्स नहीं हैं" lines.
- `## 0. v1 में सुधार` → `## 0. सावधान — आम गलत तथ्य`.
- `| v1 में यह गलत है | सही तथ्य |` → `| आम धारणा | सही तथ्य |`.
- Renumber `## N.` headings in order. A new unnumbered `## ` section gets a number, except सबसे ज़रूरी and याद.
- Delete a stray table-separator row that appears inside a table.
- Print every line still matching `\bv[12]\b` (fix these through REPLACE) and the output size.

**Gotchas learned:**
- REPLACE runs **before** EDITS. An anchor must therefore match the **already-replaced** text.
- An anchor must match the v2 text **exactly**, including `**` and `★`.
- Do not anchor an `after` insert on a table's header row. That puts the new rows above the `|---|` row and breaks the table. Anchor on a body row instead.
- Write spec files with a file-writing tool. A bash heredoc broke on the quote characters.
- Zip command (PowerShell):
  `Compress-Archive -Path 'C:\Users\hp\Pictures\mains\final-prep\<subject>\*' -DestinationPath 'C:\Users\hp\Pictures\mains\final-prep\<subject>.zip' -Force`

**Per-topic workflow used:**
1. Skim v1: headings, tables, bullets; skip MCQ/PYQ.
2. Read v2: headings, its "v1 में सुधार" table, its सबसे ज़रूरी block, its confusion table.
3. Grep v2 for each v1 candidate fact to see if it is already covered.
4. Write the spec, run it, and log the line in `_done.txt`.
5. After each subject, zip the folder and log the zip.

---

## 7. Accuracy decisions worth knowing

**v1 facts deliberately NOT added** (wrong, out of date, or contradicted by v2). Examples:
- **History:**
  - Prinsep 1837; Shahjahan 1627; Lakshmibai died 22 June; Jallianwala 379 dead (as a full total).
  - Four sultanates at Talikota; Varahamihira in Chandragupta II's court; first train 21 April 1853. The correct date, 16 April 1853, is used.
- **Polity:**
  - Lok Sabha maximum 552 / current 545. The final notes use 550 and 543.
  - Union List 100 subjects. The final notes use 98 / 59 / 52 (Laxmikanth).
  - "Pocket veto = keeping the bill in one's pocket" described as absolute veto. The notes keep the correct distinction.
  - Dwarkanath Mitra and K.T. Shah listed as Drafting Committee members.
- **Society:**
  - Gond as the largest tribe. Bhil is the largest in MP and in India (2011).
  - MP has 52 districts. The correct number is 55.
  - EWS described as "upper-caste BPL".
- **Science and technology:**
  - CD laser at 650 nm. The correct value is 780 nm.
  - Unicode as 16-bit with 65,536 characters.
  - EcoRI as the first restriction enzyme; Cas9 expanded as "Cut And Splice".
  - Exact moon counts for Saturn and Jupiter, because the numbers keep changing.
- **Security:**
  - NIA listed as a CAPF.
  - Meira Paibi listed as Assam community policing. It is a Manipur women's movement.
  - HuM expanded as Hizbul. HuM is Harkat-ul-Mujahideen; Hizbul is HM.
  - "FSMB". The correct name is FMR (Free Movement Regime).
- **Economy:**
  - GST slabs 0, 5, 12, 18, 28 as current. Since 22 September 2025 the two main rates are 5% and 18%.
  - MGNREGA as a current scheme. It has been replaced by VB-G RAM G (125 days).
  - PMSBY premium ₹12. It is now ₹20.

**Corrections made by me during the build:**
- Madras Municipal Corporation: **1688** (charter 1687). Fixed in `final-itihas-aupniveshik-nagarikaran.md`.
- TIFRAC: **1960**. Fixed in `final-vigyan-soochna-praudyogiki.md`.
- Shree Singaji thermal power station: run by the **state (MPPGCL)**, not private.
- Ladli Laxmi Yojana: **2007**, for girls born after 1 January 2006.
- The economy file states the corrected deficit definitions.

**Filled correction tables:** in 21 02, 21 03 and 21 05, v2's correction table said "no errors". I replaced it with real common misconceptions, for example:
- Bt brinjal is not an approved crop in India.
- Pokhran 1974 vs 1998.
- ARPANET vs WWW.
- CD, DVD and Blu-ray laser wavelengths.

**Cross-references:** where v2 referred to another file by number ("21 15 में", "11 13"), the text now names the topic instead.

**Table fix:** stray separator rows inside tables were removed from three history files (bhakti-sufi, mughal, gandhi). A scan now finds none in folders 01–07.

---

## 8. Known open items / possible next steps (none requested yet)

1. **Maths titles.** The 6 `08-ganit` files still say "— v2 पूरक नोट्स" in the title, because the user asked for maths to be copied unchanged. Strip the suffix only if the user asks.
2. **Fast-changing facts.** Some facts in the notes are time-sensitive as of late 2026. Check them again before the exam:
   - ISRO chair (V. Narayanan); NITI vice-chair (Suman Bery); Ladli Behna amount.
   - Installed capacities (solar about 175 GW); HDR rank (130); GHI rank; LWE status.
   - VB-G RAM G; the GST 2.0 rates.
3. **No print or PDF versions** of the final notes exist yet. The user made one PDF, for Harappa. A likely next request is to make PDFs or print versions of `final-prep`.
4. **The final notes were not fact-checked** against the web or the books. The brief forbade checking passes. Where v1 and v2 disagreed I followed v2; where I knew a v1 fact was wrong, I dropped it.

---

## 9. Working rules and preferences (follow these)

- **Read-only:** everything in `resources\`. Edit only `final-prep\` (and `question-bank\` if asked).
- **Do not use or repeat any API keys** the user pasted in earlier conversations (TinyFish keys appeared once).
- **Subagents:** use them only if the user asks. Saved preferences (memory):
  - At most 2 subagents at once, about 2 tasks each.
  - Opus at low or medium effort for niche work; Sonnet at medium for scraping and checks.
  - Always set the model and effort.
  - Stay under 80% of the 5-hour usage limit.
- **Usage limits.** The user often hits limits mid-task and comes back with "continue from where you left off". Keep progress resumable: log each finished file at once.
- **The user's preferred style:**
  - Do the work file by file with no planning documents.
  - Keep a one-line-per-file log.
  - Zip each folder when it is done.
  - Give a short report at the end.
- **Environment:** Windows 11, Git Bash shell, Python available; PowerShell for zips. The project root is `C:\Users\hp\Pictures\mains`. It is not a git repository.
