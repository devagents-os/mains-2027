# -*- coding: utf-8 -*-
"""Per-question findings. Single source of truth for fingerprints.md, the register, and the ledger.
Run build_reports.py after editing.

Keys: m = match grade (M0-M4) | e = evidence (Verified/Probable/Hypothesis) | ans = answer derived
      imm = immediate source | seed = upstream seed | loc = location | snip = snippet (<=25 words)
      tr = transformation | leads = other leads | log = search log (M0/M4)
      el = element type | fam = source-family tag used by the ledger (immediate ; upstream)
A question with no entry here is reported as 'not yet searched'.
"""
F = {}
def add(p, n, **kw):
    F[(p, n)] = kw

# ---- shared source labels -------------------------------------------------------------------
SOC12A = "NCERT · Indian Society (Sociology) · rationalised edition, reprint 2026-27 (first ed. 2007) · Class 12 · English"
SOC12B = "NCERT · Social Change and Development in India (Sociology) · rationalised edition, reprint 2026-27 · Class 12 · English"
SOC11A = "NCERT · Introducing Sociology · rationalised edition, reprint 2026-27 · Class 11 · English"
HIS12_3 = "NCERT · Themes in Indian History Part III · Class 12 · English"
BIPAN = "NCERT (old series) · Modern India by Bipan Chandra · Class 12 old textbook (1971, many reprints) · English"
COI = "Government of India · The Constitution of India (as on 1 May 2024) · English"
LIB = "research/_library/"

# ---- Paper 1, Part A ------------------------------------------------------------------------
add(1, 50, m="M2", e="Verified", ans="The ability to reflect upon oneself critically from an external perspective",
    imm="same as upstream (no intermediate bank found yet)",
    seed=SOC12A + " · Ch 1 'Introducing Indian Society' · chapter-PDF p.2 · main-text", el="main-text", fam="NCERT-Sociology-12",
    loc=LIB + "ncert/indian-society/rationalised-2026-27/english/class-12/lesy101.txt line 41 (PDF lesy101.pdf p.2)",
    snip="This is called 'self-reflexivity' ... the ability to reflect upon yourself, to turn back your gaze ... this self-inspection must be critical",
    tr="definition turned into 'what is meant by' MCQ; 'from the outside' -> 'from an external perspective'",
    leads="same term also in Introducing Sociology (Class 11) Ch 5 p.2 (kesy105)")
add(1, 36, m="M1", e="Verified", ans="Cultural capital",
    imm="same as upstream", seed=SOC12A + " · Ch 5 'Patterns of Social Inequality and Exclusion' · §5.1 'Social Inequality' · printed p.71 (chapter-PDF p.3) · main-text",
    el="main-text", fam="NCERT-Sociology-12", loc=LIB + "ncert/indian-society/rationalised-2026-27/english/class-12/lesy105.txt line 107",
    snip="cultural capital such as educational qualifications and status; and social capital in the form of networks of contacts",
    tr="sentence clause turned into 'are examples of' MCQ")
add(1, 48, m="M1", e="Verified", ans="Social inequality",
    imm="same as upstream", seed=SOC12A + " · Ch 5 · §5.1 'Social Inequality' · chapter-PDF p.4 · main-text",
    el="main-text", fam="NCERT-Sociology-12", loc=LIB + "ncert/indian-society/rationalised-2026-27/english/class-12/lesy105.txt line 121",
    snip="Patterns of unequal access to social resources are commonly called social inequality.",
    tr="none beyond adding 'valued' (from the paragraph's first line)")
add(1, 23, m="M2", e="Verified", ans="Panchamas",
    imm="same as upstream", seed=SOC12A + " · Ch 3 'Social Institutions: Continuity and Change' · §3.1 'Caste and the Caste System' · chapter-PDF p.2 · main-text",
    el="main-text", fam="NCERT-Sociology-12", loc=LIB + "ncert/indian-society/rationalised-2026-27/english/class-12/lesy103.txt line 43",
    snip="'outcastes', foreigners, slaves, conquered peoples and others, sometimes refered to as the panchamas or fifth category",
    tr="'sometimes referred to' kept verbatim in the stem",
    leads="also Introducing Sociology (Class 11) Ch 2 (kesy102 line 340)")
add(1, 27, m="M1", e="Verified", ans="Son preference and neglect of girl babies",
    imm="same as upstream", seed=SOC12A + " · Ch 2 'The Demographic Structure of the Indian Society' · §2.2 common concepts and indicators · chapter-PDF p.7 · main-text",
    el="main-text", fam="NCERT-Sociology-12", loc=LIB + "ncert/indian-society/rationalised-2026-27/english/class-12/lesy102.txt lines 313-316",
    snip="declining in some countries like China, South Korea and specially India ... 'son preference' and the relative neglect of girl babies",
    tr="country order changed; 'has been linked to' kept")
add(1, 49, m="M1", e="Verified", ans="Deaths of mothers during childbirth per 1,00,000 live births",
    imm="same as upstream", seed=SOC12A + " · Ch 2 · §2.2 · chapter-PDF p.7 · main-text", el="main-text", fam="NCERT-Sociology-12",
    loc=LIB + "ncert/indian-society/rationalised-2026-27/english/class-12/lesy102.txt lines 285-286",
    snip="the maternal mortality rate is the number of women who die in childbirth per 1,00,000 live births",
    tr="definition -> MCQ; Indian digit grouping '1,00,000' preserved")
