R = {}
LXK = "books/Laxmikanth Indian Polity/"
COI = "research/_library/govt-of-india/constitution-of-india/2024-05-01/english/all/coi.md"
KEPS = "ncert/Class 11/Political Science (English)/"

R["P1-Q076"] = dict(ans="The Speaker must be immediately informed", disputed=False,
  acf=["A House has the right to receive immediate information of the arrest, detention, conviction, imprisonment and release of a member",
       "Member immunity from arrest is only in civil cases, not criminal/preventive detention (so arrest is not barred; no Governor/HC approval)"],
  cov=[dict(unit="LXK-33", g="C2", loc=LXK+"045 - 33 State Legislature.md · PDF page 747-748 · 'Privileges of the Legislature' collective privileges 5 and individual privilege 1",
            snip="It has the right to receive immediate information of the arrest, detention, conviction, imprisonment and release of a member."),
       dict(unit="LXK-33", g="C2", loc=LXK+"045 - 33 State Legislature.md · PDF page 748 · individual privileges 1",
            snip="This privilege is available only in civil cases and not in criminal cases or preventive detention cases."),
       dict(unit="COI-VI", g="C3", loc=COI+" · Art. 194 (Part VI)", snip="Powers, privileges, etc., of the Houses of Legislatures and of the members and committees thereof.")],
  note="Constitution bare text (Art 194) leaves the arrest-intimation duty to rules; Laxmikanth is the clean source.")

R["P1-Q077"] = dict(ans="Procedural irregularity of parliamentary proceedings", disputed=False,
  acf=["Art 122(1): validity of any proceedings in Parliament cannot be called in question on ground of alleged irregularity of procedure"],
  cov=[dict(unit="COI-V", g="C2", loc=COI+" · Part V, Art. 122(1) (line 4159)",
            snip="The validity of any proceedings in Parliament shall not be called in question on the ground of any alleged irregularity of procedure."),
       dict(unit="LXK-22", g="C3", loc=LXK+"033 - 22 Parliament.md · PDF page 558 · collective privileges 7",
            snip="The courts are prohibited to inquire into the proceedings of a House or its committees."),
       dict(unit="LXK-AppI", g="C3", loc=LXK+"101 - Appendix I- Articles of the Constitution (1–395).md · line 321",
            snip="Courts not to inquire into proceedings of Parliament")],
  note="Laxmikanth does not state 'procedural irregularity' explicitly.")

R["P1-Q078"] = dict(ans="Is invalid if it merely nullifies the judgment without changing legal basis", disputed=False,
  acf=["Legislature may remove the basis of a judgment (validating law) but cannot merely nullify/overrule it (separation of powers)",
       "Madras Bar Association / Medical Council of India v State of Kerala line of cases"],
  cov=[dict(unit="LXK-11", g="C3", loc=LXK+"020 - 11 Basic Structure of the Constitution.md · PDF page 293 · Minerva Mills",
            snip="invalidated this provision as it excluded judicial review which is a ‘basic feature’ of the Constitution."),
       dict(unit="LXK-22", g="C3", loc=LXK+"033 - 22 Parliament.md · PDF page 505 · Speaker's powers",
            snip="the decision of the Speaker in this regard is subject to judicial review")],
  note="Needs case law (Madras Bar Assn, Medical Council of India 2019, Cauvery/validation doctrine); not in local sources. Option c (Art 105 privilege) not addressed locally.")

R["P1-Q079"] = dict(ans="Article 161", disputed=False,
  acf=["Art 161: Governor may grant pardons, reprieves, respites, remissions", "Art 72 is the President's pardon power; 356/365 are emergency/failure provisions"],
  cov=[dict(unit="COI-VI", g="C2", loc=COI+" · Part VI, Art. 161 (line 5016)",
            snip="The Governor of a State shall have the power to grant pardons, reprieves, respites or remissions of punishment"),
       dict(unit="LXK-30", g="C3", loc=LXK+"042 - 30 Governor.md · PDF page 685 · Judicial Powers; Table 30.3",
            snip="The judicial powers and functions of the governor are: 1. He can grant pardons, reprives, respites and remissions of")],
  note="Laxmikanth Governor chapter gives the power but not the article number in the text read.")

