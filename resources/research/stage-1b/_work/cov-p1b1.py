R = {}
LXK = "books/Laxmikanth Indian Polity/"
COI = "research/_library/govt-of-india/constitution-of-india/2024-05-01/english/all/coi.md"
KE = "ncert/Class 11/Political Science (English)/"

R["P1-Q051"] = dict(ans="Article 44", disputed=False,
  acf=["Art 44 (Part IV DPSP): State shall endeavour to secure a uniform civil code for citizens", "Arts 48, 49, 43 deal with other subjects"],
  cov=[dict(unit="COI-IV", g="C2", loc=COI + " · Part IV · Art 44 (line 2472)", snip="44. Uniform civil code for the citizens.—The State shall endeavour to secure for the citizens a uniform civil code"),
       dict(unit="LXK-08", g="C2", loc=LXK + "017 - 8 Directive Principles of State Policy.md · PDF page 255 · Socialistic/Liberal principles", snip="To secure for all citizens a uniform civil code throughout the country (Article 44)."),
       dict(unit="LXK-AppVII", g="C3", loc=LXK + "107 - Appendix VII- UPSC Questions on Indian Polity (General Studies—Prelims 2010–2019).md · line 375 · DPSP statement item", snip="Securing for citizens of India a uniform civil code")],
  note="Different-framed PYQ in App VII lists UCC as a DPSP; not the same question.")

R["P1-Q052"] = dict(ans="Right to Life", disputed=False,
  acf=["Right to sustainable development is read into Art 21 (right to life, Part III) by the Supreme Court"],
  cov=[dict(unit="LXK-07", g="C2", loc=LXK + "016 - 7 Fundamental Rights.md · PDF page 214 · Article 21 list of rights included in right to life", snip="(34)  Right to sustainable development")],
  note="Item (34) is in Laxmikanth's list of rights included under Art 21; case names (Vellore Citizens, N.D. Jayal) not local.")

R["P1-Q053"] = dict(ans="Article 352", disputed=False,
  acf=["National Emergency proclaimed by President under Art 352; 356 is President's Rule, 360 financial emergency"],
  cov=[dict(unit="LXK-16", g="C2", loc=LXK + "026 - 16 Emergency Provisions.md · PDF page 387 · National Emergency, Grounds of Declaration", snip="Under Article 352, the President can declare a national emergency when the security of India or a part of it is threatened"),
       dict(unit="COI-XVIII", g="C2", loc=COI + " · Part XVIII · Art 352 (line 11825)", snip="352. Proclamation of Emergency.—(1) If the President is satisfied that a grave emergency exists")],
  note="")

R["P1-Q054"] = dict(ans="State autonomy", disputed=False,
  acf=["Art 356 (President's rule) lets the Union dismiss State governments", "such dismissals have been controversial and challenge State autonomy/federalism"],
  cov=[dict(unit="keps2-07", g="C2", loc=KE + "keps2 - 07 - Federalism.md · PDF page 17 · Governor / Article 356 passage", snip="most controversial articles in the Constitution is Article 356, which provides for President’s rule in any State."),
       dict(unit="LXK-14", g="C3", loc=LXK + "024 - 14 Centre–State Relations.md · PDF page 360 · Sarkaria/commission recommendations", snip="Article 356 (President’s Rule) should be used very sparingly")],
  note="NCERT states conflicts and dismissals despite majority; the 'state autonomy' label is inferential from the chapter's federalism context.")

R["P1-Q055"] = dict(ans="Rajya Sabha", disputed=False,
  acf=["Upper house of Parliament is Rajya Sabha (Council of States); Lok Sabha lower; Gram Sabha/Vidhan Sabha are local/state bodies"],
  cov=[dict(unit="LXK-22", g="C2", loc=LXK + "033 - 22 Parliament.md · Introduction (start of chapter)", snip="The Rajya Sabha is the Upper House (Second Chamber or House of Elders) and the Lok Sabha is the Lower House"),
       dict(unit="keps2-05", g="C2", loc=KE + "keps2 - 05 - Legislature.md · PDF page 3 · opening", snip="The two Houses of the Indian Parliament are the Council of States or the Rajya Sabha and the House of the People or the Lok Sabha."),
       dict(unit="COI-V", g="C2", loc=COI + " · Part V · Art 79/80 Council of States", snip="80.       Composition of the Council of States.")],
  note="")