add(1, 33, m="M2", e="Probable", ans="Maharashtra, Rajasthan and Gujarat",
    imm="unknown", seed=SOC12A + " · Ch 6 'The Challenges of Cultural Diversity' · Box on religious communities · printed p.109 (chapter-PDF p.13) · side-box",
    el="side-box", fam="NCERT-Sociology-12", loc=LIB + "ncert/indian-society/rationalised-2026-27/english/class-12/lesy106.txt line 690",
    snip="The highest concentrations of Jains are found in Maharashtra (1.3%), Delhi and Gujarat nearly 1 per cent each.",
    tr="current (2026-27) English text says Maharashtra, Delhi, Gujarat; the question's key 'Maharashtra, Rajasthan and Gujarat' suggests an EARLIER printing (Census-2001 based) or the Hindi edition",
    leads="EDITION CLUE: check the pre-2019 printing and the Hindi edition (भारतीय समाज) of this box")
add(1, 20, m="M2", e="Verified", ans="Jarawas",
    imm="same as upstream", seed=SOC11A + " · Ch 4 'Culture and Socialisation' · opening section (tsunami example) · chapter-PDF p.2 · main-text",
    el="main-text", fam="NCERT-Sociology-11", loc=LIB + "ncert/introducing-sociology/rationalised-2026-27/english/class-11/kesy104.txt lines 66-72",
    snip="'primitive' tribal communities in the islands like the Onges, Jarawas, Great Andamanese or Shompens ... foresaw the calamity based on their experiential knowledge",
    tr="tsunami example generalised to 'traditional knowledge of the environment'")
add(1, 7, m="M3", e="Verified", ans="Expansion of Indian firms into international production and market networks",
    imm="same as upstream", seed=SOC12B + " · Ch 6 'Globalisation and Social Change' · intro questions + §'The transnational corporations' · chapter-PDF p.3 and p.7 · main-text",
    el="main-text", fam="NCERT-Sociology-12", loc=LIB + "ncert/social-change-development-india/rationalised-2026-27/english/class-12/lesy206.txt lines 56, 287-300",
    snip="How has it affected the possibilities of big Indian corporations becoming transnational corporations?",
    tr="rhetorical question turned into an inference MCQ")
add(1, 24, m="M1", e="Verified", ans="Information technology revolution",
    imm="same as upstream", seed=SOC12B + " · Ch 6 · §'e. Globalisation of finance' · chapter-PDF p.8 · main-text",
    el="main-text", fam="NCERT-Sociology-12", loc=LIB + "ncert/social-change-development-india/rationalised-2026-27/english/class-12/lesy206.txt lines 341-349",
    snip="for the first time, mainly due to the information technology revolution, there has been a globalisation of finance",
    tr="'mainly due to' -> 'primarily attributed to'")
add(1, 38, m="M1", e="Verified", ans="Reduction in public expenditure on social sectors",
    imm="same as upstream", seed=SOC12B + " · Ch 6 · §'a. The policy of liberalisation' · chapter-PDF p.7 · main-text",
    el="main-text", fam="NCERT-Sociology-12", loc=LIB + "ncert/social-change-development-india/rationalised-2026-27/english/class-12/lesy206.txt lines 279-284",
    snip="a policy of structural adjustments. These adjustments usually mean cuts in state expenditure on the social sector such as health, education",
    tr="'usually mean' -> 'generally involve'")
add(1, 45, m="M1", e="Verified", ans="Psychological impact of colonial racial hierarchy",
    imm="unknown", seed=BIPAN + " · Ch 'The Revolt of 1857' · causes of the revolt · main-text",
    el="main-text", fam="NCERT-old-Bipan-Chandra", loc=LIB + "ncert-old/modern-india-bipan-chandra/pre-2006/english/class-12/bipan.txt line 9604 (archive.org item modernindia_201611)",
    snip="As Sayyid Ahmad Khan wrote later: 'Even natives of the highest rank never came into the presence of officials but with an inward fear and trembling.'",
    tr="quotation turned into an 'illustrates' MCQ",
    leads="same quotation is reproduced in the 2009 Orient Blackswan 'History of Modern India' (Bipan Chandra) and in Spectrum-type notes")
add(1, 25, m="M2", e="Verified", ans="Their systematic exclusion from higher administrative posts",
    imm="unknown", seed=BIPAN + " · Ch 'The Revolt of 1857' · causes of the revolt · main-text",
    el="main-text", fam="NCERT-old-Bipan-Chandra", loc=LIB + "ncert-old/modern-india-bipan-chandra/pre-2006/english/class-12/bipan.txt lines 9583-9585",
    snip="The middle and upper classes of Indian society, particularly in the North, were hard hit by their exclusion from the well-paid higher posts in the administration.",
    tr="statement -> 'which factor most strongly contributed' MCQ; same paragraph as P1-Q045")
add(1, 10, m="M1", e="Verified", ans="Lord Wellesley",
    imm="unknown", seed=HIS12_3 + " · Theme 10 (Ch 9 in rationalised ed.) 'Colonialism and the Countryside' · box 'Who was Buchanan?' · side-box",
    el="side-box", fam="NCERT-History-12", loc="https://ncert.nic.in/textbook/pdf/lehs301.pdf (confirm in ncert/Class 12/History when the local .md is ready)",
    snip="For a few years he was surgeon to the Governor-General of India, Lord Wellesley.",
    tr="box sentence -> direct MCQ")
