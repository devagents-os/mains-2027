# -*- coding: utf-8 -*-
C11 = "ncert/Class 11/Political Science/"
F2 = {1: "khps2 - 01 - संविधान - क्यों और कैसे.md", 2: "khps2 - 02 - भारतीय संविधान में अधिकार.md",
      3: "khps2 - 03 - चुनाव और प्रतिनिधित्व.md", 4: "khps2 - 04 - कार्यपालिका.md", 5: "khps2 - 05 - विधायिका.md",
      6: "khps2 - 06 - न्यायपालिका.md", 7: "khps2 - 07 - संघवाद.md", 8: "khps2 - 08 - स्थानीय शासन.md",
      9: "khps2 - 09 - संविधान - एक जीवंत दस्तावेज.md"}
TITLE = {1: "संविधान - क्यों और कैसे", 2: "भारतीय संविधान में अधिकार", 3: "चुनाव और प्रतिनिधित्व", 4: "कार्यपालिका",
         5: "विधायिका", 6: "न्यायपालिका", 7: "संघवाद", 8: "स्थानीय शासन", 9: "संविधान - एक जीवंत दस्तावेज"}


def register(nc):
    def hit(q, ch, line, pg, mode, m, snip, tr, note=None, el="main-text"):
        nc(1, q, mode=mode, m=m, e="Verified",
           seed="NCERT · भारत का संविधान: सिद्धांत और व्यवहार (Indian Constitution at Work) · rationalised/2026-27 reprint · Class 11 · Hindi · Ch %d '%s' · %s" % (ch, TITLE[ch], el),
           loc="%s%s line %d (PDF page %d)" % (C11, F2[ch], line, pg),
           snip=snip, el=el, fam="NCERT-PolSci-11-ICW", tr=tr, note=note)

    def none(q, tokens):
        nc(1, q, mode="none", note="tokens searched: " + tokens + "; books checked: Class 11 Pol Sci (ICW + Political Theory), Class 12 Pol Sci")

    hit(51, 2, 1026, 20, "upgrade", "M2", "समान नागरिक संहिता_ मद्यपान निषेध_ घरेलू उद्योगों को बढ़ावा_", "NCERT lists UCC among Directive Principles (table); question asks the Article number (44), which NCERT does not print here", el="table")
    none(52, "सतत विकास; no NCERT seed linking sustainable development to a FR")
    none(53, "अनुच्छेद 352, राष्ट्रीय आपातकाल (only passing mentions in Ch1 line 282, Ch9 line 1138)")
    hit(54, 7, 879, 17, "confirm", "M2", "संविधान के सर्वाधिक विवादास्पद प्रावधानों में से एक अनुच्छेद 356 है। इसके द्वारा राज्यों में राष्ट्रपति शासन लागू किया जाता है", "question frames misuse as challenge to federalism/state autonomy; NCERT describes Art 356 as controversial with misuse from 1967 onwards (line 911)")
    none(55, "राज्य सभा, उच्च सदन; NCERT says 'द्वितीय सदन (राज्य सभा)' Ch5 line 204 only")
    none(56, "69वाँ, दिल्ली")
    none(57, "1935, मज़बूत केंद्र, मजबूत केंद्रीय सरकार; Ch10 line 700 only says Constitution has strong centre (thematic, no GoI Act 1935 borrowing/Canada link)")
    hit(58, 8, 482, 10, "upgrade", "M2", "अनुच्छेद 243 (छ) पंचायतों की शक्ति ... प्रदेश की विधायिका कानून बनाकर ... ग्यारहवीं अनुसूची में दर्ज मामलों में ... पंचायतों को ऐसी शक्ति और प्राधिकार प्रदान कर सकती है", "NCERT quotes Art 243G with permissive wording (devolution is discretionary); question asks what non-devolution illustrates", el="box-quote")
    none(59, "आंतरिक अशांति, सशस्त्र विद्रोह, 44वाँ; only Ch7 line 1144 mentions आंतरिक अशांति in J&K context, not the 44th Amendment substitution")
    hit(60, 4, 878, 18, "upgrade", "M3", "भारत सरकार के लिए सिविल सेवा के सदस्यों की भर्ती की प्रक्रिया का कार्य संघ लोक सेवा आयोग को सौंपा गया है", "NCERT names UPSC and its recruitment role but not Article 315")
    hit(61, 7, 630, 13, "upgrade", "M2", "ऐसी परिस्थितियाँ आ सकती हैं जब केंद्र सरकार द्वारा राज्य सूची के विषयों पर कानून बनाना आवश्यक हो जाए। पर ऐसा करने के लिए पहले राज्य सभा की अनुमति लेना आवश्यक है", "NCERT gives the Rajya Sabha-permission route (Art 249) without article number; closer than bare Art 249 text")
    none(62, "पैनल, सभापतियों का पैनल, अध्यक्ष (Ch5)")
    hit(63, 5, 802, 16, "upgrade", "M3", "लोकहित के मामले में आधे घंटे की चर्चा और स्थगन-प्रस्ताव आदि", "NCERT lists half-hour discussion/adjournment motion as house control devices; does not name short-duration discussion or say no voting")
    none(64, "विकास, नीति निदेशक, development (Part IV)")
    hit(65, 3, 853, 15, "upgrade", "M3", "यह निर्णय एक स्वतंत्र संस्था द्वारा लिया जाता है जिसे परिसीमन आयोग कहते हैं। राष्ट्रपति परिसीमन आयोग का गठन करते हैं", "NCERT covers Delimitation Commission for constituency boundaries/reservation quota; question asks seat allocation among states (Art 81/82 + delimitation)")
    none(66, "अस्पृश्यता, अनुच्छेद 17; Political Theory Ch5 line 290 and Ch8 line 482 mention the ban on untouchability but not the article, so bare Art 17 text remains the closer seed")
    none(67, "प्रश्न, स्वीकार्यता, अध्यक्ष (question hour only at Ch5 line 802)")
    hit(68, 1, 997, 19, "confirm", "M1", "सर्वोत्तम सारांश हमें नेहरू द्वारा 1946 में प्रस्तुत 'उद्देश्य-प्रस्ताव' में मिलता है", "Existing finding names Class 12 History Ch12 (English); Class 11 ICW Ch1 gives the same fact in Hindi as an additional local seed", note="Class 12 History lhhs3 Ch12 also per existing finding; Class 11 ICW is an alternative seed")
    none(69, "see Q61: Ch7 line 630 is the closer seed for State-List legislation (Rajya Sabha permission); tokens: राज्य सूची, राष्ट्रीय हित")
    hit(70, 4, 539, 11, "upgrade", "M2", "उपराष्ट्रपति पाँच वर्ष के लिए चुना जाता है। उसको भी उसी तरह चुनते हैं जैसे राष्ट्रपति को", "NCERT states 5-year term of Vice-President directly; question is the same fact")
    none(71, "विधान परिषद, आयु, 30 वर्ष (Ch3 line 989 only generic age qualifications)")
    none(72, "गतिविधि मानचित्रण, activity mapping (Ch8)")
    hit(73, 5, 762, 16, "upgrade", "M3", "विधायिका में कुछ भी कहने के बावजूद किसी सदस्य के विरुद्ध कोई कानूनी कार्यवाही नहीं की जा सकती। इसे संसदीय विशेषाधिकार कहते हैं", "NCERT covers parliamentary privilege/speech immunity in general; does not give Art 105/194")
    none(74, "नौवीं अनुसूची, अनुसूचियाँ, पहला संशोधन (Ch9 has no first-amendment/schedule count)")
    none(75, "सत्रावसान, राज्यपाल, सत्र (Ch4, Ch5)")
    none(76, "गिरफ्तार, सत्र, विशेषाधिकार (Ch5 line 762 privilege passage lacks arrest clause)")
    none(77, "अनुच्छेद 122, संसदीय कार्यवाही, न्यायालय")
    none(78, "पूर्वव्यापी, अयोग्यता, न्यायिक निर्णय")
    none(79, "क्षमादान, राज्यपाल, अनुच्छेद 161")
    hit(80, 3, 547, 10, "upgrade", "M1", "राज्य सभा के चुनावों में समानुपातिक प्रतिनिधित्व की प्रणाली ... राज्यों की विधान सभा के सदस्यों द्वारा इन सीटों के लिए चुनाव किया जाता है", "NCERT states exactly that MLAs elect Rajya Sabha members by proportional representation (STV); same fact")
    none(81, "जिला नियोजन समिति, 243ZD (Ch8)")
    hit(82, 5, 762, 16, "upgrade", "M3", "विधायिका में कुछ भी कहने के बावजूद किसी सदस्य के विरुद्ध कोई कानूनी कार्यवाही नहीं की जा सकती", "NCERT gives immunity for speech; question asks its limits (subject to Constitution and House rules)")
    none(83, "छह माह, सत्र के बीच अंतराल")
    none(84, "अनुच्छेद 143, परामर्श, सर्वोच्च न्यायालय (Ch6)")
    none(85, "विधानमंडल प्रस्ताव, सर्वोच्च न्यायालय निर्णय बाध्यकारी")
    none(86, "पंचायत, कर्मचारी, राज्य सरकार नियंत्रण (Ch8)")
    hit(87, 5, 345, 7, "upgrade", "M3", "प्रधान मंत्री राष्ट्रपति को लोक सभा भंग कर नए चुनाव कराने की सलाह दे, तो लोक सभा को 5 वर्ष के पहले भी भंग किया जा सकता है", "NCERT gives dissolution on PM advice; Article 85 not named")
    none(88, "अंडमान, विनियम, अनुच्छेद 240")
    none(89, "see Q76; tokens: गिरफ्तार, सभापति, सत्र")
    hit(90, 2, 785, 16, "confirm", "M1", "डॉ. अंबेडकर ने इस अधिकार को 'संविधान का हृदय और आत्मा' की संज्ञा दी", "existing finding names this NCERT chapter; confirmed in Hindi (right to constitutional remedies)")
    none(91, "प्राकृतिक न्याय, निष्कासन, सुनवाई")
    none(92, "अध्यादेश, ऑर्डिनेंस, छह सप्ताह")
    none(93, "सदस्यता रिक्त, अनुच्छेद 101")
    hit(94, 1, 332, 7, "upgrade", "M3", "ऐसी सामर्थ्य प्रदान करने वाले प्रावधानों को ... सकारात्मक लोक-कल्याणकारी कदम उठा सके और जिन्हें कानून की मदद से लागू भी किया जा सके", "NCERT links positive welfare capacity to Preamble/DPSP; ICW Ch2 DPSP table also relevant (line 1022)")
    none(95, "सिविल न्यायालय, क्षेत्राधिकार, प्राकृतिक न्याय, न्यायाधिकरण")
    none(96, "विधान परिषद सृजन/उन्मूलन (Ch3 line 488 mentions only elections of Councils)")
    none(97, "सामाजिक अंकेक्षण, लेखा परीक्षण, ग्राम सभा (Ch8)")
    none(98, "अधिकृत क्षेत्र, occupied field")
    hit(99, 6, 118, 3, "upgrade", "M3", "न्यायाधीशों का कार्यकाल निश्चित होता है। वे सेवानिवृत्त होने तक पद पर बने रहते हैं ... कार्यकाल की सुरक्षा के कारण न्यायाधीश बिना भय या भेदभाव के अपना काम कर पाते हैं", "NCERT gives security of tenure as a basis of judicial independence; tribunals/one-year tenure not covered")
    hit(100, 9, 739, 15, "upgrade", "M2", "38वें, 39वें तथा 42वें संशोधन के माध्यम से जो परिवर्तन किए गए थे उनमें से अधिकांश को 43वें, 44वें संशोधन के द्वारा निरस्त कर दिया", "NCERT states common purpose (undoing Emergency-era amendments, restoring balance); question's option is judicial-review restoration")
