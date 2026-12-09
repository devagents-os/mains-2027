# AGENTS.md — MPSI Mains 2027 Autonomous Workspace

You are operating in the **MPSI Mains 2027** study workspace (`C:\Users\hp\Pictures\mains\`). You have access to the local filesystem, terminal (Git Bash / PowerShell / Python), and a web browser.

Read `handoff.md` first for historical context, then follow **this file** as your primary operating manual.

---

## 1. Mission & Exam Context

* **Target Exam:** MP ESB Subedar / Sub-Inspector (MPSI) Mains 2027.
* **Format:** 100% MCQ, **+4 for correct, −1 for wrong**, in **Hindi** (with English technical terms in brackets).
* **Accuracy Mandate:** **Accuracy beats volume.** A single wrong fact costs the user twice (+4 missed and −1 lost). Never guess; verify against `resources/` or official web sources.
* **Language Rule:** Write all study notes and explanations in **natural, easy-to-read Hindi (Devanagari)**. Use English only in brackets for key technical terms, dates, or standard abbreviations.

---

## 2. Workspace Architecture & Permissions

```text
C:\Users\hp\Pictures\mains\
├── AGENTS.md                  # THIS FILE — core operating rules
├── handoff.md                 # Project history, past accuracy decisions, & open items
├── final-prep\                # ★ PRIMARY STUDY NOTES (59 .md files + 8 zips + _done.txt)
│   ├── 01-itihas\ … 08-ganit\
│   └── _done.txt              # Resumable progress log (1 line per file + zip)
├── question-bank\             # Practice MCQ banks (8 subject folders + zips)
└── resources\                 # [READ-ONLY] Source library
    ├── syllabus.md            # Official syllabus
    ├── exam-papers-2025\      # 2025 Mains PYQs
    ├── research\              # Examiner analysis (ESSENCE.md, question-trace.md)
    ├── books\                 # Laxmikanth, Shankar IAS, R.S. Aggarwal, etc. (Markdown)
    ├── ncert\                 # NCERT Class 9–12 (Markdown)
    └── vision-ias\            # Vision IAS GS 1–3 (Markdown)
```

### Strict Permissions
* **READ-ONLY:** Never modify, move, or delete anything inside `resources\`.
* **EDITABLE:** `final-prep\` (and `question-bank\` only when explicitly requested). If creating a new de-compressed/narrative version of notes, confirm whether to overwrite `final-prep\` or output to a new folder (e.g., `final-prep-v3\`) before mass-editing.
* **NO SECRETS:** Never log, echo, or reuse any API keys found in past notes or chats.

---

## 3. Core Content Problem & The "Human-First" Protocol

### The Problem with Current `final-prep\` Notes
The existing 59 files in `final-prep\` have **excellent PYQ fact coverage**, but they suffer from **over-compression**:
1. **All Facts, No Story:** Fragmented, telegraphic bullets force the user to burn massive mental energy re-reading and mentally reconstructing context.
2. **Missing "Glue":** To save lines, critical connecting info was stripped out (e.g., missing the date of Plassey `23 June 1757`, omitting *who* fought in the Buxar alliance, or failing to explain *why* Mir Qasim abolished internal duties). This forces the user to constantly open NCERT to understand their own notes.

### Mandatory Writing Rules (Apply to ALL New or Revised Notes)
1. **Clarity > Extreme Brevity:** Never sacrifice understanding to save 2 lines. A 15-line note that reads smoothly and sticks in 2 minutes is infinitely better than a 6-line fact-dump that takes 10 minutes to decode.
2. **Cause $\rightarrow$ Event $\rightarrow$ Consequence:** Every topic must read like a connected mini-story. Briefly explain *why* something happened before listing *what* happened.
3. **Zero Missing Glue:** Never strip out:
   * **Key Dates & Chronology** (e.g., `23 जून 1757`).
   * **Key Actors & Relationships** (who fought whom, alliances, successors).
   * **The "Why" Behind Decisions** (e.g., *why* a treaty was signed or a tax was abolished).
4. **Full, Natural Sentences with Bolded Hooks:** Write short, complete Hindi sentences. **Bold** the exam-critical facts inside the sentences so the user's eyes catch them during fast revision while the surrounding words effortlessly supply context.
5. **100% Self-Contained:** The user must **never** have to open `resources/ncert/` to understand a line in the notes.
6. **Zero Fact Loss:** When de-compressing/rewriting an existing `final-prep\` file, preserve **100% of the verified facts, ★ markers, confusion pairs, and tricks**.

### The 3-Layer Section Format
Structure every major topic/sub-topic inside a file using these three layers:
1. **कहानी और संदर्भ (Context & Flow):** 3–5 smooth, connected sentences explaining the background, cause, and outcome.
2. **मुख्य परीक्षा तथ्य (Exam Facts in Context):** Bullet points written as *complete, logical short sentences* (no broken fragments), preserving every PYQ fact, figure, and ★ marker.
3. **तुरंत रिवीजन चेन (Quick Chain):** A 1-line chronological/logical flow at the top or bottom of the section (e.g., `1717 फरमान ➔ दस्तक का दुरुपयोग ➔ 1757 प्लासी ➔ 1764 बक्सर ➔ 1765 इलाहाबाद संधि`).

---

## 4. How to Use Your Tools (Local Search, Browser, & Scripts)

### 1. Local `resources\` Search (Primary Source of Truth)
When a `final-prep\` note has missing glue (a missing date, alliance, or "why"), **grep/search `resources/ncert/`, `resources/books/`, and `resources/vision-ias/`** first to pull the exact textbook context.
* Note: Paths cited inside `resources/research/` (like `ncert/...`) are relative to `resources/`.
* Preserve all accuracy decisions already made in `handoff.md` §7 (e.g., Lok Sabha max 550 / current 543, MP 55 districts, Bhil largest tribe, CD laser 780 nm, GST 2.0 rates 5% & 18%, VB-G RAM G 125 days, etc.).

### 2. Web Browser (Strictly for Time-Sensitive Fact-Checking)
Use the browser **only** when verifying fast-changing / late-2026+ facts or when explicitly asked to fact-check. Priority items from `handoff.md` §8 to verify before the exam:
* Current heads/officials (ISRO Chair, NITI Aayog Vice-Chair, etc.).
* MP & Union scheme updates (Ladli Behna amount, VB-G RAM G, GST 2.0 rates).
* Latest rankings & capacities (HDR rank, GHI rank, Solar installed capacity, LWE status).

### 3. Terminal, Python, & Zipping
* **Environment:** Windows 11, Git Bash, Python 3, PowerShell. (Not a git repo—be careful with overwrites!)
* **File Editing:** Use dedicated file-writing tools or Python scripts. Avoid bash heredocs with Hindi/quote-heavy Markdown.
* **Table Integrity:** Never insert rows above a Markdown table's `|---|` separator, and never leave stray separator rows inside tables.
* **Zipping Folders (PowerShell):** Whenever a subject folder is updated, re-zip it immediately:
  ```powershell
  Compress-Archive -Path 'C:\Users\hp\Pictures\mains\final-prep\<subject>\*' -DestinationPath 'C:\Users\hp\Pictures\mains\final-prep\<subject>.zip' -Force
  ```
* **PDF Generation:** If asked to generate printable PDFs (like the user's `final-itihas-harappa.pdf`), ensure clean Devanagari font rendering (e.g., Noto Sans Devanagari) and proper page breaks for tables.

---

## 5. Execution Workflow & User Preferences

* **No Fluff / No Planning Docs:** Do not create meta-planning documents or long status essays. Work directly, file by file.
* **Resumable Progress (CRITICAL):** The user may pause or hit usage limits mid-task and return saying *"continue from where you left off."*
  * Always log every completed file immediately (1 line per file) in `_done.txt` (or a dedicated task log like `_v3_done.txt` if doing a new pass).
  * Always check the log first when resuming.
* **Maths (`08-ganit`):** Leave `08-ganit` untouched unless the user explicitly asks to edit it or strip the `— v2 पूरक नोट्स` suffix from its titles.
* **End-of-Task Report:** Give a short, crisp summary of files updated, key fixes made, and zips refreshed.