add(1, 44, m="M1", e="Verified", ans="1878",
    imm="unknown", seed=HIS12_3 + " · Theme 10 'Colonialism and the Countryside' · §'The Deccan Riots Commission' · main-text",
    el="main-text", fam="NCERT-History-12", loc="https://ncert.nic.in/textbook/pdf/lehs301.pdf (confirm locally)",
    snip="The commission produced a report that was presented to the British Parliament in 1878. This report, referred to as the Deccan Riots Report",
    tr="sentence -> year MCQ",
    leads="identical MCQ ('In which year the Deccan Riots Report was present to the British parliament?') in EduRev 'Class 12 History NCERT Based-2' test - a possible intermediate bank")

# ---- Paper 1, Part B ------------------------------------------------------------------------
add(1, 64, m="M3", e="Verified", ans="Part IV Directive Principles",
    imm="unknown (no printed MCQ found)", seed=COI + " · Part IV · Art. 41 · bare text", el="main-text", fam="Constitution-bare-text",
    loc=LIB + "govt-of-india/constitution-of-india/2024-05-01/english/all/coi.txt line 2425",
    snip="The State shall, within the limits of its economic capacity and development, make effective provision for securing the right to work",
    tr="word-search fact: first occurrence of 'development' in the operative text is Art. 41",
    log="web search of the exact stem found no printed match (tinyfish)")

# ---- Paper 2, Part A ------------------------------------------------------------------------
add(2, 20, m="M2", e="Verified", ans="Lakshadweep and Minicoy archipelago",
    imm="unknown current-affairs compilation", seed="PIB / Akashvani news release, 25 Feb 2026: Southern Air Command conducts joint maritime exercise 'Kalari Leap'",
    el="main-text", fam="CA-official-release",
    loc="https://newsonair.gov.in/southern-air-command-of-indian-air-force-conducts-high-tempo-joint-maritime-exercise-kalari-leap",
    snip="Southern Air Command ... conducted a high-tempo joint maritime exercise, named Kalari Leap, in the Lakshadweep and Minicoy archipelago",
    tr="one release split into two MCQs (Q20 place, Q34 command)", leads="Jagran Josh CA item dated 26 Feb 2026 carries the same facts")
add(2, 34, m="M2", e="Verified", ans="Southern Air Command", imm="unknown current-affairs compilation",
    seed="PIB / Akashvani news release, 25 Feb 2026 (same as P2-Q020)", el="main-text", fam="CA-official-release",
    loc="https://newsonair.gov.in/southern-air-command-of-indian-air-force-conducts-high-tempo-joint-maritime-exercise-kalari-leap",
    snip="Southern Air Command of the Indian Air Force has successfully conducted a high-tempo joint maritime exercise, named Kalari Leap",
    tr="see P2-Q020")
add(2, 29, m="M1", e="Verified", ans="Sibi George", imm="unknown current-affairs compilation",
    seed="MEA press release, 20 Mar 2026: '9th India-Italy Foreign Office Consultations'", el="main-text", fam="CA-official-release",
    loc="https://www.mea.gov.in/press-releases.htm?dtl/40948/9th_IndiaItaly_Foreign_Office_Consultations_March_20_2026",
    snip="The 9th India-Italy Foreign Office Consultations (FOC) were held in New Delhi on 20 March 2026. The Indian delegation was led by Shri Sibi George",
    tr="second sentence of the release -> MCQ",
    leads="a daily CA quiz PDF (24 Mar 2026) asks the venue of the same event - CA quiz banks track the same releases")
add(2, 30, m="M1", e="Verified", ans="Nashik",
    imm="PYQ bank: identical question (same stem, same four cities) on challengerapp.in (indexed Mar 2025) and ixambee 'ESIC' set - an earlier exam question re-used",
    seed="PIB release 18 Feb 2022 (PRID 1799305): India's first BSL-3 mobile laboratory inaugurated in Nashik", el="back-of-chapter question", fam="PYQ-bank ; CA-official-release",
    loc="https://www.challengerapp.in/questions/where-was-the-first-biosafety-level-3-bsl-3-containment-mobile-laboratory-inaugurated-in-february-2022-to-strengthen-the-healthcare-infrastructure-of-south-asia-67d7caca8faa514fb5bc1832",
    snip="Where was the first Biosafety Level-3 (BSL-3) Containment Mobile Laboratory inaugurated in February 2022 to strengthen the healthcare infrastructure of South Asia?",
    tr="none - verbatim, options reordered", leads="find the original exam (2022-23 SSC/Railway/state paper) that first carried it")
add(2, 12, m="M1", e="Verified", ans="Japan Aerospace Exploration Agency (JAXA)",
    imm="PYQ: SSC JE (Electrical) CBT-1, 29 Oct 2020 evening shift - identical stem and the same four agencies (incl. the 'Centre national detudes spatiales' spelling)",
    seed="general space GK", el="back-of-chapter question", fam="PYQ-SSC",
    loc="https://www.examrace.com/JE/Electrical-Past-Papers/SSC/SSC-JE-EE-Previous-Paper-Held-on-29-Oct-2020-Evening-Part-2.html",
    snip="Which of the following space agencies uses a spacecraft named Hayabusa? ... Centre national detudes spatiales (CNES)",
    tr="none - verbatim, options reordered")