R["P1-Q080"] = dict(ans="Proportional representation", disputed=False,
  acf=["Art 80(4): Rajya Sabha representatives elected by elected MLAs by system of proportional representation by single transferable vote"],
  cov=[dict(unit="COI-V", g="C2", loc=COI+" · Part V, Art. 80(4), printed p.37 (line 3170)",
            snip="shall be elected by the elected members of the Legislative Assembly of the State in accordance with the system of proportional representation"),
       dict(unit="LXK-22", g="C2", loc=LXK+"033 - 22 Parliament.md · PDF page 492",
            snip="This election is also held in accordance with the system of proportional representation by means of the single transferable vote."),
       dict(unit="keps2-05", g="C3", loc=KEPS+"keps2 - 05 - Legislature.md · PDF page 5 · Rajya Sabha",
            snip="The Rajya Sabha represents the States of India. It is an indirectly elected body.")],
  note="")

R["P1-Q081"] = dict(ans="Article 243ZD", disputed=False,
  acf=["Art 243ZD (Part IXA): District Planning Committee consolidates Panchayat and Municipality plans into a district draft development plan"],
  cov=[dict(unit="COI-IXA", g="C2", loc=COI+" · Part IXA, Art. 243ZD (line 8114)",
            snip="243ZD. Committee for district planning.—(1) There shall be constituted in every State at the district level a District Planning Committee"),
       dict(unit="LXK-39", g="C3", loc=LXK+"052 - 39 Municipalities.md · PDF page 866 · District Planning Committee",
            snip="Every state shall constitute at the district level, a district planning committee to consolidate the plans prepared by panchayats")],
  note="Laxmikanth gives the committee but not the article number.")

R["P1-Q082"] = dict(ans="Subject to provisions of the Constitution and rules of procedure of the House", disputed=False,
  acf=["Art 194(1): freedom of speech in State Legislature is subject to the Constitution and rules and standing orders regulating procedure"],
  cov=[dict(unit="COI-VI", g="C2", loc=COI+" · Part VI, Art. 194(1) (line 5797)",
            snip="Subject to the provisions of this Constitution and to the rules and standing orders regulating the procedure of the Legislature, there shall be freedom of speech"),
       dict(unit="LXK-33", g="C3", loc=LXK+"045 - 33 State Legislature.md · PDF page 748 · individual privileges 2",
            snip="They have freedom of speech in the state legislature.")],
  note="")

R["P1-Q083"] = dict(ans="6 months", disputed=False,
  acf=["Art 174(1): six months shall not intervene between last sitting of one session and first of next"],
  cov=[dict(unit="COI-VI", g="C2", loc=COI+" · Part VI, Art. 174(1) (line 5421)",
            snip="but six months shall not intervene between its last sitting in one session and the date appointed for its first sitting in the next session."),
       dict(unit="LXK-33", g="C2", loc=LXK+"045 - 33 State Legislature.md · PDF page 732 · Sessions of State Legislature",
            snip="The maximum gap between the two sessions of state legislature cannot be more than six months")],
  note="")

R["P1-Q084"] = dict(ans="Article 143", disputed=False,
  acf=["Art 143: President may refer a question of law or fact of public importance to the Supreme Court for opinion (advisory jurisdiction)"],
  cov=[dict(unit="COI-V", g="C2", loc=COI+" · Part V, Art. 143 (line 4679)",
            snip="If at any time it appears to the President that a question of law or fact has arisen, or is likely to arise"),
       dict(unit="LXK-26", g="C2", loc=LXK+"037 - 26 Supreme Court.md · PDF page 631 · Advisory Jurisdiction",
            snip="The Constitution (Article 143) authorises the president to seek the opinion of the Supreme Court")],
  note="")

R["P1-Q085"] = dict(ans="Unconstitutional", disputed=False,
  acf=["Art 141: law declared by Supreme Court binds all courts in India", "A State legislature cannot direct courts to ignore it (separation of powers/judicial review)"],
  cov=[dict(unit="COI-V", g="C3", loc=COI+" · Part V, Art. 141 (line 4658)",
            snip="The law declared by the Supreme Court shall be binding on all courts within the territory of India."),
       dict(unit="LXK-26", g="C3", loc=LXK+"037 - 26 Supreme Court.md · Court of record/powers list (e)",
            snip="Its law is binding on all courts in India.")],
  note="Direct statement that such a resolution is unconstitutional is inferential; sources give Art 141 only.")

