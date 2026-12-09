ADD = {}
NOTE = {}
ACF = {}
IS26 = "vision-ias/GS-paper-3/internal-security/2026/ENGLISH/[ENGLISH] Internal Security.md"
ADD["P2-Q007"] = [dict(unit="VIS-2026-security", g="C2", lift="topic",
    loc=IS26+" · PDF page 46 · 4.1.8 International Conventions table",
    snip="UN Vienna Convention 1988 First international criminalisation of drug-linked money laundering")]
NOTE["P2-Q007"] = "Searched Vienna Convention/1988/FATF/Palermo; only the post-exam 2026 Internal Security table has it (C2, cannot be origin); 2025 Security has FATF but no convention table."
ADD["P2-Q008"] = [dict(unit="VIS-2026-security", g="C2", lift="topic",
    loc=IS26+" · PDF page 35 · Information Warfare box + 3.2.4 communal violence via fake news",
    snip="Information warfare is the strategic use of information, media, and digital platforms to shape perceptions, influence public opinion"),
  dict(unit="VIS-2025-ir-editorials", g="C3", lift="topic",
    loc="vision-ias/GS-paper-2/international-relations/2025/ENGLISH/[ENGLISH] IR Editorials.md · PDF page 16 · 'Chaotic Information Warfare'",
    snip="Chaotic Information Warfare: Both sides engaged in intense information operations (IO).")]
NOTE["P2-Q008"] = "No 'bot network' wording anywhere; pre-exam Vision has only passing info-warfare mentions (Security p32, Quick Facts) and the Op Sindoor editorial; full definition + communal fake-news is post-exam 2026."
ADD["P2-Q010"] = [dict(unit="VIS-2026-security", g="C3", lift="topic",
    loc=IS26+" · PDF page 35 · 3.2.3 Positive Role of Social Media in Security",
    snip="Easier Citizen Engagement: Law enforcement can reach millions instantly during crises")]
NOTE["P2-Q010"] = "Searched social media + insurgency/counter-insurgency; only 2026 positive-role list (intel gathering, citizen engagement); no 'cannot replace intelligence agencies' statement; nothing pre-exam."
ADD["P2-Q002"] = [dict(unit="VIS-2026-security", g="C3", lift="topic",
    loc=IS26+" · PDF page 10 · 1.1.3 Root Causes of LWE",
    snip="extracted profits flow outward feeding an 'internal colony' narrative")]
NOTE["P2-Q002"] = "Searched regional imbalance/exclusion/alienation; LWE and NE root-cause lists (2026 p10-11, p14) give the same logic (neglect -> grievance narrative) but not the capital-concentration framing; no pre-exam equivalent."
ADD["P2-Q013"] = [dict(unit="VIS-2026-security", g="C3", lift="topic",
    loc=IS26+" · PDF page 9 · 1.1 Left-Wing Extremism",
    snip="rooted simultaneously in ideology, governance failure, and developmental deprivation")]
NOTE["P2-Q013"] = "Searched poverty+extremism, root cause, grievance; 2026 LWE section shows multi-causal drivers (governance failure, social exclusion) but no explicit 'poverty alone is insufficient' sentence; nothing pre-exam."
ADD["P2-Q003"] = [dict(unit="VIS-2026-security", g="C3", lift="topic",
    loc=IS26+" · PDF page 74 · 6.6.4 Prakash Singh Case table",
    snip="Autonomous bodies to ensure independence of police from political influence")]
NOTE["P2-Q003"] = "Searched police neutrality/political interference/police reforms; only 2026 Prakash Singh/2nd ARC police-reform passages (independence from political influence), no 'neutrality means law and evidence' framing; pre-exam Governance p42 is about civil-service neutrality only."
NOTE["P2-Q011"] = "Searched night patrol, problem-oriented, preventive policing, patrolling, hotspot; no Vision passage on preventive police functions (only community policing/Janamaithri in 2026 p75). A police-manual/BPR&D source still needed."
NOTE["P2-Q024"] = "Searched non-discriminatory, profiling, stereotype, racial profiling; hits are unrelated (society/privacy). No Vision passage on behaviour-based vs stereotype-based stops."
ADD["P2-Q027"] = [dict(unit="VIS-2026-security", g="C3", lift="topic",
    loc=IS26+" · PDF page 35 · digital radicalisation / encrypted platform exploitation bullet",
    snip="End-to-end encryption on WhatsApp and Signal makes interception practically impossible, terror networks exploit this for operational coordination")]
