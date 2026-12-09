# Testbook breakdown (Phase 5)

**Input:** the 35 in-scope questions whose Stage 1 lead was a Testbook page (P1 Part A and B, P2 Part A).
- Every page was fetched again on 16-Nov-2026.
- Raw table with URLs, ObjectId dates and evidence lines: `_work/testbook-raw.md`.

**Date rule:** a page is post-exam when the first 8 hex digits of its ObjectId are ≥ `69f18e00` (on or after 29-Apr-2026). Post-exam pages are copies of this paper and are excluded.

## 1. Answer: does the setter reuse specific exams' papers?

**No.** No single earlier exam paper or shift is being recycled.

- **Only 4 of 35 are the same or near-identical question with a named original exam:**
  - P1-Q067: SSC CHSL, 8 Jul 2019, Shift 1
  - P2-Q036: APPSC Forest Beat Officer Prelims 2019
  - P2-Q041: Beltron Programmer, 1 Oct 2023
  - P2-Q047: IB Security Assistant, 30 Sep 2025, Shift 1

  These are four different exams, one question each.
- **About 15 other exams appear once or twice each, as related items only.** The setter is not lifting a paper. At most it echoes a fact that common exam banks carry: SSC, UPSC CDS, CAPF, RRB NTPC, CTET, WBCS, TNPSC, APPSC, MP Forest Guard, Karnataka Police, IB ACIO, UGC-NET and others.
- **The real pattern is Testbook's untagged topic Q&A pages, not PYQs.**
  - 13 of 35 sit on "question-answer" or "objective-questions" topic pages that carry no "previously asked in" line.
  - Seven of them were created in the 6 weeks before the exam, from Mar to Apr 2026: ids `69b8…`, `69c4…`, `69c5…`, `69d4…`, `69d9…` and `69ef…`. Examples:
    - police neutrality (P2-Q003)
    - AML preventive role (P2-Q006)
    - digital divide (P2-Q032, 10 Apr 2026)
    - Eleventh Schedule assertion-reason (P1-Q058, 27 Apr 2026)
    - Harappan drains (P1-Q009, RRB NTPC 24 Mar 2026)
  - Their style is the same as the paper's: conceptual internal-security and governance MCQs with "most accurately"-type options.
  - Best reading: the setter and Testbook draw on the same pool of generated concept MCQs, or the setter browsed that pool. It is not reuse of an exam.

## 2. Aggregate by original exam (pre-exam pages only)

| Original exam (collection) | Questions | same/near | related |
|---|---|---|---|
| UPSC CDS (GK 14-Feb-2016; CDS-II 01-Sep-2024) | P1-Q001, P2-Q038 | 0 | 2 |
| SSC (CHSL 8-Jul-2019 S1; MTS 3-Feb-2022 S2; CGL 26-Jul-2023 S1) | P1-Q067, P1-Q062, P1-Q063 | 2 (Q067 same; Q062 MTS near) | 1 |
| UPSC CAPF (20-Dec-2020) | P1-Q062 | 0 | 1 |
| RRB NTPC Graduate CBT-I (24-Mar-2026 S1) | P1-Q009 | 0 | 1 |
| CTET Paper 2 SS (29-Dec-2021) | P1-Q011 | 0 | 1 |
| WBCS Prelims 2020 | P1-Q006 | 0 | 1 |
| MP Forest Guard / Jail Prahari (15-Jun-2023 S3) | P1-Q032 | 0 | 1 |
| Karnataka Civil Police Constable (22-Nov-2020) | P1-Q074 | 0 | 1 |
| Gujarat Engineering Service 2017 | P2-Q004 | 0 | 1 |
| IB ACIO Gr-II (17-Sep-2025 S1); IB Security Assistant (30-Sep-2025 S1) | P2-Q015, P2-Q047 | 1 (Q047) | 1 |
| UGC-NET (CS 2-Jan-2026 S1; Intl & Area Studies Dec-2006 PDF) | P2-Q035, P2-Q021 | 0 (Q021 near-ish, options differ) | 2 |
| APPSC Forest Beat Officer Prelims 2019 | P2-Q036 | 1 | 0 |
| TNPSC Group-I Prelims 2011 | P2-Q040 | 0 | 1 |
| Beltron Programmer (1-Oct-2023) | P2-Q041 | 1 | 0 |
| **Untagged topic Q&A / MCQ pages** (no exam line) | P1-Q034, Q037, Q058; P2-Q001, Q003, Q006, Q017, Q018, Q019, Q025, Q032, Q044 | 4 (Q037, Q001, Q017 same stem, Q032, Q044 near) | rest |
| Other (notes PDF / descriptive test series) | P1-Q042 (Post-Gupta notes PDF, 12-Mar-2026); P2-Q022 (ESI written test series) | 0 | 2 |
| **Excluded: post-exam copies of this paper** | P1-Q057 (`6af5b7a0`), P1-Q063 (`6af5b7be`), P2-Q035 exact stem (`6af5b66b`), P1-Q026, P2-Q008 (`6af5b…`) | – | – |
| No pre-exam page found | P1-Q026, P2-Q008 | – | – |