R["P1-Q086"] = dict(ans="Administrative autonomy", disputed=False,
  acf=["States not devolving functionaries (3Fs: functions, funds, functionaries) to PRIs undermines their autonomy"],
  cov=[dict(unit="LXK-38", g="C3", loc=LXK+"051 - 38 Panchayati Raj.md · PDF page 847 · Reasons for ineffective performance 1",
            snip="Many States have not taken adequate steps to devolve 3Fs (i.e., functions, funds and functionaries) to the PRIs")],
  note="Generic reform-note question; ARC/MoPR Devolution Index source needed for 'administrative autonomy' wording. Option elimination only.")

R["P1-Q087"] = dict(ans="Article 85", disputed=False,
  acf=["Art 85(2)(b): President may dissolve the House of the People"],
  cov=[dict(unit="COI-V", g="C2", loc=COI+" · Part V, Art. 85(2)(b) (line 3331)",
            snip="(2) The President may from time to time— (a) prorogue the Houses or either House; (b) dissolve the House of the People."),
       dict(unit="LXK-22", g="C3", loc=LXK+"033 - 22 Parliament.md · PDF page 497 · Duration of Lok Sabha",
            snip="the President is authorised to dissolve the Lok Sabha at any time even before the completion of five years"),
       dict(unit="LXK-AppI", g="C3", loc=LXK+"101 - Appendix I- Articles of the Constitution (1–395).md · line 268",
            snip="Sessions of Parliament, prorogation and dissolution")],
  note="")

R["P1-Q088"] = dict(ans="Article 240", disputed=False,
  acf=["Art 240 (Part VIII): President may make regulations for peace, progress and good government of A&N Islands, Lakshadweep etc."],
  cov=[dict(unit="COI-VIII", g="C2", loc=COI+" · Part VIII, Art. 240(1) (line 7275)",
            snip="The President may make regulations for the peace, progress and good government of the Union territory of— (a) the Andaman and Nicobar Islands"),
       dict(unit="LXK-40", g="C3", loc=LXK+"054 - 40 Union Territories.md · PDF page 889",
            snip="The President can make regulations for the peace, progress and good government of the Andaman and Nicobar Islands")],
  note="Laxmikanth omits the article number in the text read.")

R["P1-Q089"] = dict(ans="The arresting authority must inform the Speaker/Chairman promptly.", disputed=False,
  acf=["A House has the right to receive immediate information of the arrest of a member", "Immunity from arrest during session is civil cases only"],
  cov=[dict(unit="LXK-22", g="C2", loc=LXK+"033 - 22 Parliament.md · PDF page 558 · collective privileges 5",
            snip="It has the right to receive immediate information of the arrest, detention, conviction, imprisonment and release of a member."),
       dict(unit="LXK-22", g="C2", loc=LXK+"033 - 22 Parliament.md · PDF page 558 · individual privileges 1",
            snip="This privilege is available only in civil cases and not in criminal cases or preventive detention cases.")],
  note="Option a says arresting authority informs; Laxmikanth gives the House's right to be informed. Twin of Q076.")

R["P1-Q090"] = dict(ans="Right to Constitutional Remedies", disputed=False,
  acf=["Ambedkar called the right to constitutional remedies (Art 32) the 'heart and soul' of the Constitution"],
  cov=[dict(unit="keps2-02", g="C2", loc=KEPS+"keps2 - 02 - Rights in the Indian Constitution.md · PDF page 16",
            snip="Dr. Ambedkar considered the right to constitutional remedies as ‘heart and soul of the constitution’."),
       dict(unit="LXK-07", g="C2", loc=LXK+"016 - 7 Fundamental Rights.md · PDF page 227 · Right to Constitutional Remedies",
            snip="That is why Dr. Ambedkar called Article 32 as the most important article of the Constitution")],
  note="")