add(2, 17, m="M1", e="Verified", ans="Independent segment",
    imm="PYQ / test bank: identical question on Testbook 'Global Positioning Systems MCQ' and in an agricultural-engineering model paper",
    seed="standard GPS description (space, control, user segments)", el="back-of-chapter question", fam="PYQ-bank",
    loc="https://testbook.com/objective-questions/mcq-on-global-positioning-systems--6458a445cc3dab39ce1a1c11",
    snip="Which of the following is not a segment of Global Positioning System? ... Independent segment",
    tr="none - verbatim", leads="identify the original exam on Testbook's question page")
add(2, 9, m="M1", e="Verified", ans="High surface to volume ratio",
    imm="Sanfoundry · 1000 Nanotechnology MCQs · 'Nanotribology' set, Q2 - identical stem and the same four options",
    seed="same as immediate", el="back-of-chapter question", fam="QB-Sanfoundry",
    loc="https://sanfoundry.com/nanotechnology-questions-answers-nanotribology",
    snip="Why are problems of friction and wear more critical in case of nanodevices? a) High surface to volume ratio b) Good conductor of electricity c) Lubrication is impossible d) Surface topology",
    tr="none - verbatim", leads="check the other nano / robotics / AI / database questions against Sanfoundry sets")

# ---- Paper 2, Part B ------------------------------------------------------------------------
add(2, 55, m="M1", e="Verified", ans="Rs 121",
    imm="R.S. Aggarwal · Quantitative Aptitude (S. Chand) · chapter 'Compound Interest' · exercise (also IndiaBIX CI Q1) - identical wording and numbers",
    seed="same as immediate", el="exercise", fam="QB-RS-Aggarwal",
    loc="https://edurev.in/question/488070/A-bank-offers-5--compound-interest-calculated-on-h",
    snip="A bank offers 5% compound interest calculated on half-yearly basis. A customer deposits Rs. 1600 each on 1st January and 1st July of a year.",
    tr="none - verbatim; distractor Rs 120 replaced by Rs 124", leads="page number in the printed book to be read from the user's copy")
add(2, 56, m="M2", e="Verified", ans="4 years",
    imm="R.S. Aggarwal · Quantitative Aptitude · 'Compound Interest' exercise: 'The least number of complete years in which a sum of money put out at 20% compound interest will be more than doubled'",
    seed="same as immediate", el="exercise", fam="QB-RS-Aggarwal",
    loc="https://www.shaalaa.com/question-bank-solutions/the-least-number-of-complete-years-in-which-a-sum-of-money-put-out-at-20-compound-interest-will-be-more-than-double-is_108254",
    snip="The least number of complete years in which a sum of money put out at 20% compound interest will be more than doubled is",
    tr="rate changed 20% -> 25% (answer stays 4)")
add(2, 97, m="M3", e="Verified", ans="10.25%",
    imm="R.S. Aggarwal · Quantitative Aptitude · 'Simple Interest' exercise ('An automobile financier claims to be lending money at simple interest, but he includes the interest every six months ... 10% ... effective rate 10.25%')",
    seed="same as immediate", el="exercise", fam="QB-RS-Aggarwal",
    loc="https://www.indiabix.com/aptitude/simple-interest/discussion-518",
    snip="An automobile financier claims to be lending money at simple interest, but he includes the interest every six months for calculating the principal.",
    tr="financier -> moneylender lending Rs 100; same 10% / half-yearly / 10.25% structure and same option set (10, 10.25, 10.5, 10.75)",
    leads="exact 'moneylender lends Rs 100' wording not found in print")
add(2, 75, m="M3", e="Probable", ans="Rs. 7200 (as printed: total SI 1260 over 3 years)",
    imm="R.S. Aggarwal-type 'A man invested 1/3 of his capital at 7%; 1/4 at 8% and the remainder at 10%. If his annual income is Rs 561, the capital is' family",
    seed="same as immediate", el="exercise", fam="QB-RS-Aggarwal",
    loc="https://www.doubtnut.com/qna/3953545",
    snip="A man invested 1/3 of his capital at 7%; 1/4 at 8% and the remainder at 10%. If his annual income is Rs. 561, the capital is",
    tr="fractions, rates and time changed; exact 5%/6%/8% version not found",
    log="exact-phrase web search: no hit for the 1/2-1/3-rest at 5/6/8 version")

# ---- Paper 1, Part B: article / amendment questions checked against the bare Constitution text -------------
UBIQ = "not attributable: the same fact-question appears in every polity MCQ bank (Laxmikanth-derived); no single bank can be proven as the immediate source"
def coi(n, ans, art, line, snip, m="M2", tr="bare-text provision turned into a 'which Article / what is' MCQ", leads=None, e="Verified"):
    d = dict(m=m, e=e, ans=ans, imm=UBIQ, seed=COI + " · " + art + " · bare text", el="main-text", fam="Constitution-bare-text",
             loc=LIB + "govt-of-india/constitution-of-india/2024-05-01/english/all/coi.txt line %d (legislative.gov.in PDF)" % line, snip=snip, tr=tr)
    if leads: d["leads"] = leads
    add(1, n, **d)

