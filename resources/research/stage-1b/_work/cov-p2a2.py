# -*- coding: utf-8 -*-
R = {}
R["P2-Q026"] = dict(ans="End-effector velocity to joint velocities", disputed=False,
  acf=["The manipulator Jacobian linearly maps joint velocities to end-effector (Cartesian) velocity", "It is not a map of joint torques to currents or workspace to configuration space"],
  cov=[],
  note="Search for Jacobian / end effector found nothing locally; needs a robotics text or Sanfoundry-type source.")
R["P2-Q027"] = dict(ans="Encryption and anonymous platforms obscure the identity and location of external recruiters.", disputed=False,
  acf=["Encrypted and anonymous platforms hide the identity and location of external online recruiters", "Other options are absurd (youth legally barred, all content domestic)"],
  cov=[],
  note="No local hit for radicalisation + encryption; needs an internal-security coaching book or ARC/MHA material. Option b is the only sensible one.")
R["P2-Q028"] = dict(ans="They are in continuous free fall toward Earth.", disputed=False,
  acf=["Astronauts feel weightless not because gravity is absent at that height", "Astronaut and satellite both fall freely toward Earth"],
  cov=[dict(unit="khph1-07", g="C2", loc="ncert/Class 11/Physics/khph1 - 07 - गुरुत्वाकर्षण.md · PDF page 16 · 'Points to Ponder' item 4 (Hindi)",
   snip="अन्तरिक्ष यात्री तथा उपग्रह दोनों ही पृथ्वी की ओर स्वंतत्रतापूर्वक गिरते हैं।")],
  note="Hindi text states exactly this; rejects 'no gravity' explicitly.")
R["P2-Q029"] = dict(ans="Sibi George", disputed=False,
  acf=["MEA release 20 Mar 2026: India-Italy FOC 9th round, Indian side led by Secretary (West) Sibi George"],
  cov=[], note="Current affairs (MEA press release); no local source.")
R["P2-Q030"] = dict(ans="Nashik", disputed=False,
  acf=["India's first BSL-3 mobile lab was inaugurated at Nashik on 18 Feb 2022"],
  cov=[], note="Current affairs (PIB); searched BSL-3 in ncert, 0 hits.")
R["P2-Q031"] = dict(ans="Hind II", disputed=False,
  acf=["The first restriction endonuclease isolated was Hind II (whose action depends on a specific DNA sequence)", "Bam-I, Hae-III, EcoR-I were not the first"],
  cov=[dict(unit="lhbo1-09", g="C2", loc="ncert/Class 12/Biology/lhbo1 - 09 - जैव प्रौद्योगिकी - सिद्धांत व प्रक्रम.md · PDF page 5 · §9.2.1 प्रतिबंधन एंज़ाइम (Hindi)",
   snip="प्रथम प्रतिबंधन एंडोन्यूक्लियेज- हिंड II, जिसका कार्य डीएनए न्यूक्लियोटाइड विशिष्ट क्रम पर निर्भर है।")],
  note="English Biotech (lebt1) has no 'first' statement for Hind II; only the Hindi Biology 12 chapter covers it.")
R["P2-Q032"] = dict(ans="Gap between people who have access to digital technologies and those who do not", disputed=False,
  acf=["Digital divide = unequal access to computers/internet (urban vs rural, connectivity), not a technical or business distinction"],
  cov=[dict(unit="lesy2-06", g="C2", loc="ncert/Class 12/Sociology (English)/lesy2 - 06 - Globalisation and Social Change.md · PDF page 10 · internet/computer access passage",
   snip="The figures themselves indicate the digital divide that continues to prevail in the country inspite of the rapid spread of computers."),
  dict(unit="lhsy2-06", g="C3", loc="ncert/Class 12/Sociology/lhsy2 - 06 - भूमंडलीकरण और सामाजिक परिवर्तन.md · PDF page 11", snip="इंटरनेट से जुड़ने की सुविधा अधिकतर नगरीय क्ेत्रों में ही पाई जाती है"),
  dict(unit="lesy2-07", g="C3", loc="ncert/Class 12/Sociology (English)/lesy2 - 07 - Mass Media and Communications.md · PDF page 3", snip="there are sharp differences between how easily different sections of people can use mass media.")],
  note="NCERT uses the term but never gives a one-line definition; the access gap is clear from the surrounding text.")
