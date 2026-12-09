# -*- coding: utf-8 -*-
# findings from sub-agent P2-A (security, policing, extremism, cyber, sci-tech, environment, economy)
# Testbook question ids are Mongo ObjectIds; ids with hex prefix >= 69f14a (approx. 29-Apr-2026) post-date the exam and are not treated as sources.
def register(add):
    add(2, 1, m="M2", e="Verified", ans="Eavesdropping",
        imm="Testbook Q&A 'Which of the following is a passive attack?' (options DoS / Replay / Masquerade / Traffic analysis), uploaded Jan 2026; no 'previously asked' line",
        seed="Stallings-style active/passive attack classification (passive = release of message contents/eavesdropping, traffic analysis; active = masquerade, replay, modification, DoS)",
        el="back-of-chapter question", fam="QB-Testbook ; textbook-Stallings",
        loc="https://testbook.com/question-answer/which-of-the-following-is-a-passive-attack--696e067eda903099d2b3014a",
        snip="Which of the following is a passive attack? 1. Denial of Service 2. Replay 3. Masquerade 4. Traffic analysis",
        tr="stem near-identical ('considered ... in cyber security' added); correct option Traffic analysis -> Eavesdropping, Replay -> Session Replay, DoS -> DDoS",
        log="exact-phrase stem search (no hit); include testbook/sanfoundry; 'session replay' passive attack search (only notes pages)")
    add(2, 14, m="M1", e="Verified", ans="Become twice",
        imm="Sarthaks eConnect / Doubtnut (coaching question bank, physics gravitation): 'Escape velocity on a planet is ve. If radius of the planet remains same and mass becomes 4 times, the escape velocity becomes'",
        seed="same as immediate (standard Class 11 gravitation MCQ; v_e = sqrt(2GM/R))", el="back-of-chapter question", fam="QB-Sarthaks/Doubtnut",
        loc="https://sarthaks.com/2227080/escape-velocity-planet-radius-planet-remains-same-becomes-times-escape-velocity-becomes ; https://www.doubtnut.com/qna/15835919",
        snip="Escape velocity on a planet is ve. If radius of the planet remains same and mass becomes 4 times, the escape velocity becomes (A) 4ve (B) 2ve (C) ve (D) 0.5 ve",
        tr="reworded; options rewritten as words (four times / eight times / unchanged / twice)",
        leads="NCERT seed to check: Class 11 Physics Ch 7/8 'Gravitation' section 'Escape speed'")
    add(2, 26, m="M2", e="Verified", ans="End-effector velocity to joint velocities",
        imm="Sanfoundry · Robotics MCQ Set 7 · Q5 (also in Sanfoundry Robotics Practice Tests)",
        seed="same as immediate", el="back-of-chapter question", fam="QB-Sanfoundry",
        loc="https://sanfoundry.com/robotics-mcq-set-7 ; https://test.sanfoundry.com/robotics-tests",
        snip="If J(q) is the Jacobian of a manipulator, Ve is the end effector velocity and vector q is the joint velocities, then which of the following equations are correct?",
        tr="equation-choice MCQ turned into 'Jacobian relates X to Y'; page itself bot-blocked, seen via search snippet",
        log="exact stem search (no hit); sanfoundry/testbook domain search -> Robotics Set 7")
    add(2, 21, m="M2", e="Verified", ans="Thailand, Myanmar, Laos",
        imm="PYQ: UGC-NET International and Area Studies Paper II, December 2006 (PDF on blogmedia.testbook.com)",
        seed="same as immediate (standard internal-security fact; UNODC: Golden Triangle where borders of Thailand, Laos and Myanmar meet)",
        el="back-of-chapter question", fam="PYQ-UGC-NET",
        loc="https://blogmedia.testbook.com/blog/wp-content/uploads/2022/07/international-and-area-studies-ugc-net-examination-question-paper-2-2006-december-a8dabd34.pdf",
        snip="Drug Trafficking is very common through the 'Golden Triangle' consisting of : (A) Afghanistan, Pakistan, Iran. (B) China, India, Pakistan.",
        tr="stem reworded with 'serious organized crime'; distractors replaced (Golden Crescent kept as India/Pakistan/Afghanistan)",
        log="testbook search: many Mains-answer pages; UGC-NET 2006 PDF snippet shows the MCQ")
    add(2, 32, m="M2", e="Verified", ans="Gap between people who have access to digital technologies and those who do not",
        imm="Testbook Q&A 'In discussions on information technology, the term \"digital divide\" refers to a gap ... Which of the following best defines the digital divide?' (uploaded Apr 2026, pre-exam)",
        seed="same as immediate", el="back-of-chapter question", fam="QB-Testbook",
        loc="https://testbook.com/question-answer/in-discussions-on-information-technology-the-term--69d95fdb0d9bb9a6afbd024b",
        snip="In discussions on information technology, the term \"digital divide\" refers to a gap that can affect governance, education, and citizen participation.",
        tr="'information technology' -> 'science policy'; distractors replaced")
    add(2, 38, m="M2", e="Verified", ans="fossil fuels",
        imm="Testbook COP28 MCQs (e.g. PYQ CDS-II 01-Sep-2024 'Which one of the following resolutions in the final agreement reached at COP28...' answer 'Fossil fuel phase-out')",
        seed="UNFCCC decision 1/CMA.5 (First Global Stocktake, Dubai 2023) para 28(d): 'Transitioning away from fossil fuels in energy systems'",
        el="main-text", fam="PYQ-CDS ; CA-official-release",
        loc="https://testbook.com/question-answer/which-one-of-the-following-resolutions-in-the-fina--66d7c8a8ae9512e1b42ec18c ; https://unfccc.int/documents/637073",
        snip="Which one of the following resolutions in the final agreement reached at COP28 is associated with the target of achieving 'Net Zero by 2050'?",
        tr="stem copies the GST wording 'transition away from ... in energy systems' as a fill-in-the-blank",
        leads="UNFCCC GST text not fetched in this pass")
    add(2, 44, m="M2", e="Verified", ans="NavIC (Navigation with Indian Constellation)",
        imm="Testbook Q&A 'The independent, Indian Satellites based positioning system is ____.' (uploaded Dec 2025; options NavIC / GAGAN / GPS / AIPS)",
        seed="same as immediate", el="back-of-chapter question", fam="QB-Testbook",
        loc="https://testbook.com/question-answer/the-independent-indian-satellites-based-positioni--695418bfe94a254009fdae6d",
        snip="The independent, Indian Satellites based positioning system is ________. 1. NavIC (Navigation with Indian Constellation) 2. GAGAN (GPS Aided Geo Augmented Navigation)",
        tr="first two options verbatim; GPS/AIPS replaced by CARTOSAT-3 and IRNSS-1A; 'indigenous' added")
    add(2, 28, m="M1", e="Verified", ans="They are in continuous free fall toward Earth.",
        imm="Docsity 'Astronomy and Space Science Final Exam Test Bank 2025/2026 (190 multiple choice questions)' Q30 (page bot-blocked; search snippet shows stem and first two options)",
        seed="same as immediate; Testbook gravity/weightlessness MCQs carry the same explanation ('continuous free-fall around the Earth')",
        el="back-of-chapter question", fam="QB-Docsity-testbank",
        loc="https://www.docsity.com/en/docs/astronomy-and-space-science-final-exam-test-bank-20252026-190-multiple-choice-questions-1/20730174/",
        snip="Question 30 Which of the following best explains why astronauts experience weightlessness in orbit? A. There is no gravity in space. B. They are in free fall ...",
        tr="stem verbatim; options reordered (full option list not seen)")
    add(2, 43, m="M3", e="Verified", ans="Rational agent model",
        imm="Sanfoundry AI MCQs 'Intelligent Agents & Environment - 1' (explanation text) ; same definition in EduRev 'Intelligent Agents' notes",
        seed="Russell & Norvig, AIMA Ch 2 'Intelligent Agents' §2.2 definition of a rational agent",
        el="main-text", fam="QB-Sanfoundry ; textbook-AIMA",
        loc="https://sanfoundry.com/artificial-intelligence-mcqs-intelligent-agents-environment-1 ; https://edurev.in/t/495878/data-science-intelligent-agents",
        snip="For each possible percept sequence, a rational agent should select an action that is expected to maximize its performance measure",
        tr="AIMA definition turned into 'which concept' MCQ; distractors are other AI topics",
        log="exact stem search (no hit); sanfoundry/testbook domain search")
    add(2, 6, m="M4", e="Verified", ans="KYC Norms",
        imm="unknown; nearest: Testbook Q&A (Mar 2026) 'Banks and financial institutions play a crucial preventive role in anti-money laundering systems...' answer KYC norms",
        seed="RBI Master Direction - Know Your Customer (KYC) Direction, 2016 under PMLA 2002", el="main-text", fam="QB-Testbook ; CA-official-release",
        loc="https://testbook.com/question-answer/banks-and-financial-institutions-play-a-crucial-pr--69c506ffd9166dac0316f674",
        snip="KYC norms are essential for verifying the identity of clients.",
        tr="-", log="exact stem search firecrawl (0 hits); testbook domain search KYC/AML/Basel/SWIFT (topic pages only)")
    add(2, 8, m="M4", e="Probable", ans="Coordinated bot networks spreading false narratives during communal tensions",
        imm="unknown (only Testbook hit is a 6af5b6 post-exam upload of this paper)",
        seed="-", el="-", fam="Coaching-internal-security",
        loc="https://edurev.in/test/34210/upsc-cyber-security-social-media-mcq-solutions",
        snip="Information Warfare encompasses operations aimed at gaining information superiority",
        tr="-", log="tinyfish search stem tokens 'Information Warfare' bot networks communal (EduRev UPSC cyber test, coaching notes; testbook 6af5b64a = this paper, ignored)")
    add(2, 3, m="M4", e="Verified", ans="It ensures that policing decisions are based on law and evidence, not party interests.",
        imm="unknown; nearest: Testbook Q&A (Mar 2026) 'In democratic governance, police neutrality is often discussed as a professional ideal...' (explanation: decisions based on evidence, fair procedures, rule of law)",
        seed="-", el="-", fam="QB-Testbook",
        loc="https://testbook.com/question-answer/in-democratic-governance-police-neutrality-is-oft--69c4f9d9d8cd8ff97e040f28",
        snip="It ensures that police decisions are made based on evidence, fair procedures, and adherence to the rule of law.",
        tr="same concept, different stem/options",
        leads="Testbook added a batch of conceptual policing/AML MCQs in Mar 2026 (ids 69c4.., 69c5..); possibly the same item-writer family as this paper",
        log="exact stem firecrawl (0); tinyfish 'political neutrality police democracy MCQ' (Testbook 69c4f9d9, MIT Marx 'Democratic Policing')")
    add(2, 47, m="M2", e="Verified", ans="Agricultural development and rehabilitation of the economy.",
        imm="Testbook Q&A 'Which of the following was a primary objective of India's First Five Year Plan (1951-1956)?' (uploaded Oct 2025; options IT / Heavy industrialisation / Self-reliance in technology / Development of agriculture and transport)",
        seed="First Five Year Plan document (Planning Commission, 1951)", el="back-of-chapter question", fam="QB-Testbook ; NCERT-Economics-11",
        loc="https://testbook.com/question-answer/which-of-the-following-was-a-primary-objective-of--68e143c056f13276178aeeed",
        snip="Which of the following was a primary objective of India's First Five Year Plan (1951-1956)? ... 2. Heavy industrialisation",
        tr="stem near-identical; correct option reworded; 'heavy industry' distractor kept, others replaced",
        leads="NCERT seed to check: Class 11 Economics 'Indian Economic Development' Ch 2 'Indian Economy 1950-1990' section 'Goals of Five Year Plans'")
    add(2, 36, m="M2", e="Verified", ans="Mahatma Gandhi National Rural Employment Guarantee Act (MGNREGA)",
        imm="Testbook Q&A 'A programme for providing 100 days guaranteed wages to rural folk for their work is' (options PMAY / PMGSY / PMJDY / NREGA; uploaded Jun 2025)",
        seed="MGNREGA 2005 (Ministry of Rural Development)", el="back-of-chapter question", fam="QB-Testbook",
        loc="https://testbook.com/question-answer/a-programme-for-providing-100-days-guaranteed-wage--684b855e54676350a64ae6f9",
        snip="A programme for providing 100 days guaranteed wages to rural folk for their work is 1. PMAY 2. PMGSY 3. PMJDY 4. NREGA",
        tr="reworded stem; PMAY and PMJDY kept, PMGSY replaced by Make in India; options expanded to full names",
        leads="NCERT seed to check: Class 11 Economics 'Indian Economic Development' Ch 7 'Employment' / Ch 4 'Poverty' MGNREGA box")
    add(2, 15, m="M4", e="Verified", ans="Abolition or drastic reduction of industrial licensing requirements.",
        imm="unknown; nearest Testbook Q&A 'Which of the following policy reforms in 1991 significantly reduced the industrial licensing requirements...' (Oct 2025)",
        seed="-", el="-", fam="QB-Testbook ; NCERT-Economics-11",
        loc="https://testbook.com/question-answer/which-of-the-following-policy-reforms-in-1991-sign--68de108c9ccfc54af8ca63c5",
        snip="This policy significantly reduced the industrial licensing requirements",
        tr="-", leads="NCERT seed to check: Class 11 Economics 'Indian Economic Development' Ch 3 'Liberalisation, Privatisation and Globalisation' section 'Deregulation of Industrial Sector'",
        log="testbook domain search 1991 reforms industrial licensing (several topic MCQs, none same stem; 6a.. ids post-exam ignored)")
    add(2, 42, m="M2", e="Probable", ans="A genome editing tool derived from bacterial immune systems.",
        imm="Test Bank for Pierce, 'Genetics: A Conceptual Approach' 7th ed. (Studocu upload): 'Which of the following best describes the CRISPR-Cas9 system?' (also Quizlet 'Gene Therapy Concepts Practice Test')",
        seed="same as immediate", el="back-of-chapter question", fam="QB-textbook-testbank",
        loc="https://www.studocu.com/hk/document/the-university-of-hong-kong/biological-sciences-laboratory-course/test-bank-for-genetics-a-conceptual-approach-7th-ed-nclex-focus/149999281 ; https://quizlet.com/test-questions/gene-therapy-concepts-practice-test-2af9123b-2550-4422-a04f-9ad5a8060e9f",
        snip="Which of the following best describes the CRISPR-Cas9 system? A) A technique used for amplifying DNA. B) A gene-editing tool that allows precise ...",
        tr="stem verbatim; options only partly seen (snippet), distractors appear rewritten",
        leads="CRISPR not in NCERT Biology 12; no NCERT seed expected")
    add(2, 4, m="M4", e="Verified", ans="Reducing nutrient runoff from agriculture and sewage.", imm="unknown",
        seed="-", el="-", fam="QB-Testbook", loc="https://testbook.com/question-answer/which-of-the-following-best-describes-eutrophicati--68da22ad9f68f7b5316a64e7",
        snip="eutrophication is the runoff of fertilizers, sewage, and industrial waste containing high levels of nitrogen and phosphorus",
        tr="-", leads="NCERT seed to check: Class 12 Biology (old) Ch 16 'Environmental Issues' section 16.2.2 Eutrophication",
        log="firecrawl exact stem (0); tinyfish testbook/sanfoundry eutrophication root cause (topic MCQs only)")
    add(2, 19, m="M4", e="Probable", ans="Implementing integrated watershed management with reforestation, pollution controls, and water-efficient practices.",
        imm="unknown", seed="-", el="-", fam="-", loc="https://testbook.com/objective-questions/mcq-on-watershed-management--5eea6a1139140f30f369ea1f",
        snip="-", tr="-", log="firecrawl exact 'sustainable management of a degraded watershed' (0); tinyfish testbook watershed MCQs (topic only)")
    add(2, 39, m="M4", e="Probable", ans="It prevents contamination of surface and groundwater by industrial effluents.",
        imm="unknown", seed="CPCB ZLD directions for grossly polluting industries (not fetched)", el="-", fam="-", loc="-", snip="-", tr="-",
        log="firecrawl ZLD MCQ search (industry pages, FB quiz); tinyfish testbook ZLD (topic only)")
    add(2, 45, m="M4", e="Probable", ans="Carbon footprint and climate change", imm="unknown", seed="-", el="-", fam="-", loc="-", snip="-", tr="-",
        log="firecrawl exact phrase 'increasing energy consumption of large data centers and cryptocurrency mining' (0); tinyfish testbook data centres/crypto mining (unrelated)")
    add(2, 40, m="M4", e="Verified", ans="Ministry of Environment, Forest and Climate Change",
        imm="unknown; many Testbook NBA items (chairman, year) state 'statutory autonomous organization under the Ministry of Environment, Forests and Climate Change'",
        seed="Biological Diversity Act 2002 s.8; NBA website", el="-", fam="QB-Testbook",
        loc="https://testbook.com/question-answer/who-is-the-chairman-of-the-national-biodiversity-a--62c8163cd66b16726ccc03f2",
        snip="(NBA), a statutory autonomous organization under the Ministry of Environment, Forests, and Climate Change, in 2003.",
        tr="-", log="firecrawl exact with distractor ministries (0); tinyfish testbook NBA ministry (other NBA stems only)")
    add(2, 35, m="M4", e="Verified", ans="Dijkstra's Algorithm",
        imm="unknown (only exact-stem hit is Testbook 6af5b66b = post-exam upload of this paper, ignored); nearest Testbook 'Match LIST-I with LIST-II' explanation lists Dijkstra for robotics path planning",
        seed="-", el="-", fam="QB-Testbook",
        loc="https://testbook.com/question-answer/match-the-list-i-with-list-iilist-il--696f3ed1ab1812897823b596",
        snip="Dijkstra's Algorithm: Used in GPS navigation systems, network routing protocols, and robotics path planning.",
        tr="-", log="firecrawl exact stem (only 6af5b6 copy); tinyfish sanfoundry robotics/Dijkstra (DS MCQs, Robotics sets - no match)")
    add(2, 18, m="M4", e="Verified", ans="-10", imm="unknown",
        seed="-", el="-", fam="QB-Testbook",
        loc="https://testbook.com/objective-questions/mcq-on-2's-complement--5eea6a1439140f30f369f29f",
        snip="-", tr="same problem type with other bit patterns (e.g. 11111011); 11110110 = -128+64+32+16+4+2 = -10",
        log="tinyfish '11110110' two's complement (converter sites; UCSD quiz uses 11110110 in an addition); testbook/sanfoundry domain search (other numbers)")
    add(2, 33, m="M4", e="Probable", ans="Increase drug solubility and enable site-specific delivery",
        imm="unknown; Sanfoundry nanotechnology set 'Nanoparticles Medical Application' covers topic (page bot-blocked)", seed="-", el="-", fam="QB-Sanfoundry",
        loc="https://sanfoundry.com/nanotechnology-questions-answers-medical-application-nanoparticles", snip="-", tr="-",
        log="tinyfish exact stem (papers only); firecrawl exact 'Nanoparticles used for targeted drug delivery' (papers only); sanfoundry/testbook domain search")
    add(2, 25, m="M4", e="Probable", ans="Hubble Space Telescope",
        imm="unknown", seed="Riess et al. 1998 / Perlmutter et al. 1999 (High-z Supernova Search, Supernova Cosmology Project; HST follow-up)", el="-", fam="-",
        loc="https://testbook.com/question-answer/the-lambdacold-dark-matter-cdm-mo--69538b295e0d0a7c92a1fe4a",
        snip="Observations of Type Ia supernovae led to the discovery of accelerated expansion in 1998", tr="-",
        leads="key questionable: the 1998 discovery was mostly ground-based with HST follow-up; Planck/WMAP/COBE are CMB missions, so HST is the only defensible option",
        log="firecrawl exact stem (0); tinyfish testbook/sanfoundry accelerated expansion Type Ia (topic only); firecrawl Type Ia HST MCQ quiz (quizlet/scio.ly study guides)")
    add(2, 46, m="M4", e="Probable", ans="Cleaner urban air quality", imm="unknown", seed="National Green Hydrogen Mission 2023 (MNRE)", el="-", fam="-", loc="-", snip="-", tr="-",
        log="tinyfish testbook green hydrogen everyday impact (topic pages only)")
    add(2, 22, m="M4", e="Probable", ans="It increases demand for both formal and informal jobs in urban services and construction.",
        imm="unknown", seed="-", el="-", fam="QB-Testbook", loc="https://testbook.com/question-answer/analyze-the-causes-and-consequences-of-urbanizatio--695793e33ec071afbda02fe1",
        snip="Expansion of informal employment in construction, transport, and domestic services absorbing migrant", tr="-",
        log="firecrawl exact stem (0); tinyfish testbook urbanisation employment (topic only)")
    add(2, 48, m="M0", e="Hypothesis", ans="Regulatory gap", imm="unknown", seed="-", el="-", fam="-", loc="-", snip="-", tr="-",
        log="firecrawl exact 'when a technology spreads rapidly but regulations and policies lag behind' (0); tinyfish 'regulatory gap' MCQ (academic papers only); no question bank hit")
    add(2, 2, m="M0", e="Hypothesis", ans="It can fuel resentment and make extremist narratives about exclusion more persuasive in neglected areas.",
        imm="unknown", seed="-", el="-", fam="-", loc="-", snip="-", tr="-",
        log="firecrawl exact 'development projects are concentrated in the capital city' (0); tinyfish fragile state development extremism MCQ (think-tank papers only); no testbook/edurev hit")
    add(2, 13, m="M0", e="Hypothesis", ans="Because extremism is also shaped by political exclusion, identity-based grievances, and governance failures.",
        imm="unknown", seed="-", el="-", fam="-", loc="-", snip="-", tr="-",
        log="firecrawl exact 'poverty alone explains extremism' (0); tinyfish extremism development MCQ (same family as Q2, nothing printed)")
    add(2, 11, m="M0", e="Hypothesis", ans="Conducting night patrols and problem-oriented policing in high-risk areas",
        imm="unknown", seed="-", el="-", fam="-", loc="-", snip="-", tr="-",
        log="firecrawl exact 'Which function of police is most closely related to preventive duties' (0); tinyfish preventive policing night patrols MCQ (US COPS/quizlet only)")
    add(2, 24, m="M0", e="Hypothesis", ans="Using objective criteria and behavior-based indicators rather than stereotypes to decide whom to stop.",
        imm="unknown", seed="concept only: G.T. Marx 'Democratic Policing' (police neutrality = enforcement focusing on behaviour, not ethnicity/class); not a printed MCQ", el="-", fam="-",
        loc="https://web.mit.edu/gtmarx/www/dempol.html", snip="Equal enforcement of the law focusing on the behavior of the suspect, regardless of irrelevant characteristics such as ethnicity",
        tr="-", log="firecrawl exact 'non-discriminatory policing' + option phrase (0); tinyfish police neutrality MCQ (Testbook 69c4f9d9 neutrality item, MIT Marx)")
    add(2, 27, m="M0", e="Hypothesis", ans="Encryption and anonymous platforms obscure the identity and location of external recruiters.",
        imm="unknown", seed="-", el="-", fam="-", loc="-", snip="-", tr="-",
        log="firecrawl exact 'external online radicalization' (0); tinyfish online radicalization encryption MCQ (Vajiram test PDF, vyyuha practice MCQ - different stems)")
    add(2, 10, m="M0", e="Hypothesis", ans="1 and 2 only",
        imm="unknown", seed="-", el="-", fam="-", loc="-", snip="-", tr="-",
        log="tinyfish social media counter-insurgency community policing early warning 'eliminates the need for intelligence agencies' (only learnpro.in mock dated 7-May-2026, post-exam, different topic); no testbook/edurev hit")
