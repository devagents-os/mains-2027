ADD = {}
NOTE = {}
ACF = {}
P25 = "vision-ias/GS-paper-2/polity-and-social-justice/2025/ENGLISH/[ENGLISH] Polity.md"
P26 = "vision-ias/GS-paper-2/polity-and-social-justice/2026/Polity and Governance/[ENGLISH] Polity And Governance.md"

ADD["P1-Q018"] = [dict(unit="VIS-2026-ancient-medieval-history-and-art-culture", g="C3", lift="topic",
    loc="vision-ias/GS-paper-1/History/2026/[ENGLISH]Ancient & Medieval History and Art & Culture/[ENGLISH] Ancient Medieval History And Art Culture.md · PDF page 99 · Fernao Nuniz (Vijayanagara travellers)",
    snip="He documented the shocking prevalence of Sati and the Devadasi system.")]
NOTE["P1-Q018"] = "Searched Marco Polo/devadasi in vision-ias: no Marco Polo hit anywhere; only the 2026 (post-exam) Vijayanagara travellers box names Nuniz (c.1535) documenting devadasis - topic only, not the key. Needs a travellers-accounts/Marco Polo source (Il Milione, Ma'bar)."

ADD["P1-Q072"] = [dict(unit="VIS-2025-polity", g="C2", lift="close",
    loc=P25 + " · PDF page 209 · 3.1.5 Issues related to Three-tier-model",
    snip="recommended adopting an 'activity mapping' approach to clearly define and assign specific functions to each tier of the Panchayat")]
NOTE["P1-Q072"] = "Vision Polity 2025 (pre-exam) p209 states activity mapping assigns functions to each Panchayat tier (Punchhi/2nd ARC); p206 also lists it under devolution of functions. Strong close lift."

NOTE["P1-Q085"] = "Searched Art 141 / resolution-ignore-SC / separation of powers in vision-ias: no hit. Needs Art 141/129 + separation-of-powers material (Laxmikanth/COI already C3)."

ADD["P1-Q086"] = [dict(unit="VIS-2025-polity", g="C2", lift="close",
    loc=P25 + " · PDF page 209 · 3.1.3 Devolution of functionaries",
    snip="states often retain control over appointments, transfers, and supervision of functionaries. Functionaries remain answerable to state departments rather than PRIs")]
NOTE["P1-Q086"] = "Vision Polity 2025 p209 'Devolution of functionaries' box: state control over functionaries -> accountability gaps; does not use the word 'autonomy' but matches the ACF."

NOTE["P1-Q091"] = "Searched Raja Ram Pal / expulsion / natural justice in vision-ias: nothing relevant (only unrelated natural-justice mentions). Needs a Parliamentary privileges / judicial review case-law source."

ADD["P1-Q095"] = [dict(unit="VIS-2025-polity", g="C3", lift="topic",
    loc=P25 + " · PDF page 247 · CAT / Chandra Kumar",
    snip="In the 1997 Chandra Kumar case, the Supreme Court ruled this unconstitutional, affirming judicial review as a constitutional basic structure.")]
NOTE["P1-Q095"] = "Searched civil court jurisdiction / Chandra Kumar / ouster: only CAT-Chandra Kumar (judicial review basic structure) and a 2026 Sports Tribunal 'civil courts have no jurisdiction' line; no natural-justice-for-ouster statement. Needs administrative-law source."

NOTE["P1-Q098"] = "Searched 'occupied field', repugnancy, Art 254 in vision-ias: only unrelated 'repugnancy' mentions (interpretation, judicial review). Needs Laxmikanth Art 254 / legislative-relations text."

ADD["P1-Q002"] = [dict(unit="VIS-2026-society", g="C3", lift="topic",
    loc="vision-ias/GS-paper-1/Society/2026/[ENGLISH]society/[ENGLISH] Society.md · PDF page 78 · Poverty definitions",
    snip="Absolute Poverty: a condition where household income falls below the level needed to maintain basic living standards.")]
NOTE["P1-Q002"] = "Vision Society 2026 (post-exam) defines absolute poverty but does not call it subsistence poverty; C3 topic. Web page (Alagappa) remains the C2."

NOTE["P1-Q003"] = "Searched intermittent/negative pressure/water supply in vision-ias: only unrelated geography water-supply lines. Web PMC article remains the only cover."
NOTE["P1-Q004"] = "Searched Gangadevi/Madhura Vijayam/Kumara Kampana/Vijayanagara in vision-ias: only TOC/architecture lines for Vijayanagara; Gangadevi absent. Web page remains sole cover."
NOTE["P1-Q011"] = "Searched Tabula Rogeriana/Idrisi/Roger II in vision-ias: no hit. Web page remains sole cover."
NOTE["P1-Q013"] = "Searched Mirabilia/Jordanus/Friar in vision-ias: no hit. Web page remains sole cover."

