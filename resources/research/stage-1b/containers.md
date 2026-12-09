# Containers for scattered questions (Phase 4)

**Input:** every in-scope question that no local source covered at C1/C2 after Phase 2 (local NCERT, Laxmikanth, Constitution, Bipan Chandra) and after the pass over the new downloads (R.S. Sharma, Satish Chandra, NIOS 315, LS Rules, RS booklets, ICMR-NIRTH, ARC 5-8).
- They were grouped by type, and for each group one container was searched for.
- Every C1/C2 below was graded by reading the container's text: a fetched page, or a downloaded PDF converted to text. Snippets are in `_work/cov-extra-<group>.py`.
- The current-affairs PDFs are also kept as Markdown in `research/_library/_container-pdfs/`. Their snippets were re-checked against that text, and all matched.
- Per-group working notes, with every candidate tried: `_work/containers-<group>.md`.

## Summary

| Group | Questions in group | Chosen container (access) | Covered C1/C2 by container | Covered with runners-up | Still uncovered |
|---|---|---|---|---|---|
| Current affairs + environment (`ca`) | P1-Q003; P2-Q019, Q020, Q029, Q030, Q034, Q038, Q039, Q040, Q045, Q046 (11) | **Guidely *Important Monthly Current Affairs Capsule*, March 2026**: free PDF, 205 pp, https://cdn.guidely.in/pdf/177520273752.pdf | 4: Q020 C2 (p.162), Q034 C2 (p.162), Q029 C2 (p.68), Q040 C2 (p.52) | 8. RAU *Prelims Compass Environment 2024* (free PDF, 331 pp): Q038 C2 (p.86). PIB PRID 1799305: Q030 C2. BAW intermittent-supply proceedings (6 pp): P1-Q003 C2. Guidely Feb 2026 repeats Q020/Q034 | Q019, Q045; Q039 and Q046 only C3 |
| Internal security, policing, extremism (`insec`) | P2-Q002, Q003, Q006, Q007, Q008, Q010, Q011, Q013, Q021, Q024, Q027, Q032, Q048, Q050 (14) | **No single container.** Best pair: local 2nd ARC reports 5 and 8 (`research/_library/govt-of-india/arc2-report-0{5,8}-…`) plus Testbook pre-exam Q&A pages from Mar-Apr 2026 (free web) | ARC: Q011 C2 (arc05 §5.2.2.12), Q013 C2 (arc08). Testbook: Q003, Q006, Q032 C2; Q021 C2 ("Golden Triangle" topic page) | 6 of 14 at C2. C3 only: Q002, Q007 (UNODC overview), Q027 | Q008, Q010, Q024, Q048, Q050 (plus C3-only Q002, Q007, Q027) |
| Science, technology, computing (`scitech`) | P2-Q001, Q009, Q012, Q017, Q018, Q023, Q025, Q026, Q035, Q041, Q043, Q044 (12) | **Sanfoundry MCQ pages**: a defined set of about 9 pages (Nanotechnology 1000-MCQ index plus Nanotribology; Robotics Set 7; AI Intelligent Agents 1; DBMS Normal Forms; Network Security SSL I; Active vs Passive Attack; Dijkstra; Complements). Free web, about 40 printed pages (est.) | 6: Q009 **C1**, Q023 **C1**, Q001, Q026, Q041, Q043 C2 | 8. Testbook objective pages: Q017 **C1** (GPS MCQ page), Q044 C2 (NavIC) | Q012, Q025; Q018 and Q035 only C3 |
| Polity case law + local governance (`p1b`) | P1-Q072, Q076, Q078, Q085, Q086, Q091, Q095, Q098, Q099 (9) | **Supreme Court judgment *Madras Bar Association v Union of India*, 19 Nov 2025**: official free PDF, 137 pp, api.sci.gov.in | 2: Q078 C2, Q099 C2 (p.54) | 3. Chhattisgarh Vidhan Sabha Rules ch. XXI, Rule 171: Q076 C2. MoPR *Devolution Index 2025* and ARC 6 give C3 for Q072 and Q086 | Q085, Q091, Q095, Q098; Q072 and Q086 only C3 |
| Scattered history/society/census (`p1a`) | P1-Q002, Q004, Q011, Q013, Q015, Q017, Q018, Q032, Q033, Q034 (10; Q003 handled under `ca`) | **English Wikipedia article set**: Madhura Vijayam/Gangadevi, Tabula Rogeriana, Jordan Catala, Khilafat Movement, Remittance, Poverty in India, Jainism in India. Free, about 60 printed pages (est.) | 7: Q004, Q011, Q013, Q015, Q017, Q033, Q034 C2 | 9. Alagappa Univ. MA Sociology *Rural and Urban Sociology* (free PDF): Q002 C2 (p.241). Samiksha MPPSC *Tribes of MP* (free PDF, 19 pp): Q032 C2 | Q018 only C3 (disputed key) |
| Not in a group (coordinator) | P2-Q022 | Testbook solved descriptive "causes and consequences of urbanization and migration" (pre-exam, id 695793e3 = 2 Jan 2026) | Q022 C2 | – | – |

**Result of Phase 4:** local sources cover 97 questions: 93 from Phase 2 and 4 from the new-library pass (LS Rules, RS motions booklet, ARC 6, ARC 5/8). Of the 53 questions with no local C1/C2, **30 are now covered** (C1 or C2) by a container or runner-up, bringing the total to **127/150**. **23 remain uncovered**, listed in `reading-list.md` §4 with a one-line reason each.

## Paid or unreadable containers (expected, unverified)

| Container | Why not verified | Expected gain |
|---|---|---|
| Vision IAS VAM PDFs: *Internal Security*, *Basics of Cyber Security*, *Communication Networks* (cdn.visionias.in) | HTTP 403 from here, and the fetch tool cannot reach them. The user can download them in a browser | P2-Q008, Q010, Q027, Q050: expected, unverified |
| Ashok Kumar & Vipul, *Challenges to Internal Security of India* (McGraw Hill) | paid | P2-Q002, Q008, Q010, Q013, Q027, Q050: expected, unverified |
| Shankar IAS *Environment* | paid | P2-Q019, Q039, Q045, Q046: expected, unverified |
| Spectrum *A Brief History of Modern India*; Arihant *MP GK*; Haralambos *Sociology* | paid | P1-Q034, P1-Q032, P1-Q002 (all already covered by free sources); no gain expected |
| Raja Ram Pal v Speaker (2007) full judgment (indiankanoon / legalres.in) | not fetched this pass | P1-Q091: expected C2 |

## Access notes

- **Sanfoundry:** blocks curl and tinyfish fetch; firecrawl_scrape works.
- **Wikipedia:** use the MediaWiki extracts API with a descriptive User-Agent.
- **Guidely, RAU and SCI PDFs:** direct download with `curl -A "Mozilla/5.0" -L`.
- **Testbook:** pages with ObjectId ≥ `69f18e00` are post-exam copies and were never used (see `testbook-breakdown.md`).