NOTE["P2-Q027"] = "Pre-exam Security p13 'Online Radicalisation at a Glance' is an image page with no extractable text; Quick Facts p4 gives only echo chambers/micro-targeting. Encryption/anonymity point is in 2026 only (C3)."
NOTE["P2-Q048"] = "Searched 'regulatory gap(s)'; hits are domain-specific (AI/PCPNDT, crypto/VDA in 2025 Security p15 and 2026 p37), none about technology outpacing rules generally. No C1/C2."
ADD["P2-Q050"] = [dict(unit="VIS-cyber-security", g="C3", lift="topic",
    loc="vision-ias/[ENGLISH] Cyber Security.md · PDF page 12 · malware types list",
    snip="Ransomware: Also called scareware, this kind of malware can lock down computer and threaten to erase everything")]
NOTE["P2-Q050"] = "Searched hacktivist, cyber criminals, ransomware, financial gain, motivated; no actor-typology (criminal vs hacktivist vs terrorist) in any Vision file; only malware definitions."
ADD["P2-Q021"] = [dict(unit="VIS-2025-economy-summary", g="C2", lift="topic",
    loc="vision-ias/GS-paper-3/economics/2025/ENGLISH/[ENGLISH] Economy Summary.md · PDF page 7 · Narco terrorism bullet",
    snip="Narco terrorism: Porous border with Golden Triangle (Myanmar, Laos, Thailand) countries.")]
NOTE["P2-Q021"] = "Pre-exam Vision names the Golden Triangle as Myanmar, Laos, Thailand (Economy Summary p7); Security p64/Quick Facts p6 also mention it as a transit-hub context."
ADD["P2-Q006"] = [dict(unit="VIS-2026-security", g="C2", lift="topic",
    loc=IS26+" · PDF page 43 · 4.1.5 PMLA core powers",
    snip="Banks must perform KYC and report to FIU-IND via Currency Transaction Reports (CTRs) and Suspicious Transaction Reports (STRs)")]
NOTE["P2-Q006"] = "KYC under PMLA found in 2026 Internal Security (post-exam). Pre-exam files mention KYC only in passing (Economy Summary RRB p21)."
ADD["P2-Q022"] = [dict(unit="VIS-2025-economy", g="C3", lift="topic",
    loc="vision-ias/GS-paper-3/economics/2025/ENGLISH/[ENGLISH] Economy.md · PDF page 194 · unemployment causes, urbanization",
    snip="Urbanization has not resulted in the creation of enough formal employment.")]
NOTE["P2-Q022"] = "Pre-exam Economy p194 says urbanisation has not created enough formal jobs (stresses limits, not demand for formal+informal jobs); Society 2026 p102 'messy urbanisation' feeds informal sector. Partial only."
ADD["P2-Q036"] = [dict(unit="VIS-2026-economy", g="C2", lift="topic",
    loc="vision-ias/GS-paper-3/economics/2026/[ENGLISH] Economy.md · PDF page 29 · MGNREGA vs VB-G RAM G table",
    snip="100 days of wage employment per rural household."),
  dict(unit="VIS-2025-governance", g="C3", lift="topic",
    loc="vision-ias/GS-paper-2/polity-and-social-justice/2025/ENGLISH/[ENGLISH] Governance.md · PDF page 77 · policy characteristics",
    snip="Mahatma Gandhi National Rural Employment Guarantee Act (MGNREGA), which guarantees employment to rural households.")]
NOTE["P2-Q036"] = "Pre-exam Vision only mentions MGNREGA as an example; the 100-day table is in 2026 Economy, which also says VB-G RAM G (125 days) replaced it - worth checking the key's currency for an exam sat on 29-Apr-2026 (repeal date)."
ADD["P2-Q015"] = [dict(unit="VIS-2026-society", g="C3", lift="topic",
    loc="vision-ias/GS-paper-1/Society/2026/[ENGLISH]society/[ENGLISH] Society.md · PDF page 132 · 1991 watershed",
    snip="Removal of industrial licensing for most sectors")]
NOTE["P2-Q015"] = "2026 Society p132 lists licensing removal for 1991 but not the six exempt categories; no dedicated 1991-reforms hit in Vision Economy."
NOTE["P2-Q047"] = "Searched First Five-Year Plan, Planning Commission; Vision only has generic FYP/Planning Commission mentions (Governance p78, History 2026 p74), nothing on First Plan's agriculture focus."
NOTE["P2-Q020"] = "Searched Kalari, Lakshadweep, Southern Air Command: no Vision file mentions Exercise Kalari Leap."
NOTE["P2-Q034"] = "Searched Kalari, Southern Air Command, Indian Air Force: no Vision mention."
NOTE["P2-Q029"] = "Searched India-Italy, Italy, Sibi George: no Vision file mentions the 9th FOC."
NOTE["P2-Q030"] = "Searched BSL-3, mobile lab, Nashik: only generic BSL-3/4 network line in S&T 2026 p70; no mobile-lab/Nashik mention."