R["P1-Q056"] = dict(ans="69th Amendment", disputed=False,
  acf=["69th Amendment Act 1991 redesignated Delhi as National Capital Territory with Legislative Assembly (Art 239AA)"],
  cov=[dict(unit="LXK-AppIV", g="C2", loc=LXK + "104 - Appendix IV- Constitutional Amendments at a Glance.md · PDF page 1399 · Sixty-Ninth Amendment Act, 1991", snip="Territory of Delhi by designing it as the National Capital Territory of Delhi."),
       dict(unit="LXK-40", g="C2", loc=LXK + "054 - 40 Union Territories.md · PDF page 891 · Special Provisions for Delhi", snip="The 69th Constitutional Amendment Act of 1991"),
       dict(unit="LXK-05", g="C3", loc=LXK + "014 - 5 Union and its Territory.md · note on Delhi status", snip="Capital Territory of Delhi (without being conferred the status of a full-")],
  note="")

R["P1-Q057"] = dict(ans="Canada", disputed=False,
  acf=["Federation with a strong Centre (residuary powers with Centre) was borrowed from the Canadian Constitution", "GoI Act 1935 supplied the federal scheme"],
  cov=[dict(unit="LXK-03", g="C2", loc=LXK + "012 - 3 Salient Features of the Constitution.md · PDF page 119 · Sources table, Canadian Constitution", snip="Federation with a strong Centre, vesting of residuary powers in the Centre, appointment of state governors by the Centre"),
       dict(unit="LXK-03", g="C3", loc=LXK + "012 - 3 Salient Features of the Constitution.md · PDF page 95 · GoI Act 1935 as source", snip="The Federal Scheme, Judiciary, Governors, Emergency Powers, the Public Service Commissions")],
  note="Question wording ties the idea to the 1935 Act; Laxmikanth attributes the strong-Centre federation feature to Canada.")

R["P1-Q058"] = dict(ans="The discretionary power of the state", disputed=False,
  acf=["Art 243G: State Legislature 'may' by law endow Panchayats with powers; devolution of Eleventh Schedule subjects is at state discretion"],
  cov=[dict(unit="COI-IX", g="C2", loc=COI + " · Part IX · Art 243G", snip="the Legislature of a State may, by law, endow the Panchayats with such powers and authority"),
       dict(unit="LXK-38", g="C2", loc=LXK + "051 - 38 Panchayati Raj.md · PDF page 835 · Powers and Functions", snip="The state legislature may endow the Panchayats with such powers and"),
       dict(unit="keps2-08", g="C3", loc=KE + "keps2 - 08 - Local Governments.md · PDF page 10 · Article 243G box", snip="the Legislature of a State may, by law, endow the Panchayats with such powers and authority")],
  note="")

R["P1-Q059"] = dict(ans="44th Amendment", disputed=False,
  acf=["44th Amendment Act 1978 substituted 'armed rebellion' for 'internal disturbance' in Art 352"],
  cov=[dict(unit="LXK-16", g="C2", loc=LXK + "026 - 16 Emergency Provisions.md · PDF page 387 · Grounds of Declaration", snip="Act of 1978 substituted the words ‘armed rebellion’ for ‘internal disturbance’."),
       dict(unit="LXK-AppIV", g="C2", loc=LXK + "104 - Appendix IV- Constitutional Amendments at a Glance.md · PDF page 1396 · 44th Amendment", snip="Replaced the term “internal disturbance” by “armed rebellion” in respect of national emergency."),
       dict(unit="COI-XVIII", g="C3", loc=COI + " · Part XVIII · Art 352(1) (line 11825)", snip="whether by war or external aggression or 1[armed rebellion]")],
  note="Stem has the substitution reversed (puts Internal Disturbance in place of Armed Rebellion); intended answer is still the 44th.")

R["P1-Q060"] = dict(ans="Article 315", disputed=False,
  acf=["Art 315 provides a Public Service Commission for the Union and each State; Arts 315-323 Part XIV"],
  cov=[dict(unit="COI-XIV", g="C2", loc=COI + " · Part XIV Ch II · Art 315 (line 10235)", snip="315. Public Service Commissions for the Union and for the States.—"),
       dict(unit="LXK-43", g="C2", loc=LXK + "058 - 43 Union Public Service Commission.md · PDF page 915 · opening", snip="Articles 315 to 323 in Part XIV of the Constitution contain elaborate provisions regarding the")],
  note="Art 323A is on administrative tribunals; 320 is functions.")

R["P1-Q061"] = dict(ans="If the Rajya Sabha passes a resolution under Article 249", disputed=False,
  acf=["Art 249: RS resolution by two-thirds of members present and voting makes Parliament competent on a State List matter in national interest", "other options (emergency, Art 250) are different routes"],
  cov=[dict(unit="LXK-14", g="C2", loc=LXK + "024 - 14 Centre–State Relations.md · PDF page 332 · When Rajya Sabha Passes a Resolution", snip="If the Rajya Sabha declares that it is necessary in the national interest that Parliament should make laws"),
       dict(unit="COI-XI", g="C2", loc=COI + " · Part XI · Art 249 (line 8697)", snip="249. Power of Parliament to legislate with respect to a matter in the State List in the national interest.")],
  note="Option b (emergency) is also a valid route (Art 250), but the question's key is Art 249.")