## 3. Per-question mapping

| Q | Collection type | Original exam / collection | Date (ObjectId) | Match |
|---|---|---|---|---|
| P1-Q001 | PYQ | CDS GK Paper 1, 14-Feb-2016 | 2019-05-22 | related |
| P1-Q006 | PYQ | WBCS Prelims 2020 | 2020-09-25 | related |
| P1-Q009 | PYQ | RRB NTPC Graduate CBT-I, 24-Mar-2026 S1 | 2026-04-07 | related (removable-slab detail in explanation) |
| P1-Q011 | PYQ | CTET P2 SS, 29-Dec-2021 | 2022-03-22 | related |
| P1-Q026 | – | unidentifiable: only post-exam copy exists | – | – |
| P1-Q032 | PYQ | MP Forest Guard/Jail Prahari, 15-Jun-2023 S3 | 2026-03-17 | related |
| P1-Q034 | topic MCQ (Modern India) | unidentifiable: no exam line | 2020-05-18 | related |
| P1-Q037 | topic MCQ (Ancient History) | unidentifiable: no exam line | 2019-06-09 | near |
| P1-Q042 | notes PDF | unidentifiable (notes, not a paper) | 2026-03-12 | related |
| P1-Q057 | – | EXCLUDED post-exam; pre-exam related topic page 2020-01-15 has no exam line | – | related |
| P1-Q058 | topic MCQ (assertion-reason) | unidentifiable: no exam line | 2026-04-27 | related |
| P1-Q062 | PYQ | SSC MTS 3-Feb-2022 S2 (near); UPSC CAPF 20-Dec-2020 (related) | 2022-06-08 / 2021-04-16 | near |
| P1-Q063 | PYQ | SSC CGL 26-Jul-2023 S1 (related); exact stem is post-exam | 2023-01-24 | related |
| P1-Q067 | PYQ | SSC CHSL Paper 19, 8-Jul-2019 S1 | 2019-09-03 | **same** |
| P1-Q074 | PYQ | Karnataka Civil Police Constable, 22-Nov-2020 | 2021-06-05 | related |
| P2-Q001 | topic MCQ (Cyber Security) | unidentifiable: no exam line | 2026-01-19 | near |
| P2-Q003 | topic MCQ (Polity) | unidentifiable: no exam line | 2026-03-26 | related |
| P2-Q004 | PYQ | Gujarat Engineering Service 2017 | 2021-04-01 | related |
| P2-Q006 | topic MCQ (Money & Banking) | unidentifiable: no exam line | 2026-03-26 | related |
| P2-Q008 | – | unidentifiable: only post-exam copy | – | – |
| P2-Q015 | PYQ | IB ACIO Gr-II, 17-Sep-2025 S1 | 2025-10-02 | related |
| P2-Q017 | topic MCQ (Surveying > GPS) | unidentifiable: no exam tag | 2023-05-08 | **same** |
| P2-Q018 | topic MCQ (2's complement) | unidentifiable; exact item not on page | 2020-06-17 | related |
| P2-Q019 | topic MCQ (Watershed) | unidentifiable; stem not on page | 2020-06-17 | related |
| P2-Q021 | PYQ PDF | UGC-NET Intl & Area Studies P-II, Dec-2006 | 2022-07 (upload) | near (options differ) |
| P2-Q022 | descriptive test series | unidentifiable (ESI written) | 2026-01-02 | related |
| P2-Q025 | topic MCQ (CA Sci-Tech) | unidentifiable | 2025-12-30 | related |
| P2-Q032 | topic MCQ (Internal Security) | unidentifiable | 2026-04-10 | near |
| P2-Q035 | PYQ | UGC-NET CS P2, 2-Jan-2026 S1 (related); exact stem post-exam | 2026-01-20 | related |
| P2-Q036 | PYQ | APPSC Forest Beat Officer Prelims 2019 | 2025-06-13 | near |
| P2-Q038 | PYQ | CDS-II GK, 01-Sep-2024 | 2024-09-04 | related |
| P2-Q040 | PYQ | TNPSC Group-I Prelims 2011 | 2022-07-08 | related |
| P2-Q041 | PYQ | Beltron Programmer, 1-Oct-2023 | 2025-06-09 | near |
| P2-Q044 | topic MCQ (Sci-Tech) | unidentifiable | 2025-12-30 | near |
| P2-Q047 | PYQ | IB Security Assistant, 30-Sep-2025 S1 | 2025-10-04 | near |

"Unidentifiable" here always means that the page carries no "previously asked in" line, so it is a Testbook-authored topic item and not a PYQ.

## 4. Use for Stage 2

- **Not worth it:** buying or compiling any one exam's PYQ set. No exam contributes more than 2 questions.
- **Worth it:** Testbook's topic Q&A pages in four categories: Internal Security, Polity > State/Local Government, Economy > Money & Banking, and Sci-Tech.
  - Focus on pages created in the 3 months before the exam.
  - This is the closest "container" for the conceptual internal-security items (see `containers.md`).
