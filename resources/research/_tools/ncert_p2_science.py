# -*- coding: utf-8 -*-
def register(nc):
    N = "ncert/"

    def none(q, note):
        nc(2, q, mode="none", note=note)

    def n(q, **k):
        nc(2, q, **k)

    n(1, mode="upgrade", m="M3", e="Verified",
      seed="NCERT · Computer Science · new · Class 12 · English · Ch 12 'Security Aspects' · §12.9.4 Eavesdropping (with §12.9.3 Snooping, §12.9.1 DoS)",
      loc=N+"Class 12/Computer Science/lecs1 - 12 - Security Aspects.md line 978-985 (PDF page 15)",
      snip="eavesdropping is an unauthorised real-time interception or monitoring of private communication between two entities over a network",
      el="main-text", fam="NCERT-CS-12",
      tr="NCERT defines eavesdropping/snooping/DoS but never uses the label passive vs active attack; MCQ adds that classification",
      note="DDoS (§12.9.1) and eavesdropping both sit in the same chapter, so the option set is NCERT vocabulary")
    none(2, "development/extremism item; security question, not searched in science books")
    none(3, "pure policing item; not searched in science books")
    n(4, mode="upgrade", m="M3", e="Verified",
      seed="NCERT · Science · new NCERT · Class 9 · Hindi · Ch 13 'पृथ्वी एक तंत्र - ऊर्जा, द्रव्य और जीवन' · eutrophication para + Fig 13.17 · main-text (also Class 12 Biotechnology Ch 11 Box 3 'Eutrophication', English)",
      loc=N+"Class 9/Science/ihsc1 - 13 - पृथ्वी एक तंत्र - ऊर्जा द्रव्य और जीवन.md line 1343-1348 (PDF page 14); Class 12/Biotechnology/lebt1 - 11 - Bioremediation.md line 691-699 (PDF page 11)",
      snip="कृषि में उर्वरकों के अत्यधिक उपयोग से अतिरिक्त नाइट्रोजन, नाइट्रेट के रूप में नदियों और झीलों में पहुँचती है ... सुपोषण (eutrophication)",
      el="main-text", fam="NCERT-Science-9",
      tr="NCERT gives cause (fertiliser/sewage nutrient runoff) and effect; MCQ asks which action addresses the root cause",
      note="Class 9 Hindi text has heavy doubled-matra artifacts (quote normalised); Biotech Box 3 (English) names nitrate/phosphate from fertilisers, detergents, sewage")
    n(5, mode="confirm", m="M2", e="Verified",
      seed="NCERT · जीव विज्ञान (Biology) · Class 12 · Hindi · Ch 9 'जैव प्रौद्योगिकी - सिद्धांत व प्रक्रम' · §9.2.2 क्लोनिंग संवाहक (English numbering is 9.2.3) · main-text",
      loc=N+"Class 12/Biology/lhbo1 - 09 - जैव प्रौद्योगिकी - सिद्धांत व प्रक्रम.md line 408-410 (PDF page 8)",
      snip="प्लाज्मिड व जीवाणुभोजी, जीवाणु कोशिकाओं में, बिना गुणसूत्रीय डीएनए नियंत्रण के स्वतंत्र रूप से प्रतिकृति करने की क्षमता रखते हैं",
      el="main-text", fam="NCERT-Biology-12", tr="property -> 'why used as vectors' MCQ",
      note="Hindi edition numbers the section 9.2.2 (not 9.2.3)")
    none(6, "KYC/PMLA banking item; not searched in science books")
    none(7, "Vienna Convention/AML item; not searched in science books")
    none(8, "information warfare / internal security item; no NCERT seed expected")
    none(9, "tokens searched: नैनो, घर्षण, nanoparticle; books checked: all ncert. Nearest (M4 only): Class 12 Biotechnology Ch 12 §12.4 Nanobiotechnology line 1285-1291 (PDF page 21) says conversion to nanoscale gives an enormous increase in surface area - surface-to-volume idea only; friction/wear/nanodevices absent")
    none(10, "social media in counter-insurgency; security item, no NCERT seed expected")
    none(11, "policing function item; not searched in science books")
    none(12, "tokens searched: JAXA, Hayabusa, हायाबुसा; books checked: all ncert; 0 hits")
    none(13, "poverty vs extremism; security/development item, no science-book seed")
    n(14, mode="upgrade", m="M3", e="Verified",
      seed="NCERT · भौतिकी भाग 1 (Physics) · Class 11 · Hindi · Ch 7 'गुरुत्वाकर्षण' · §7.8 पलायन चाल · main-text",
      loc=N+"Class 11/Physics/khph1 - 07 - गुरुत्वाकर्षण.md line 1572 (heading), line 1926 (PDF pages 10-11)",
      snip="(Vi)न्यून ≈ 11.2 km/s प्राप्त होता है। उसे पलायन चाल कहते हैं।",
      el="main-text", fam="NCERT-Physics-11",
      tr="NCERT gives v_e = sqrt(2GM/R) (and sqrt(2gR)); MCQ asks scaling with M x4 (existing M1 bank match remains the immediate source)")
    n(15, mode="upgrade", m="M2", e="Verified",
      seed="NCERT · Economics (भारतीय अर्थव्यवस्था का विकास) · Class 11 · Hindi · Ch 3 'उदारीकरण, निजीकरण और वैश्वीकरण - एक समीक्षा' · औद्योगिक क्षेत्रक सुधार · main-text",
      loc=N+"Class 11/Economics/khec1 - 03 - उदारीकरण निजीकरण और वैश्वीकरण - एक समीक्षा.md line 313-320 (PDF page 6)",
      snip="छः उत्पाद श्रेणियों को छोड़ अन्य सभी उद्योगों के लिए लाइसेंसिंग व्यवस्था को समाप्त कर दिया गया",
      el="main-text", fam="NCERT-Economics-11",
      tr="NCERT states abolition of industrial licensing (except six categories); MCQ asks the key change",
      note="Ch 2 (1950-1990) PDF page 14 describes the licence system that was replaced")
    n(16, mode="confirm", m="M1", e="Verified",
      seed="NCERT · भौतिकी भाग 2 (Physics) · Class 12 · Hindi · Ch 9 'किरण प्रकाशिकी एवं प्रकाशिक यंत्र' · §9.4 पूर्ण आंतरिक परावर्तन · प्रकाशिक तंतु · main-text",
      loc=N+"Class 12/Physics/lhph2 - 09 - किरण प्रकाशिकी एवं प्रकाशिक यंत्र.md line 1038-1040, 1066-1068 (PDF page 11)",
      snip="प्रकाशिक तंतुओं में भी पूर्ण आंतरिक परावर्तन की परिघटना का उपयोग किया जाता है",
      el="main-text", fam="NCERT-Physics-12", tr="application -> MCQ; stem keeps 'In ray optics'")
    none(17, "tokens searched: GPS, ग्लोबल पोजिशनिंग, जीपीएस, अंतरिक्ष खंड, नियंत्रण खंड; books checked: all ncert, Class 12 Geography; GPS only named in a list in Ch 4 (lhgy3-04 line 40), no space/control/user segments")
    none(18, "tokens searched: two's complement, complement, signed, negative; books checked: Class 11 CS Ch 2 Encoding Schemes; signed representation not covered")
    none(19, "tokens searched: जल-विभाजक, जलग्रहण, जल-संभर; books checked: Class 11 Geography Ch 3 (catchment/watershed definitions only, line 103, PDF page 3), Class 10 Geography; no watershed-management seed")
    none(20, "current-affairs item (Exercise Kalari Leap); no NCERT seed")
    none(21, "tokens searched: Golden Triangle, स्वर्णिम त्रिभुज, गोल्डन ट्रायंगल; books checked: all ncert; 0 hits")
    none(22, "tokens searched: नगरीकरण, रोजगार, शहरी, प्रवास; books checked: Class 10 Economics, Class 12 Geography/Biology; topic-level only, no specific seed")
    none(23, "tokens searched: nanoparticle, lithography, नैनो कण; books checked: all ncert; Class 12 Biotechnology Ch 12 §12.4 covers properties and uses, not fabrication techniques")
    none(24, "policing item; not searched in science books")
    none(25, "tokens searched: Type Ia, सुपरनोवा, त्वरित प्रसार; books checked: all ncert; 0 relevant hits")
    none(26, "tokens searched: robot, Jacobian; Class 11 CS Ch 3 Emerging Trends §3.2.4 Robotics is descriptive only, no Jacobian")
    none(27, "online radicalisation / internal security item; no NCERT seed expected")
    n(28, mode="upgrade", m="M2", e="Verified",
      seed="NCERT · भौतिकी भाग 1 (Physics) · Class 11 · Hindi · Ch 7 'गुरुत्वाकर्षण' · विचारणीय विषय (Points to Ponder) item 4 · end-of-chapter",
      loc=N+"Class 11/Physics/khph1 - 07 - गुरुत्वाकर्षण.md line 3318-3320 (PDF page 16)",
      snip="अन्तरिक्ष यात्री भारहीनता अनुभव करते हैं ... अन्तरिक्ष यात्री तथा उपग्रह दोनों ही पृथ्वी की ओर स्वतंत्रतापूर्वक गिरते हैं",
      el="points-to-ponder", fam="NCERT-Physics-11",
      tr="NCERT states the free-fall explanation; MCQ rephrases as 'best explains why' (existing M1 bank match remains the immediate source)")
    none(29, "current-affairs item (India-Italy FOC); no NCERT seed")
    none(30, "current-affairs item (BSL-3 mobile lab); no NCERT seed")
    n(31, mode="confirm", m="M1", e="Verified",
      seed="NCERT · जीव विज्ञान (Biology) · Class 12 · Hindi · Ch 9 'जैव प्रौद्योगिकी - सिद्धांत व प्रक्रम' · §9.2.1 प्रतिबंधन एंज़ाइम · main-text",
      loc=N+"Class 12/Biology/lhbo1 - 09 - जैव प्रौद्योगिकी - सिद्धांत व प्रक्रम.md line 222-223 (PDF page 5)",
      snip="प्रथम प्रतिबंधन एंडोन्यूक्लियेज- हिंड II, जिसका कार्य डीएनए न्यूक्लियोटाइड विशिष्ट क्रम पर निर्भर है",
      el="main-text", fam="NCERT-Biology-12", tr="sentence -> MCQ; Hindi spells it हिंड II (Hind II)")
    n(32, mode="upgrade", m="M3", e="Verified",
      seed="NCERT · Sociology (भारतीय समाज) · Class 12 · Hindi · Ch 6 'भूमंडलीकरण और सामाजिक परिवर्तन' · 'डिजिटल विभाजन' · main-text",
      loc=N+"Class 12/Sociology/lhsy2 - 06 - भूमंडलीकरण और सामाजिक परिवर्तन.md line 423, 474 (PDF pages 9, 11)",
      snip="इसे अक्सर 'डिजिटल विभाजन' का सूचक माना जाता है",
      el="main-text", fam="NCERT-Sociology-12",
      tr="NCERT uses the term for unequal access to the internet/technology (urban vs rural); MCQ asks the definition in a science-policy frame",
      note="Sociology is outside the assigned book list; found by an all-ncert search; Hindi text has doubled-matra artifacts")
    n(33, mode="upgrade", m="M3", e="Verified",
      seed="NCERT · Biotechnology · new · Class 12 · English · Ch 12 'Recent Innovations in Biotechnology' · §12.4.1 Application of Nanotechnology - Nanomedicine · main-text",
      loc=N+"Class 12/Biotechnology/lebt1 - 12 - Recent Innovations in Biotechnology.md line 1404-1415, 1530-1540 (PDF page 23)",
      snip="nanocarriers, which can be targeted to the diseased site for delivery ... can increase the bioavailability of the drugs at the diseased site",
      el="main-text", fam="NCERT-Biotechnology-12",
      tr="NCERT gives site-targeted delivery and the EPR effect; MCQ asks the primary advantage", note="Biotechnology book is English-only locally")
    none(34, "current-affairs item (Exercise Kalari Leap, IAF command); no NCERT seed")
    none(35, "tokens searched: Dijkstra, shortest path, robot; books checked: Class 11 CS Ch 3 (Dijkstra appears only as an epigraph quote); no seed")
    n(36, mode="upgrade", m="M2", e="Verified",
      seed="NCERT · Economics · new NCERT · Class 10 · Hindi · Ch 2 'भारतीय अर्थव्यवस्था के क्षेत्रक' · MGNREGA 2005 para (now replaced by VB-G RAM G 2025) · main-text; also Class 11 Economics Ch 5 ग्रामीण विकास footnote",
      loc=N+"Class 10/Economics/jhss2 - 02 - भारतीय अर्थव्यवस्था के क्षेत्रक.md line 1045-1058 (PDF page 12); exercise Q17 line 1751 (PDF page 20)",
      snip="ग्रामीण क्षेत्रों में वर्ष में 100 दिन के रोज़गार की गारंटी दी गई थी",
      el="main-text", fam="NCERT-Economics-10",
      tr="NCERT describes the guaranteed 100-day rural employment law; MCQ asks which programme",
      note="New edition also says the Act was replaced in 2025 by Viksit Bharat-G RAM G; check the answer key wording")
    n(37, mode="confirm", m="M2", e="Verified",
      seed="NCERT · जीव विज्ञान (Biology) · Class 12 · Hindi · Ch 9 · §9.2.1 प्रतिबंधन एंज़ाइम · main-text",
      loc=N+"Class 12/Biology/lhbo1 - 09 - जैव प्रौद्योगिकी - सिद्धांत व प्रक्रम.md line 225-227 (PDF page 5)",
      snip="हिंड II, डीएनए अणु को उस विशेष बिंदु पर काटते हैं जहाँ पर छह क्षारक युग्मों का एक विशेष अनुक्रम होता है",
      el="main-text", fam="NCERT-Biology-12", tr="function -> MCQ")
    none(38, "tokens searched: COP28, जीवाश्म ईंधन से; books checked: all ncert; 0 hits")
    none(39, "tokens searched: zero liquid, शून्य तरल, अपशिष्ट जल का पुन; books checked: all ncert; 0 hits")
    none(40, "tokens searched: जैव विविधता प्राधिकरण, Biodiversity Authority, जैविक विविधता अधिनियम; books checked: all ncert; 0 hits")
    none(41, "tokens searched: normalis, normaliz, redundan; books checked: Class 12 CS Ch 8 Database Concepts; M4 only: '(B) Data Redundancy' line 363-371 (PDF page 4) - redundancy as a file-system problem; normalisation itself is not in NCERT; existing PYQ M2 stands")
    n(42, mode="upgrade", m="M2", e="Verified",
      seed="NCERT · Biotechnology · new · Class 12 · English · Ch 4 'Applications of Recombinant DNA Technology' · gene repair / gene editing para · main-text (also Ch 1 timeline: 2019 Nobel for CRISPR-Cas9)",
      loc=N+"Class 12/Biotechnology/lebt1 - 04 - Applications of Recombinant DNA Technology.md line 1456-1470 (PDF page 21)",
      snip="The CRISPR/Cas9 system was adopted from the natural defense system of bacteria or archea against viruses that attack them",
      el="main-text", fam="NCERT-Biotechnology-12",
      tr="NCERT definition -> 'best describes' MCQ",
      note="Contradicts earlier lead 'CRISPR not in NCERT': it is in the new Class 12 Biotechnology book (English only locally); Class 12 Biology (Hindi) has none")
    none(43, "tokens searched: rational agent, intelligent agent, तर्कसंगत एजेंट; books checked: all ncert; 0 hits")
    none(44, "tokens searched: NavIC, IRNSS, नाविक; books checked: all ncert; 0 relevant hits")
    none(45, "tokens searched: क्रिप्टो, डेटा सेंटर, data centre, bitcoin, blockchain; books checked: all ncert; Class 11 CS Ch 3 §3.7 Blockchains has no energy/carbon content")
    none(46, "tokens searched: हरित हाइड्रोजन, green hydrogen; books checked: all ncert; 0 hits")
    n(47, mode="upgrade", m="M2", e="Verified",
      seed="NCERT · Political Science (समकालीन भारत में राजनीति) · Class 12 · Hindi · Ch 3 'नियोजित विकास की राजनीति' · प्रथम पंचवर्षीय योजना · main-text",
      loc=N+"Class 12/Political Science/lhps2 - 03 - नियोजित विकास की राजनीति.md line 413-418 (PDF page 8)",
      snip="पहली पंचवर्षीय योजना में ज़्यादा ज़ोर कृषि-क्षेत्र पर था। इसी योजना के अंतर्गत बाँध और सिंचाई के क्षेत्र में निवेश किया गया",
      el="main-text", fam="NCERT-PoliticalScience-12",
      tr="NCERT states agriculture/irrigation emphasis; MCQ asks the primary objective",
      note="Class 11 Economics Ch 2 (1950-1990) and Ch 8 line 247 also name the 1951-56 plan")
    none(48, "tokens searched: regulatory gap / technology-policy lag; policy item, no NCERT seed expected")
    n(49, mode="confirm", m="M1", e="Verified",
      seed="NCERT · जीव विज्ञान (Biology) · Class 12 · Hindi · Ch 9 · §9.2.2 क्लोनिंग संवाहक · (ख) वरण योग्य चिह्न · main-text",
      loc=N+"Class 12/Biology/lhbo1 - 09 - जैव प्रौद्योगिकी - सिद्धांत व प्रक्रम.md line 447, 468-471 (PDF page 9)",
      snip="वरणयोग्य चिह्न की आवश्यकता भी होती है, जो अरूपांतरजों (नॉन-ट्रॉन्स्फॉर्मिन्ट्स) की पहचान व उन्हें समाप्त करने में सहायक हो",
      el="main-text", fam="NCERT-Biology-12", tr="definition -> MCQ", note="Hindi section number is 9.2.2")
    none(50, "cyber-actor classification (security item); not searched in science books")