coi(51, "Article 44", "Part IV · Art. 44", 2462, "44. Uniform civil code for the citizens.—The State shall endeavour to secure for the citizens a uniform civil code", m="M1", tr="stem repeats the article's wording almost verbatim")
coi(53, "Article 352", "Part XVIII · Art. 352", 11815, "352. Proclamation of Emergency.—(1) If the President is satisfied that a grave emergency exists")
coi(56, "69th Amendment", "Part VIII · Art. 239AA (inserted by the 69th Amendment Act, 1991)", 7035, "commencement of the Constitution (Sixty-ninth Amendment) Act, 1991, the Union territory of Delhi shall be called the National Capital Territory")
coi(59, "44th Amendment", "Part XVIII · Art. 352 footnote", 11845, "Subs. by the Constitution (Forty-fourth Amendment) Act, 1978, s. 37, for \"internal disturbance\"",
    tr="the stem is printed REVERSED ('internal disturbance' in place of 'armed rebellion'); the intended fact is the 44th Amendment substituting 'armed rebellion' for 'internal disturbance'")
coi(60, "Article 315", "Part XIV · Art. 315", 10225, "315. Public Service Commissions for the Union and for the States.—(1) ... there shall be a Public Service Commission for the Union")
coi(61, "If the Rajya Sabha passes a resolution under Article 249", "Part XI · Art. 249", 8687, "if the Council of States has declared by resolution supported by not less than two-thirds of the members present and voting")
coi(69, "Article 249", "Part XI · Art. 249", 8687, "249. Power of Parliament to legislate with respect to a matter in the State List in the national interest", m="M1", tr="article heading used as the stem; duplicate fact of P1-Q061")
coi(66, "Article 17", "Part III · Art. 17", 1772, "17. Abolition of Untouchability.—\"Untouchability\" is abolished and its practice in any form is forbidden", m="M1", tr="article heading used as the stem")
coi(70, "5 years", "Part V · Art. 67", 2858, "67. Term of office of Vice-President.—The Vice-President shall hold office for a term of five years")
coi(71, "30 years", "Part VI · Art. 173(b)", 5379, "173. Qualification for membership of the State Legislature ... in the case of a seat in the Legislative Council, not less than thirty years of age")
coi(73, "Article 194", "Part VI · Art. 194", 5787, "194. Powers, privileges, etc., of the Houses of Legislatures and of the members and committees thereof")
coi(82, "Subject to provisions of the Constitution and rules of procedure of the House", "Part VI · Art. 194(1)", 5787,
    "(1) Subject to the provisions of this Constitution and to the rules and standing orders regulating the procedure of the Legislature, there shall be freedom of speech", m="M1", tr="clause (1) copied into the correct option")
coi(77, "Procedural irregularity of parliamentary proceedings", "Part V · Art. 122(1)", 4149,
    "The validity of any proceedings in Parliament shall not be called in question on the ground of any alleged irregularity of procedure", m="M2",
    tr="clause (1) -> MCQ; distractors (substantive illegality, constitutional violation) come from the Raja Ram Pal (2007) line of cases")
coi(79, "Article 161", "Part VI · Art. 161", 5006, "161. Power of Governor to grant pardons, etc., and to suspend, remit or commute sentences in certain cases")
coi(81, "Article 243ZD", "Part IXA · Art. 243ZD", 8104, "243ZD. Committee for district planning.—(1) There shall be constituted in every State at the district level a District Planning Committee to consolidate the plans prepared by the Panchayats and the Municipalities",
    m="M1", tr="clause (1) paraphrased in the stem ('consolidate' -> 'integrate')")
coi(84, "Article 143", "Part V · Art. 143", 4669, "143. Power of the President to consult the Supreme Court.—(1) If at any time it appears to the President that a question of law or fact has arisen", m="M1", tr="heading + 'question of law or fact' reused in the stem")
coi(88, "Article 240", "Part VIII · Art. 240", 7265, "240. Power of President to make regulations for certain Union territories.—(1) The President may make regulations for the peace, progress and good government of the Union territory of—(a) the Andaman and Nicobar Islands", m="M1",
    tr="'peace ... and good government' lifted from clause (1)")
coi(92, "Six months and six weeks", "Part V · Art. 123(2)(a) read with Art. 85(1)", 4170, "shall cease to operate at the expiration of six weeks from the reassembly of Parliament",
    tr="derived fact (6 months maximum gap + 6 weeks); the Hindi stem mistranslates 'ordinance' as अधिनियम")
coi(93, "Article 101", "Part V · Art. 101", 3549, "101. Vacation of seats.—(1) No person shall be a member of both Houses of Parliament", m="M1", tr="article heading used as the stem")
coi(96, "The Parliament", "Part VI · Art. 169", 5211, "169. Abolition or creation of Legislative Councils in States.—(1) ... Parliament may by law provide for the abolition of the Legislative Council of a State ... or for the creation of such a Council")
coi(80, "Proportional representation", "Part V · Art. 80(4)", 3161, "shall be elected by the elected members of the Legislative Assembly of the State in accordance with the system of proportional representation by means of the single transferable vote", m="M1",
    tr="clause (4) -> MCQ (answer line is printed in the paper file)")
coi(94, "The Directive Principles", "Part IV · Art. 38", 2366, "38. State to secure a social order for the promotion of welfare of the people", m="M3", tr="standard textbook inference (welfare state <- DPSP)")
coi(65, "Parliament by ordinary law (Art. 82: 'such authority and in such manner as Parliament may by law determine'); the bank key may be 'Delimitation Commission'", "Part V · Art. 82", 3231,
    "the allocation of seats in the House of the People to the States ... shall be readjusted by such authority and in such manner as Parliament may by law determine", m="M3",
    tr="two defensible options (Parliament by law / Delimitation Commission); official key not available", leads="check the official ESB answer key for this item")