R["P1-Q091"] = dict(ans="Violation of natural justice", disputed=False,
  acf=["Raja Ram Pal v Speaker (2007): expulsion of a member is open to judicial review for gross illegality/violation of natural justice"],
  cov=[dict(unit="LXK-22", g="C3", loc=LXK+"033 - 22 Parliament.md · PDF page 505 · Speaker's powers",
            snip="the decision of the Speaker in this regard is subject to judicial review")],
  note="Raja Ram Pal case is not in Laxmikanth text read; judgment/legal source needed.")

R["P1-Q092"] = dict(ans="Six months and six weeks", disputed=False,
  acf=["Art 123(2)(a): ordinance ceases six weeks from reassembly of Parliament", "Art 85(1): gap between sessions up to six months"],
  cov=[dict(unit="LXK-17", g="C2", loc=LXK+"028 - 17 President.md · Ordinance-making power (line 1085)",
            snip="maximum life of an ordinance can be six months and six weeks"),
       dict(unit="COI-V", g="C2", loc=COI+" · Part V, Art. 123(2)(a) (line 4179) with Art. 85(1)",
            snip="shall cease to operate at the expiration of six weeks from the reassembly of Parliament")],
  note="")

R["P1-Q093"] = dict(ans="Article 101", disputed=False,
  acf=["Art 101 = Vacation of seats; 102 = Disqualifications; 103 = decision on disqualification"],
  cov=[dict(unit="COI-V", g="C2", loc=COI+" · Part V, Art. 101 (line 3559)", snip="101. Vacation of seats.— (1) No person shall be a member of both Houses of Parliament"),
       dict(unit="LXK-AppI", g="C2", loc=LXK+"101 - Appendix I- Articles of the Constitution (1–395).md · line 289",
            snip="101. Vacation of seats 102. Disqualifications for membership"),
       dict(unit="LXK-22", g="C3", loc=LXK+"033 - 22 Parliament.md · PDF page 572 · Table of articles", snip="101. Vacation of seats")],
  note="")

R["P1-Q094"] = dict(ans="The Directive Principles", disputed=False,
  acf=["DPSP (Part IV, Art 38) embody welfare state; FR/Preamble/FD do not clearly do so"],
  cov=[dict(unit="LXK-AppVII", g="C1", loc=LXK+"107 - Appendix VII- UPSC Questions on Indian Polity (General Studies—Prelims 2010–2019).md · PDF page 1453-1454 · Q14",
            snip="The ideal of “Welfare State” in the Indian Constitution is enshrined in its (a) Preamble ... (b) Directive Principles of State Policy"),
       dict(unit="LXK-08", g="C2", loc=LXK+"017 - 8 Directive Principles of State Policy.md · PDF page 254 · Socialistic Principles",
            snip="aim at providing social and economic justice, and set the path towards welfare state."),
       dict(unit="COI-IV", g="C3", loc=COI+" · Part IV, Art. 38 (line 2376)",
            snip="The State shall strive to promote the welfare of the people by securing and protecting as effectively as it may a social order")],
  note="UPSC 2010-19 PYQ with same stem pattern.")

R["P1-Q095"] = dict(ans="Principles of natural justice", disputed=False,
  acf=["Ouster of civil-court jurisdiction to tribunals/administrative bodies (Art 323A) must satisfy natural justice and judicial review (Chandra Kumar)"],
  cov=[dict(unit="LXK-35", g="C3", loc=LXK+"047 - 35 Tribunals.md · PDF page 782 · Article 323A",
            snip="Article 323 A enables the Parliament to take out the adjudication of disputes relating to service matters from the civil courts"),
       dict(unit="LXK-35", g="C3", loc=LXK+"047 - 35 Tribunals.md · PDF page 783 · Chandra Kumar",
            snip="holding that judicial review is a part of the basic structure of the Constitution.")],
  note="Natural-justice requirement is administrative-law doctrine (Dhulabhai); a law/NIOS source needed.")