R["P2-Q033"] = dict(ans="Increase drug solubility and enable site-specific delivery", disputed=False,
  acf=["Nanocarriers loaded with drug are targeted to the diseased site (EPR effect in tumours)", "They improve bioavailability and reduce toxicity but do not eliminate side effects or replace conventional methods"],
  cov=[dict(unit="lebt1-12", g="C2", loc="ncert/Class 12/Biotechnology/lebt1 - 12 - Recent Innovations in Biotechnology.md · PDF page 23 and 25 · 12.4.1 Nanomedicine",
   snip="can be targeted to the diseased site for delivery. This kind of nanotechnology based Drug Delivery Systems (DDS) can increase the bioavailability of the drugs")],
  note="Text says bioavailability, not solubility, but options a, c, d are clearly false so b is determinable.")
R["P2-Q034"] = dict(ans="Southern Air Command", disputed=False,
  acf=["Exercise Kalari Leap (Feb 2026) was a joint maritime exercise conducted by IAF Southern Air Command"],
  cov=[], note="Current affairs (PIB/AIR); no local source.")
R["P2-Q035"] = dict(ans="Dijkstra's Algorithm", disputed=False,
  acf=["Dijkstra's algorithm finds single-source shortest paths in a weighted graph; Kruskal/Prim give spanning trees"],
  cov=[], note="No local hit for Dijkstra beyond a quote attribution in kecs1-03; needs an algorithms/robotics text.")
R["P2-Q036"] = dict(ans="Mahatma Gandhi National Rural Employment Guarantee Act (MGNREGA)", disputed=True,
  acf=["MGNREGA 2005 guaranteed 100 days of wage employment to rural households", "PMAY is housing, PMJDY is banking, Make in India is manufacturing"],
  cov=[dict(unit="jhss2-02", g="C2", loc="ncert/Class 10/Economics/jhss2 - 02 - भारतीय अर्थव्यवस्था के क्षेत्रक.md · PDF page 12 · MGNREGA paragraph",
   snip="2025 में इस अधिनियम का स्थान विकसित भारत-रोज़गार गारंटी और आजीविका मिशन (विकसित भारत - जी राम जी 2025) ने ले लिया।"),
  dict(unit="khec1-06", g="C2", loc="ncert/Class 11/Economics/khec1 - 06 - रोजगार - संवृद्धि अनौपचारीकरण एवं अन्य मुद्दे.md · PDF page 18 · §6.9",
   snip="महात्मा गाँधी राष्ट्रीय ग्रामीण रोजगार गारंटी अधिनियम, 2005 पारित किया है। यह देश के ग्रामीण परिवारों के सदस्यों को"),
  dict(unit="khec1-05", g="C3", loc="ncert/Class 11/Economics/khec1 - 05 - ग्रामीण विकास.md · PDF page 6 · footnote", snip="वर्तमान में इसे 'विकसित भारत-रोजगार और आजीविका मिशन (ग्रामीण)'"),
  dict(unit="kesy2-02", g="C3", loc="ncert/Class 11/Sociology (English)/kesy2 - 02 - Social Change and Social Order in Rural and Urban Society.md · PDF page 20", snip="Mahatma Gandhi National Rural Employment Guarantee Act of 2005 (MGNREGA).")],
  note="Disputed: current NCERT (Class 10 Econ) says MGNREGA was replaced in 2025 by VB-G RAM G; MGNREGA is still the only option designed for guaranteed rural wage employment, so the answer stands but may be contestable.")