R["P1-Q062"] = dict(ans="maximum Ten members nominated by the Speaker", disputed=False,
  acf=["Speaker nominates a panel of not more than ten chairpersons"],
  cov=[dict(unit="LXK-22", g="C2", loc=LXK + "033 - 22 Parliament.md · PDF page 508 · Panel of Chairpersons of Lok Sabha", snip="the Speaker nominates from amongst the members a panel of not more than ten chairpersons.")],
  note="")

R["P1-Q063"] = dict(ans="Short Duration Discussion", disputed=False,
  acf=["Short duration discussion: matter of urgent public importance, no formal motion, no voting"],
  cov=[dict(unit="LXK-22", g="C2", loc=LXK + "033 - 22 Parliament.md · PDF page 524 · Short Duration Discussion", snip="There is neither a formal motion before the house nor voting."),
       dict(unit="LXK-AppVIII", g="C3", loc=LXK + "108 - Appendix VIII- Practice Questions on Indian Polity (General Studies—Prelims).md · line 36 · Q4", snip="Which one of the following devices calls the attention of minister towards a matter of public importance?")],
  note="")

R["P1-Q064"] = dict(ans="Part IV Directive Principles", disputed=False,
  acf=["Word 'development' first appears in Part IV (Art 41: within limits of economic capacity and development); not in Preamble/Part III text"],
  cov=[dict(unit="COI-IV", g="C2", loc=COI + " · Part IV · Art 41 (line 2435)", snip="development, make effective provision for securing the right to work, to education and to public assistance")],
  note="Established by searching the bare text: first body occurrence is Art 41 (Part IV); earlier hit at line 1205 is only the table of contents (Art 351). Part III has no earlier occurrence found.")

R["P1-Q065"] = dict(ans="Parliament by ordinary law (Art 82)", disputed=True,
  acf=["Art 82: allocation of Lok Sabha seats readjusted by such authority and manner as Parliament may by law determine", "Parliament enacts Delimitation Commission Acts; the Commission carries out delimitation"],
  cov=[dict(unit="COI-V", g="C2", loc=COI + " · Part V · Art 82 (line 3241)", snip="the allocation of seats in the House of the People to the States and the division of each State into territorial constituencies"),
       dict(unit="LXK-22", g="C2", loc=LXK + "033 - 22 Parliament.md · PDF page 494 · Composition of Lok Sabha", snip="Parliament is empowered to determine the authority and the manner in which it is to be made.")],
  note="Disputed (already flagged): textbook key may be Delimitation Commission (option d); Laxmikanth says Parliament by law and enacted Delimitation Commission Acts.")

R["P1-Q066"] = dict(ans="Article 17", disputed=False,
  acf=["Art 17 abolishes untouchability"],
  cov=[dict(unit="COI-III", g="C2", loc=COI + " · Part III · Art 17 (line 1782)", snip="“Untouchability” is abolished and its practice in any form is forbidden."),
       dict(unit="LXK-07", g="C2", loc=LXK + "016 - 7 Fundamental Rights.md · PDF page 206 · Abolition of Untouchability", snip="Article 17 abolishes ‘untouchability’ and forbids its practice in any form."),
       dict(unit="keps2-02", g="C3", loc=KE + "keps2 - 02 - Rights in the Indian Constitution.md · PDF page 6 · rights table", snip="Abolition of Untouchability")],
  note="")

R["P1-Q067"] = dict(ans="Speaker", disputed=False,
  acf=["Admissibility of questions in Lok Sabha is decided by the Speaker (Rules of Procedure)"],
  cov=[dict(unit="LXK-22", g="C3", loc=LXK + "033 - 22 Parliament.md · PDF page 519 · Question Hour", snip="The first hour of every parliamentary sitting is slotted for this.")],
  note="Laxmikanth describes question types but does not say the Speaker decides admissibility; needs Lok Sabha Rules of Procedure / M.N. Kaul-Shakdher or a coaching book.")

R["P1-Q068"] = dict(ans="Pandit Jawaharlal Nehru", disputed=False,
  acf=["Objectives Resolution moved by Jawaharlal Nehru on 13 Dec 1946 in the Constituent Assembly"],
  cov=[dict(unit="LXK-02", g="C2", loc=LXK + "011 - 2 Making of the Constitution.md · PDF page 74 · Objectives Resolution", snip="On December 13, 1946, Jawaharlal Nehru moved the historic ‘Objectives Resolution’ in the Assembly."),
       dict(unit="keps2-01", g="C2", loc=KE + "keps2 - 01 - Constitution - Why and How.md · line 1143 · Objective Resolution passage", snip="moved by Nehru in 1946")],
  note="")