R["P1-Q096"] = dict(ans="The Parliament", disputed=False,
  acf=["Art 169: Parliament may by law abolish/create a Legislative Council on the State Assembly's special-majority resolution"],
  cov=[dict(unit="LXK-AppVIII", g="C1", loc=LXK+"108 - Appendix VIII- Practice Questions on Indian Polity (General Studies—Prelims).md · PDF page 1497 · Q153",
            snip="Who/which of the following can abolish a State Legislative Council. (a) Parliament (b) President (c) Governor (d) State Assembly"),
       dict(unit="COI-VI", g="C2", loc=COI+" · Part VI, Art. 169(1) (line 5221)",
            snip="Parliament may by law provide for the abolition of the Legislative Council of a State having such a Council or for the creation of such a Council"),
       dict(unit="LXK-33", g="C2", loc=LXK+"045 - 33 State Legislature.md · PDF page 719 · Legislative Council",
            snip="the provision was made for the abolition or creation of a legislative council to enable a state to have a second chamber")],
  note="App VIII shows a near-identical practice question (answer key not shown in the item).")

R["P1-Q097"] = dict(ans="Public accountability", disputed=False,
  acf=["Social audit is a transparency/accountability mechanism for Panchayat funds; its absence weakens public accountability"],
  cov=[dict(unit="LXK-38", g="C3", loc=LXK+"051 - 38 Panchayati Raj.md · PDF page 826 · committee recommendation 6",
            snip="There should be a regular social audit by a district level agency and by a committee of legislators"),
       dict(unit="LXK-38", g="C3", loc=LXK+"051 - 38 Panchayati Raj.md · PDF page 847 · Reasons for ineffective performance 4",
            snip="people are less likely to request a social audit.")],
  note="Needs MoPR/MGNREGA social-audit source for explicit accountability link; option elimination (PDS, census, finance) is easy.")

R["P1-Q098"] = dict(ans="Legislative relations", disputed=False,
  acf=["Doctrine of occupied field arises under repugnancy (Art 254) between Union and State laws: legislative relations"],
  cov=[dict(unit="COI-XI", g="C3", loc=COI+" · Part XI Ch. I, Art. 254 (line 8789)",
            snip="If any provision of a law made by the Legislature of a State is repugnant to any provision of a law made by Parliament"),
       dict(unit="LXK-14", g="C3", loc=LXK+"024 - 14 Centre–State Relations.md · PDF page 333",
            snip="in case of repugnancy between a state law and a parliamentary law, the latter is to prevail."),
       dict(unit="LXK-26", g="C3", loc=LXK+"037 - 26 Supreme Court.md · PDF page 633 · judicial review doctrines list",
            snip="10.  Doctrine of Occupied Field")],
  note="Laxmikanth only lists the doctrine by name in the SC chapter; explanation needs a coaching/judgment source.")

R["P1-Q099"] = dict(ans="Judicial independence", disputed=False,
  acf=["Security of tenure is a core safeguard of judicial independence; executive-discretion renewal of short tenures undermines it"],
  cov=[dict(unit="keps2-06", g="C3", loc=KEPS+"keps2 - 06 - Judiciary.md · PDF page 3",
            snip="Security of tenure ensures that judges could function without fear or favour."),
       dict(unit="LXK-35", g="C3", loc=LXK+"047 - 35 Tribunals.md · PDF page 783 · Chandra Kumar",
            snip="holding that judicial review is a part of the basic structure of the Constitution.")],
  note="Tribunal tenure judgments (Madras Bar Assn) not local; principle is inferable for judges generally.")

R["P1-Q100"] = dict(ans="Restoring judicial review powers", disputed=True,
  acf=["43rd Amendment (1977) restored SC/HC jurisdiction over judicial review and writs", "43rd/44th Amendments cancelled most of the changes of the 42nd"],
  cov=[dict(unit="LXK-AppIV", g="C2", loc=LXK+"104 - Appendix IV- Constitutional Amendments at a Glance.md · PDF page 1395 · Forty-Third",
            snip="Restored the jurisdiction of the Supreme Court and the high courts in respect of judicial review and issue of writs."),
       dict(unit="keps2-09", g="C3", loc=KEPS+"keps2 - 09 - Constitution as a Living Document.md · PDF page 15",
            snip="through the 43rd and 44th amendments, cancelled most of the changes that were effected by the 38th, 39th and the 42nd amendments.")],
  note="Stage 1 answer kept; flagged disputed upstream. 44th restored LS term/other items, so 'common purpose' is really reversing the 42nd; option a is the closest of the four but the stem is loose.")