# ---- History / science items verified in ENGLISH NCERT text (read in session 1; the English copies were then deleted at the
#      user's request - the local ncert/ library holds the HINDI editions; locations to be repointed in the NCERT phase) ----
HIS12_2 = "NCERT · Themes in Indian History Part II · Class 12 · English (2026-27 reprint read); local Hindi edition = ncert/Class 12/History/lhhs2-*"
HIS12_3E = "NCERT · Themes in Indian History Part III · Class 12 · English (2026-27 reprint read); local Hindi edition = ncert/Class 12/History/lhhs3-*"
BIO12 = "NCERT · Biology · Class 12 · English (2026-27 reprint read); local Hindi edition in ncert/Class 12/Biology"
PHY12 = "NCERT · Physics Part II · Class 12 · English (2026-27 reprint read); local Hindi edition in ncert/Class 12/Physics"
POL11 = "NCERT · Indian Constitution at Work · Class 11 · English (2026-27 reprint read); local Hindi edition in ncert/Class 11/Political Science"
def ncx(p, n, m, ans, seed, url, snip, tr, el="main-text", fam="NCERT-History-12", leads=None):
    d = dict(m=m, e="Verified", ans=ans, imm="unknown (no intermediate bank identified yet)", seed=seed, el=el, fam=fam,
             loc=url + " (English edition text read; confirm page in local Hindi PDF)", snip=snip, tr=tr)
    if leads: d["leads"] = leads
    add(p, n, **d)

ncx(1, 8, "M1", "Dara Shikoh", HIS12_2 + " · Ch 5 'Through the Eyes of Travellers' · box on Francois Bernier · side-box",
    "https://ncert.nic.in/textbook/pdf/lehs201.pdf", "closely associated with the Mughal court, as a physician to Prince Dara Shukoh, the eldest son of Emperor Shah Jahan",
    "box sentence -> MCQ", el="side-box")
ncx(1, 16, "M1", "1565", HIS12_2 + " · Ch 7 'An Imperial Capital: Vijayanagara' · chapter opening · main-text",
    "https://ncert.nic.in/textbook/pdf/lehs203.pdf", "In 1565 the city was sacked and subsequently deserted.", "sentence -> year MCQ")
ncx(1, 14, "M2", "Pie charts", HIS12_2 + " · Ch 6 'Bhakti-Sufi Traditions' · concluding section on sources · main-text",
    "https://ncert.nic.in/textbook/pdf/lehs202.pdf", "historians draw on a variety of sources to reconstruct histories of religious traditions – these include sculpture, architecture, stories about religious preceptors",
    "list of sources -> 'NOT a source' MCQ with an absurd distractor")
ncx(1, 22, "M1", "Austerity and distance from worldly power", HIS12_2 + " · Ch 6 'Bhakti-Sufi Traditions' · Chishti section · main-text",
    "https://ncert.nic.in/textbook/pdf/lehs202.pdf", "A major feature of the Chishti tradition was austerity, including maintaining a distance from worldly power.",
    "stem copies 'A major feature of the Chishti tradition' verbatim")
ncx(1, 5, "M2", "Nirguna = formless God; Saguna = anthropomorphic forms with attributes", HIS12_2 + " · Ch 6 · section on classifying bhakti traditions · main-text",
    "https://ncert.nic.in/textbook/pdf/lehs202.pdf", "classify bhakti traditions into two broad categories: saguna (with attributes) and nirguna (without attributes)",
    "definition pair -> distinction MCQ")
ncx(1, 41, "M1", "1526", HIS12_2 + " · Ch 8 'Peasants, Zamindars and the State' · timeline 'Landmarks in the History of the Mughal Empire' · table",
    "https://ncert.nic.in/textbook/pdf/lehs204.pdf", "1526 Babur defeats Ibrahim Lodi, the Delhi Sultan, at Panipat, becomes the first Mughal emperor",
    "timeline entry -> year MCQ", el="table", leads="also Ch 7 timeline: 'Establishment of the Mughal empire by Babur (1526)'")
ncx(1, 19, "M1", "1793", HIS12_3E + " · Ch 9 'Colonialism and the Countryside' · §1 Bengal and the zamindars · main-text",
    "https://ncert.nic.in/textbook/pdf/lehs301.pdf", "The Permanent Settlement had come into operation in 1793.", "sentence -> year MCQ")
ncx(1, 40, "M1", "Yeomen farmers and rich landowners", HIS12_3E + " · Ch 9 · §1 · main-text",
    "https://ncert.nic.in/textbook/pdf/lehs301.pdf", "officials hoped, would lead to the emergence of a class of yeomen farmers and rich landowners who would have the capital and enterprise",
    "'officials hoped' -> 'British officials expected'")
ncx(1, 12, "M3", "Allocate a fixed portion of land for indigo under European planters", HIS12_3E + " · Ch 11 'Mahatma Gandhi and the Nationalist Movement' · §1 · main-text",
    "https://ncert.nic.in/textbook/pdf/lehs303.pdf", "approached by a peasant from Champaran in Bihar, who told him about the harsh treatment of peasants by British indigo planters",
    "NCERT names indigo planters; the 'tinkathia' term is NOT in NCERT - it was added from a standard reference", leads="find the book that uses 'tinkathia' (Spectrum / India's Struggle for Independence)")
