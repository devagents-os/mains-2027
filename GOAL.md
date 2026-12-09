# GOAL.md — MPSI Mains 2027 Note Transformation Mission

## 1. The Mission
Transform the target note(s) from `final-prep/` into **self-contained, effortless, human-readable Hindi study notes** saved cleanly inside `human-readable/markdown/` and rendered into print-ready PDFs inside `human-readable/pdf/`.

You must actively exploit our local `resources/` library (`ncert/`, `books/`, `vision-ias/`, `research/`, `syllabus.md`, `exam-papers-2025/`) to repair every broken explanation and restore missing context—while maintaining **100% retention of verified exam facts** and **zero hallucination**.

> **Target Scope:** Fix the specific file(s) or subject folder specified in the user's prompt.
> **Mandatory Workflow:** Execute the end-to-end verification and rewrite discipline defined in `@fix-mpsi-notes`, adapted to the natural demands of each subject.

---

## 2. Diagnosis: The Core Failure Modes to Fix
The existing notes in `final-prep/` already contain strong PYQ coverage, **so never discard their verified facts.** The problem is *how* the information is compressed. Diagnose and fix these four recurring failure modes whenever you encounter them:

1. **Telegraphic Overload (High Cognitive Friction):**
   * Ideas are crushed into fragmented keywords, dangling clauses, and raw data dumps that lack natural grammar or conceptual flow.
   * Decoding broken fragments forces the reader to mentally rebuild basic meaning on every pass, turning a quick revision into mentally exhausting work.
2. **Missing Conceptual & Factual Glue (Broken Continuity):**
   * Aggressive line-cutting stripped out the exact linking details that hold a concept together:
     * **Missing Anchors:** Key timeframes, years, milestones, or sequential ordering dropped without warning.
     * **Missing Actors & Relationships:** Unclear *who* initiated an action, *which* institutions/parties were involved, or how two entities relate to one another.
     * **Missing Rationale ("The Why"):** Outcomes, rules, or decisions are stated flatly without explaining the trigger, underlying logic, or problem they were meant to solve.
     * **Missing Mechanism ("The How"):** Technical, constitutional, or economic processes jump from label to result without showing the bridge in between.
3. **Textbook Dependency (Not Self-Contained):**
   * Cryptic lines leave the reader guessing and force them to pause studying and hunt through NCERT or reference books just to decode their own notes. Every note must stand completely on its own.
4. **Template Rigidity (Avoid Cookie-Cutter Rewrites):**
   * Different subjects fail in different ways and should **not** be forced into a single repetitive sentence pattern. Match the explanation style to the nature of the topic rather than stamping out one mechanical layout everywhere.

---

## 3. Adaptive Solution Framework (How to Fix Notes Well)
Give yourself creative, analytical freedom to make each section click on the first read—guided by what the *subject* actually needs:

* **Chronological / Event-Driven Topics (e.g., History, Policy Evolution):** Emphasize clear sequence, triggers, involved parties, and cause $\rightarrow$ shift $\rightarrow$ outcome flow. Use crisp timeline chains where chronology helps memory.
* **Rule- & Institution-Driven Topics (e.g., Polity, Governance, Constitutional Bodies):** Emphasize constitutional logic, authority/hierarchy, working procedure, checks & balances, and key exceptions.
* **Mechanism- & Application-Driven Topics (e.g., Science & Tech, Environment, Geography):** Explain the working principle in plain Hindi first, then connect it to real-world applications, classifications, and clear differentiations.
* **System- & Rationale-Driven Topics (e.g., Economy, Schemes, Internal Security):** Clarify the core problem/threat, the institutional or policy instrument used, key stakeholders, and practical impact.

### Universal Writing Standards
* **Clarity Over Artificial Shortness:** Never delete a connecting phrase just to save a line. A smooth, natural explanation that sticks in two minutes beats a cryptic stub that takes ten minutes to untangle.
* **Human Hindi with Scannable Hooks:** Write in natural, flowing Hindi (Devanagari) with standard English technical terms in brackets where helpful. **Bold** high-yield facts, dates, articles, figures, and `★` markers inside natural sentences so the eye can skim fast while the surrounding prose carries full meaning effortlessly.
* **Smart Visual Variety:** Use brief context callouts, connected micro-paragraphs, complete-sentence bullets, clean comparison tables, or 1-line revision chains *where they genuinely aid clarity*—not out of mechanical habit.
* **Respect Boundaries:** Target roughly 1.25x–1.7x the original length—crystal clear and self-contained without turning back into a bloated textbook chapter.

---

## 4. Resource Exploitation & Anti-Hallucination Rules
Do **not** rewrite notes purely from memory. Put genuine research effort into every file:

1. **Search `resources/` First:** Whenever a line in `final-prep/` feels abrupt, incomplete, or ambiguous, search `resources/research/`, `resources/ncert/`, `resources/books/`, and `resources/vision-ias/` to pull the authoritative explanation, missing dates, actors, or conceptual bridge.
2. **Accuracy Stakes (+4 / −1 MCQ):** A single wrong fact costs the user 5 marks. **Never invent or guess** a date, number, article, name, or causal link. If a detail is not in `final-prep/` or verified in `resources/`, leave it out rather than fabricating glue.
3. **Protect Past Accuracy Decisions:** Never re-introduce rejected or outdated facts documented in `handoff.md` §7. Where an older textbook in `resources/` conflicts with a verified update in `handoff.md` §7, **`handoff.md` §7 wins.**
4. **Time-Sensitive Facts:** For fast-changing current affairs, rankings, or office-holders (as flagged in `handoff.md` §8), verify via official web sources if asked, or explicitly tag unverified dynamic figures with `[VERIFY-CURRENT]`.

---

## 5. Workspace Rules & Definition of "Done"
* **Read-Only Zones:** Never modify `final-prep/` or `resources/`.
* **Output Locations:**
  * Fixed Markdown: `human-readable/markdown/<subject>/<same-filename>.md`
  * Print-Ready PDF: `human-readable/pdf/<subject>/<same-filename>.pdf`
  * Resumable Progress Log: `human-readable/_upgrade_done.txt` (append 1 line per completed file immediately).

### A File Is "Done" Only When:
1. **Zero Fact Loss:** 100% of verified facts, figures, `★` markers, `सावधान — आम गलत तथ्य` rows, `भ्रम वाले जोड़े`, and `याद रखने की ट्रिक्स` from the source file are preserved.
2. **Self-Contained Readability:** Reading the upgraded note cold requires zero trips back to NCERT or reference books to understand *who, when, why, or how*.
3. **Clean Structure & Formatting:** Zero `v1`/`v2` or old file-ID leaks, sequential headings, valid Markdown tables with no broken separators, and clean Devanagari PDF rendering (no broken matras, clipped tables, or awkward page splits).
4. **Logged & Reported:** Recorded in `human-readable/_upgrade_done.txt` with a concise end-of-task summary.