R["P2-Q037"] = dict(ans="Cut DNA at specific nucleotide sequences", disputed=False,
  acf=["Restriction endonucleases cleave DNA at a specific recognition sequence", "Replication, translation and joining (ligase) are other enzymes' jobs"],
  cov=[dict(unit="lebt1-03", g="C2", loc="ncert/Class 12/Biotechnology/lebt1 - 03 - Gene Cloning.md · PDF page 9 · (ii) Restriction endonuclease/enzyme",
   snip="Endonuclease enzymes that cleave DNA molecules at a specific position are called restriction endonucleases or restriction enzymes."),
  dict(unit="lhbo1-09", g="C2", loc="ncert/Class 12/Biology/lhbo1 - 09 - जैव प्रौद्योगिकी - सिद्धांत व प्रक्रम.md · PDF page 5 · §9.2.1",
   snip="हिंड II, डीएनए अणु को उस विशेष बिंदु पर काटते हैं जहाँ पर छह क्षारक युग्मों (बेस पेयर) का एक विशेष अनुक्रम होता है")],
  note="")
R["P2-Q038"] = dict(ans="fossil fuels", disputed=False,
  acf=["COP28 (Dubai 2023) first Global Stocktake called for transitioning away from fossil fuels in energy systems"],
  cov=[], note="Searched COP28/COP 28 in ncert: 0 hits. Needs UNFCCC decision 1/CMA.5 or CA source.")
R["P2-Q039"] = dict(ans="It prevents contamination of surface and groundwater by industrial effluents.", disputed=False,
  acf=["ZLD treats and reuses all wastewater so no effluent is discharged to surface or groundwater"],
  cov=[], note="No local hit for zero liquid discharge; distractors are absurd. Needs CPCB/environment coaching text.")
R["P2-Q040"] = dict(ans="Ministry of Environment, Forest and Climate Change", disputed=False,
  acf=["NBA is a statutory body set up under the Biological Diversity Act 2002, under MoEFCC"],
  cov=[], note="Searched ncert, books/Laxmikanth and library for Biodiversity Authority/Biological Diversity Act: 0 hits (Laxmikanth does not cover NBA). Needs Shankar/Majid Hussain or MoEFCC site.")
R["P2-Q041"] = dict(ans="Eliminate data redundancy", disputed=False,
  acf=["Normalisation organises tables to remove data redundancy and inconsistency"],
  cov=[dict(unit="lecs1-08", g="C3", loc="ncert/Class 12/Computer Science/lecs1 - 08 - Database Concepts.md · PDF page 4 · (B) Data Redundancy",
   snip="Redundancy leads to excess storage use and may cause data inconsistency also.")],
  note="NCERT does not teach normalisation by name; it only shows why redundancy is a problem, which supports option b.")
R["P2-Q042"] = dict(ans="A genome editing tool derived from bacterial immune systems.", disputed=False,
  acf=["CRISPR-Cas9 was adopted from bacteria's natural defence against viruses", "It edits (cuts and replaces) DNA; it is not sequencing, purification or detection"],
  cov=[dict(unit="lebt1-04", g="C2", loc="ncert/Class 12/Biotechnology/lebt1 - 04 - Applications of Recombinant DNA Technology.md · PDF page 21 · gene repair/editing paragraph",
   snip="The CRISPR/Cas9 system was adopted from the natural defense system of bacteria or archea against viruses that attack them."),
  dict(unit="lebt1-05", g="C2", loc="ncert/Class 12/Biotechnology/lebt1 - 05 - Genome Technology and Engineering.md · PDF page 19-20 · Box 1 Nobel Prize in Chemistry 2020",
   snip="The concept of CRISPR-Cas9 was modified from naturally occurring ancient bacterial immune systems.")],
  note="")
R["P2-Q043"] = dict(ans="Rational agent model", disputed=False,
  acf=["A rational agent picks actions maximising expected performance measure (AIMA definition)"],
  cov=[], note="Searched rational agent / intelligent agent in CS books: 0 hits. Needs an AI textbook (Russell & Norvig).")
R["P2-Q044"] = dict(ans="NavIC (Navigation with Indian Constellation)", disputed=False,
  acf=["NavIC (earlier IRNSS) is ISRO's independent regional navigation system; GAGAN is an augmentation of GPS"],
  cov=[], note="NavIC absent from ncert (only unrelated Hindi word for sailor). Needs ISRO/science-tech source.")