ncx(1, 68, "M1", "Pandit Jawaharlal Nehru", HIS12_3E + " · Ch 12 'Framing the Constitution' · main-text",
    "https://ncert.nic.in/textbook/pdf/lehs304.pdf", "It was Nehru who moved the crucial \"Objectives Resolution\"", "sentence -> MCQ",
    leads="also Indian Constitution at Work (Class 11) Ch 1 box 'Main points of the Objectives Resolution'")
ncx(1, 90, "M1", "Right to Constitutional Remedies", POL11 + " · Ch 2 'Rights in the Indian Constitution' · §Right to constitutional remedies · main-text",
    "https://ncert.nic.in/textbook/pdf/keps202.pdf", "the right to constitutional remedies as 'heart and soul of the Constitution'", "quote -> MCQ (answer line printed in the paper file)",
    fam="NCERT-Polity-11")
ncx(1, 54, "M2", "State autonomy", POL11 + " · Ch 7 'Federalism' · section on Article 356 · main-text",
    "https://ncert.nic.in/textbook/pdf/keps207.pdf", "most controversial articles in the Constitution is Article 356", "controversy over Art 356 -> 'challenge to state autonomy'",
    fam="NCERT-Polity-11")
ncx(2, 31, "M1", "Hind II", BIO12 + " · Ch 9 'Biotechnology: Principles and Processes' · §9.2.1 Restriction enzymes · main-text",
    "https://ncert.nic.in/textbook/pdf/lebo109.pdf", "The first restriction endonuclease–Hind II, whose functioning depended on a specific DNA nucleotide sequence",
    "sentence -> MCQ", fam="NCERT-Biology-12")
ncx(2, 37, "M2", "Cut DNA at specific nucleotide sequences", BIO12 + " · Ch 9 · §9.2.1 · main-text",
    "https://ncert.nic.in/textbook/pdf/lebo109.pdf", "Hind II always cut DNA molecules at a particular point by recognising a specific sequence of six base pairs",
    "function -> MCQ", fam="NCERT-Biology-12")
ncx(2, 5, "M2", "Can replicate independently within bacterial cells", BIO12 + " · Ch 9 · §9.2.3 Cloning vectors · main-text",
    "https://ncert.nic.in/textbook/pdf/lebo109.pdf", "replicate within bacterial cells independent of the control of chromosomal DNA",
    "property -> 'why used as vectors' MCQ", fam="NCERT-Biology-12")
ncx(2, 49, "M1", "To identify cells that have taken up foreign DNA", BIO12 + " · Ch 9 · §9.2.3 (ii) Selectable marker · main-text",
    "https://ncert.nic.in/textbook/pdf/lebo109.pdf", "selectable marker, which helps in identifying and eliminating non-transformants and selectively permitting the growth of the transformants",
    "definition -> MCQ", fam="NCERT-Biology-12")
ncx(2, 16, "M1", "Total internal reflection", PHY12 + " · Ch 9 'Ray Optics' · §9.4 Total internal reflection · (ii) Optical fibres · main-text",
    "https://ncert.nic.in/textbook/pdf/leph201.pdf", "Optical fibres ... undergoes repeated total internal reflections along the length of the fibre",
    "application -> MCQ; stem keeps 'In ray optics'", fam="NCERT-Physics-12")

add(2, 23, m="M1", e="Verified", ans="Lithography",
    imm="Sanfoundry · 1000 Nanotechnology MCQs · Q2 (same four options); also reproduced in a Doon University sample paper (2025)",
    seed="same as immediate", el="back-of-chapter question", fam="QB-Sanfoundry",
    loc="https://sanfoundry.com/1000-nanotechnology-questions-answers ; https://doonuniversity.ac.in/admin/assets/uploads/sample_papers/20250416135058e8ace88ef4.pdf",
    snip="Which technique is commonly used for the fabrication of nanoparticles? a) Sedimentation b) Filtration c) Distillation d) Lithography",
    tr="none - verbatim, options reordered")
add(2, 50, m="M1", e="Probable", ans="Cyber criminals",
    imm="Vision IAS value-added material 'Basics of Cyber Security' (direct download returns 403; text seen in the search index)",
    seed="same as immediate", el="summary/key-points", fam="Coaching-VisionIAS",
    loc="https://cdn.visionias.in/value_added_material/63b0a-basics-of-cyber-security_economy.pdf",
    snip="Cyber Criminals: Seeking commercial gain from hacking banks and financial institutions as well as phishing scams and computer ransomware.",
    tr="definition list -> 'which type of cyber actor' MCQ; the distractors are the same list's other heads",
    leads="user to download this PDF in a browser; likely also seeds other security-folder questions")
add(2, 7, m="M3", e="Hypothesis", ans="Vienna Convention (1988)", imm="unknown",
    seed="UN Convention against Illicit Traffic in Narcotic Drugs and Psychotropic Substances, 1988", el="main-text", fam="-", loc="-", snip="-", tr="-",
    log="exact-stem web search: no printed match; standard AML fact")