ADD["P1-Q015"] = [dict(unit="VIS-2025-economy-editorials", g="C2", lift="close",
    loc="vision-ias/GS-paper-3/economics/2025/ENGLISH/[ENGLISH] Economy Editorials.md · PDF page 34",
    snip="Last Official Poverty Data (for 2011-12): 21.9% of the population lived below the poverty line (based on the Tendulkar methodology).")]
NOTE["P1-Q015"] = "Vision Economy Editorials 2025 (pre-exam) p34 gives 21.9% for 2011-12 (Tendulkar); contains the answer, wording is a plain fact."

NOTE["P1-Q017"] = "Searched remittance(s) in vision-ias: only outward remittances (education) and Gulf diaspora inward remittances in IR/Society; the 'money sent home by migrants' definition is not in a Vision file. NCERT lesy2-04 remains C3."

NOTE["P1-Q032"] = "Searched Bhil/MP tribes in vision-ias: no hit (only Bhilai). Web page (Samiksha MPPSC) remains sole C2; needs MP-GK source."

NOTE["P1-Q033"] = ("No Vision IAS hit for Jain concentration by state. Hindi NCERT lhsy1-06 (PDF page 15) names the same states as the English box: "
    "'जैनों का सर्वाधिक अनुपात महाराष्‍ट्र (1.3%), दिलली और गुजरात 1% में पायया जाता है' = Maharashtra (1.3%), Delhi and Gujarat ~1%. "
    "So neither edition says Rajasthan; the key 'Maharashtra, Rajasthan and Gujarat' does not show Hindi-edition use. It comes from outside NCERT (Census general knowledge: Rajasthan has a large Jain population). Key stays plausible.")

ADD["P1-Q034"] = [dict(unit="VIS-2025-history-english", g="C3", lift="topic",
    loc="vision-ias/GS-paper-1/History/2025/[ENGLISH] History English.md · PDF page 83 · Non-Cooperation",
    snip="The Khilafat Issue led by Indian Muslims against British treatment of the Ottoman Caliph.")]
NOTE["P1-Q034"] = "Vision History 2025 (pre-exam) p83 mentions the Khilafat issue but not the Treaty of Sevres; searched 'Sevres' - no hit. Topic only."

NOTE["P1-Q052"] = "Searched sustainable development + Article 21/right to life in vision-ias: no hit. Laxmikanth C2 remains the cover."
NOTE["P1-Q076"] = "Searched arrest/privileges/immunity from arrest/immediate information in vision-ias: no relevant hit. Laxmikanth C2 remains the cover."

ADD["P1-Q078"] = [dict(unit="VIS-2026-polity-and-governance", g="C3", lift="topic",
    loc=P26 + " · PDF page 31 · 4.3 Tribunals (Tribunal Reforms Act 2021 struck down)",
    snip="2021 Act conflicted with binding SC rulings on tribunal appointments, tenure, and functioning in Madras Bar Association")]
NOTE["P1-Q078"] = "Vision Polity&Governance 2026 (post-exam) p31: SC struck down Tribunal Reforms Act 2021 as legislative override of judicial directions (Madras Bar Assn) - same case line as the key, but no validating-law vs nullification rule. C3, cannot be origin."

NOTE["P1-Q097"] = "Searched social audit in vision-ias: only generic mentions (MGNREGA social audits; 2026 Polity p47 PRI social audit as decentralisation tool); nothing on absence causing lack of public accountability. Laxmikanth C3 remains."

ADD["P1-Q099"] = [dict(unit="VIS-2025-polity", g="C2", lift="close",
    loc=P25 + " · PDF page 96 · 'Tribalization of justice'",
    snip="They also lack security of tenure. Combinedly, such provisions hamper the independence of tribunals"),
    dict(unit="VIS-2026-polity-and-governance", g="C3", lift="topic",
    loc=P26 + " · PDF page 31 · 4.3 Tribunals",
    snip="Tenure: 4 years too short; minimum 5-year tenure required")]
NOTE["P1-Q099"] = "Vision Polity 2025 (pre-exam) p96 says tribunal members lack security of tenure, hampering independence and separation of judiciary from executive: matches the key. 2026 p31 adds Madras Bar tenure rulings (post-exam)."