R["P1-Q069"] = dict(ans="Article 249", disputed=False,
  acf=["Art 249: Parliament may legislate on State List in national interest on RS resolution; 252 is by consent of states, 250 emergency, 253 treaties"],
  cov=[dict(unit="COI-XI", g="C2", loc=COI + " · Part XI · Art 249 (line 8697)", snip="249. Power of Parliament to legislate with respect to a matter in the State List in the national interest."),
       dict(unit="LXK-14", g="C2", loc=LXK + "024 - 14 Centre–State Relations.md · PDF page 332 · When Rajya Sabha Passes a Resolution", snip="Parliament should make laws with respect to goods and services tax")],
  note="")

R["P1-Q070"] = dict(ans="5 years", disputed=False,
  acf=["Vice-President holds office five years from entering office (Art 67)"],
  cov=[dict(unit="LXK-18", g="C2", loc=LXK + "029 - 18 Vice-President.md · PDF page 448 · Term of Office", snip="The Vice-President holds office for a term of five years from the date on"),
       dict(unit="COI-V", g="C2", loc=COI + " · Part V · Art 67 (line 2868)", snip="the Vice-President shall hold office for a term of five years from the date on which he enters upon his office")],
  note="")

R["P1-Q071"] = dict(ans="30 years", disputed=False,
  acf=["Art 173: Legislative Council membership needs age not less than 30; Assembly 25"],
  cov=[dict(unit="LXK-33", g="C2", loc=LXK + "045 - 33 State Legislature.md · PDF page 725 · Qualifications", snip="He must be not less than 30 years of age in the case of the legislative council"),
       dict(unit="COI-VI", g="C2", loc=COI + " · Part VI · Art 173(b) (line 5415)", snip="Council, not less than thirty years of age; and")],
  note="")

R["P1-Q072"] = dict(ans="The roles and responsibilities of each tier of Panchayat.", disputed=False,
  acf=["Activity mapping (Ministry of Panchayati Raj / devolution reports) assigns functions/roles to each tier (GP, block, district) for the Eleventh Schedule subjects"],
  cov=[dict(unit="LXK-38", g="C3", loc=LXK + "051 - 38 Panchayati Raj.md · PDF page 835 · Powers and Functions", snip="The state legislature may endow the Panchayats with such powers and"),
       dict(unit="keps2-08", g="C3", loc=KE + "keps2 - 08 - Local Governments.md · PDF page 10 · Eleventh Schedule box", snip="Some subjects listed in the eleventh schedule")],
  note="The term 'activity mapping' appears nowhere in the local sources (searched ncert and Laxmikanth); needs Ministry of Panchayati Raj / Devolution Index / Second ARC sources.")

R["P1-Q073"] = dict(ans="Article 194", disputed=False,
  acf=["Art 194 gives powers and privileges of State Legislature Houses, members and committees (parallel to Art 105 for Parliament)"],
  cov=[dict(unit="COI-VI", g="C2", loc=COI + " · Part VI · Art 194 (line 5797)", snip="194. Powers, privileges, etc., of the Houses of Legislatures and of the members and committees thereof."),
       dict(unit="LXK-33", g="C3", loc=LXK + "045 - 33 State Legislature.md · PDF page 747 · Privileges of State Legislature", snip="PRIVILEGES OF STATE LEGISLATURE")],
  note="Laxmikanth section does not cite Art 194 by number in the hits seen; bare text settles it.")

R["P1-Q074"] = dict(ans="1st Amendment", disputed=False,
  acf=["First Amendment Act 1951 added the Ninth Schedule (making 9 schedules from 8)"],
  cov=[dict(unit="LXK-AppIV", g="C2", loc=LXK + "104 - Appendix IV- Constitutional Amendments at a Glance.md · PDF page 1387 · First Amendment Act, 1951", snip="Added Ninth Schedule to protect the land reform and other laws included in it from the judicial review."),
       dict(unit="LXK-AppVII", g="C3", loc=LXK + "107 - Appendix VII- UPSC Questions on Indian Polity (General Studies—Prelims 2010–2019).md · line 1782 · Ninth Schedule PYQ", snip="The Ninth Schedule was introduced in the Constitution of India during the prime ministership of")],
  note="")

R["P1-Q075"] = dict(ans="Governor", disputed=False,
  acf=["Governor summons, prorogues State Legislature and dissolves Assembly (Art 174)"],
  cov=[dict(unit="LXK-30", g="C2", loc=LXK + "042 - 30 Governor.md · PDF page 683 · Legislative powers", snip="He can summon or prorogue the state legislature and dissolve the"),
       dict(unit="LXK-33", g="C2", loc=LXK + "045 - 33 State Legislature.md · PDF page 732 · Prorogation", snip="However, the governor can also prorogue the House which is in session."),
       dict(unit="COI-VI", g="C2", loc=COI + " · Part VI · Art 174(2)(a) (line 5429)", snip="(a) prorogue the House or either House;")],
  note="")