add(2, 41, m="M2", e="Verified", ans="Eliminate data redundancy",
    imm="PYQ: BELTRON (Bihar) Programmer, 1 Oct 2023 official paper - same stem 'What is the primary goal of normalization in database design?' (on Testbook)",
    seed="same as immediate", el="back-of-chapter question", fam="PYQ-bank",
    loc="https://testbook.com/question-answer/what-is-the-primary-goal-of-normalization-in-datab--6846847e4dd4685a47915cea",
    snip="What is the primary goal of normalization in database design? ... 4. To eliminate data redundancy",
    tr="'In software engineering,' prefixed; three distractors replaced")

NIRTH = "ICMR-RMRCT/NIRTH Jabalpur · Chakma T et al., 'Health and Nutrition Profile of Tribals of Madhya Pradesh and Chhattisgarh', Proceedings of National Symposium on Tribal Health (2006) · English"
add(1, 30, m="M1", e="Verified", ans="Maize and coarse millets", imm="unknown (likely an MP-GK book quoting this paper)",
    seed=NIRTH + " · section 'Bharias' · p.202 · main-text", el="main-text", fam="MP-tribal-research",
    loc="https://www.nirth.res.in/publications/nsth/26.T.Chakma.pdf",
    snip="Maize consists the staple diet along with coarse millets like Jowar, Kodo and Kutki, which are consumed in the form of 'Pej'.",
    tr="sentence -> MCQ; correct option reuses 'maize ... coarse millets'", leads="the same paper also seeds P1-Q035 - check MP GK books that copy it")
add(1, 35, m="M1", e="Verified", ans="Dindori", imm="unknown",
    seed=NIRTH + " · section 'Baigas' · p.200 · main-text", el="main-text", fam="MP-tribal-research",
    loc="https://www.nirth.res.in/publications/nsth/26.T.Chakma.pdf",
    snip="the biggest concentration of this oldest aboriginal tribe is in the 'Baigachak' area of Dindori tehsil (now Dindori district) of Mandla district",
    tr="'biggest concentration' -> 'largest concentration'; distractors Mandla/Balaghat/Shahdol are the paper's own list of Baiga districts")

# ---- merge sub-agent findings (files _tools/findings_p1a.py, _p1b, _p2a, _p2b); main-file entries win ----
import importlib.util as _ilu, os as _os
def _merge():
    here = _os.path.dirname(_os.path.abspath(__file__))
    for name in ("findings_p1a.py", "findings_p1b.py", "findings_p2a.py", "findings_p2b.py"):
        fp = _os.path.join(here, name)
        if not _os.path.exists(fp):
            continue
        spec = _ilu.spec_from_file_location(name[:-3], fp)
        mod = _ilu.module_from_spec(spec)
        spec.loader.exec_module(mod)
        def _add(p, n, **kw):
            if (p, n) not in F:
                F[(p, n)] = kw
        mod.register(_add)
_merge()

# ---- NCERT-phase results (files _tools/ncert_*.py, see ncert_brief.md) applied on top ----
NCERT_NOTES = {}
def _merge_ncert():
    here = _os.path.dirname(_os.path.abspath(__file__))
    for name in sorted(x for x in _os.listdir(here) if x.startswith("ncert_") and x.endswith(".py")):
        spec = _ilu.spec_from_file_location(name[:-3], _os.path.join(here, name))
        mod = _ilu.module_from_spec(spec)
        spec.loader.exec_module(mod)
        def _nc(p, n, mode, **kw):
            key = (p, n)
            NCERT_NOTES[key] = dict(mode=mode, **kw)
            f = F.get(key)
            if f is None:
                return
            if mode == "none":
                if kw.get("note"):
                    f["log"] = (f.get("log", "") + " | NCERT pass (local library): no seed - " + kw["note"]).strip(" |")
                return
            if mode == "confirm":
                for k in ("seed", "loc", "snip"):
                    if kw.get(k):
                        if f.get(k):
                            f["leads"] = (f.get("leads", "") + " | English-edition %s: %s" % (k, str(f[k])[:160])).strip(" |")
                        f[k] = kw[k]
                if kw.get("m"):
                    f["m"] = kw["m"]
                if kw.get("e"):
                    f["e"] = kw["e"]
            elif mode == "upgrade" and (
                    f.get("e") == "Verified" and f.get("m", "M9")[:2] in ("M1", "M2", "M3")
                    and kw.get("m", "M9")[:2] >= f.get("m", "M9")[:2]):
                # NCERT seed is not better than an existing verified seed -> keep it as a lead only
                f["leads"] = (f.get("leads", "") + " | also in NCERT (%s): %s · %s" % (
                    kw.get("m", "?"), kw.get("seed", ""), kw.get("loc", ""))).strip(" |")
                return
            elif mode == "upgrade":
                old ="%s/%s: %s" % (f.get("m"), f.get("e"), str(f.get("seed", ""))[:120])
                imm_fam = (f.get("fam", "").split(";")[0].strip() or "-")
                for k in ("m", "e", "seed", "loc", "snip", "el", "tr"):
                    if kw.get(k):
                        f[k] = kw[k]
                f["fam"] = "%s ; %s" % (imm_fam, kw.get("fam", "NCERT"))
                f["leads"] = (f.get("leads", "") + " | before NCERT pass: " + old).strip(" |")
            if kw.get("note"):
                f["leads"] = (f.get("leads", "") + " | NCERT note: " + kw["note"]).strip(" |")
        mod.register(_nc)
_merge_ncert()