R["P2-Q045"] = dict(ans="Carbon footprint and climate change", disputed=False,
  acf=["Data centres and crypto mining use large electricity, mostly fossil-based, so raise carbon emissions"],
  cov=[], note="No local hit for data centre/crypto; reasoning-based. Needs a current-affairs/environment source.")
R["P2-Q046"] = dict(ans="Cleaner urban air quality", disputed=False,
  acf=["Green hydrogen replaces fossil fuels, so cutting urban emissions; the other options contradict the aim"],
  cov=[], note="No local hit for green hydrogen; National Green Hydrogen Mission is a CA/MNRE topic.")
R["P2-Q047"] = dict(ans="Agricultural development and rehabilitation of the economy.", disputed=False,
  acf=["First Plan (1951-56) stressed agriculture, dams and irrigation (post-partition damage), land reform", "Heavy industry came with the Second Plan"],
  cov=[dict(unit="lhps2-03", g="C2", loc="ncert/Class 12/Political Science/lhps2 - 03 - नियोजित विकास की राजनीति.md · PDF page 8 · first plan paragraph",
   snip="पहली पंचवर्षीय योजना में श्यादा शोर कृषि-क्षेत्र पर था।"),
  dict(unit="khec1-02", g="C3", loc="ncert/Class 11/Economics/khec1 - 02 - भारतीय अर्थव्यवस्था 1950-1990.md · PDF page 6", snip="(प्रथम पंचवर्षीय योजना के अनुसार), तो वस्तुओं और सेवाओं का अधिक उत्पादन करना आवश्यक है।")],
  note="'Rehabilitation of the economy' wording is not in NCERT but the agriculture emphasis and partition damage are.")
R["P2-Q048"] = dict(ans="Regulatory gap", disputed=False,
  acf=["'Regulatory gap' names regulation lagging behind rapidly spreading technology"],
  cov=[], note="General terminology; no local source. Needs a governance/tech-policy text.")
R["P2-Q049"] = dict(ans="To identify cells that have taken up foreign DNA.", disputed=False,
  acf=["Selectable markers (e.g. antibiotic resistance) identify and select transformants and eliminate non-transformants"],
  cov=[dict(unit="lebt1-02", g="C2", loc="ncert/Class 12/Biotechnology/lebt1 - 02 - Host-Vector System.md · PDF page 3 · vector requirements item 4",
   snip="The vector needs to have at least one selectable marker. The selectable markers are required to screen out transformants"),
  dict(unit="lhbo1-09", g="C2", loc="ncert/Class 12/Biology/lhbo1 - 09 - जैव प्रौद्योगिकी - सिद्धांत व प्रक्रम.md · PDF page 9 · (ख) वरण योग्य चिह्न",
   snip="को वरणयोग्य चिर्किं की आवश्यकता भी होती है, जो अरूपांतरजों (नॉन-ट्रॉन्स्फॉर्मिन्ट्स) की पहचान व उन्हें समाप्त करने में सहायक हो")],
  note="")
R["P2-Q050"] = dict(ans="Cyber criminals", disputed=False,
  acf=["Cyber criminals act for financial gain through bank hacking, phishing, ransomware", "Hacktivists have political/social aims; terrorists and espionage actors are not profit-driven"],
  cov=[dict(unit="kecs1-11", g="C3", loc="ncert/Class 11/Computer Science/kecs1 - 11 - Societal Impact.md · PDF page 11 · cyber crime paragraph",
   snip="frequent reports of hacking, ransomware attacks, denial-of-service, phishing, email fraud, banking fraud and identity theft."),
  dict(unit="lecs1-12", g="C3", loc="ncert/Class 12/Computer Science/lecs1 - 12 - Security Aspects.md · PDF page 12 · hacker types", snip="A hacktivist is a hacker with an aim to bring about political and social change.")],
  note="NCERT does not define the actor taxonomy; source is Vision IAS cyber security material (not local).")
