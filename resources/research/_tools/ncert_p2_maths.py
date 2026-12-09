# -*- coding: utf-8 -*-
# NCERT phase, Paper-2 Q51-Q100 (maths, statistics, reasoning)
ST = "ncert/Class 11/Economics/khst1 - 05 - केंद्रीय प्रवृत्ति की माप.md"
MH13 = "ncert/Class 11/Mathematics/khmh1 - 13 - सांख्यिकी.md"
IE10 = "ncert/Class 9/Mathematics/iemh2 - 10 - How Quantities Combine - Understanding Data.md"
IE14 = "ncert/Class 9/Mathematics/iemh2 - 14 - Math of Space - Surface Area and Volume.md"
IH06 = "ncert/Class 9/Mathematics/ihmh1 - 06 - समष्टि मापन - परिमाप और क्षेत्रफल.md"
CS2 = "ncert/Class 11/Computer Science/kecs1 - 02 - Encoding Schemes and Number System.md"
STSEED = "NCERT · अर्थशास्त्र में सांख्यिकी (Statistics for Economics) · old/rationalised · Class 11 · Hindi · Ch 5 'केंद्रीय प्रवृत्ति की माप'"
NONE_ARITH = "tokens searched: question numbers and key terms; books checked: Class 9 (ihmh1 new NCF + iemh2), Class 10 jhmh1, Class 11-12 Maths; pure school arithmetic (Class 6-8 topic), not in local Class 9-12 books"


def register(nc):
    nc(2, 51, mode="upgrade", m="M3", e="Verified",
       seed=STSEED + " · §5.5 बहुलक (Mode) · main-text",
       loc=ST + " line 1300 (PDF page 11)",
       snip="यह भी संभव है कि एक भी बहुलक न हो, यदि वितरण में कोई मान अन्य मानों की तुलना में अधिक बार प्रकट नहीं होता",
       el="main-text", fam="NCERT-Statistics-11",
       tr="NCERT gives the idea with series 1,1,2,2,3,3,4,4 (all equally frequent -> no mode); question asks the condition in MCQ form (each value occurs once / equal frequency)")
    nc(2, 52, mode="upgrade", m="M4", e="Verified",
       seed="NCERT · गणित मंजरी भाग 1 (Ganita Manjari) · NCF-2023 · Class 9 · Hindi · Ch 6 'समष्टि मापन - परिमाप और क्षेत्रफल' · §6.2 · main-text + Fig 6.6",
       loc=IH06 + " line 182 (PDF page 4)",
       snip="एक वृत्त की परिधि, उसके अंतर्गत बने षट्भुज के परिमाप से थोड़ी अधिक होती है",
       el="main-text", fam="NCERT-Maths-9",
       tr="Only the regular hexagon-in-circle figure (Mesopotamian pi estimate, r=1); no area computation or r=14 item", note="topic seed only")
    nc(2, 53, mode="none", note=NONE_ARITH + "; time-and-work not in Class 9-12")
    nc(2, 54, mode="upgrade", m="M3", e="Verified",
       seed="NCERT · Ganita Manjari Part 2 · NCF-2023 · Class 9 · English (no Hindi part 2 local) · Ch 14 'Math of Space - Surface Area and Volume' · Exercise Set Q5 · exercise",
       loc=IE14 + " line 440 (PDF page 7)",
       snip="A solid metallic cube of side 12 cm is melted and recast into solid cylindrical rods, each having radius 2 cm and height 12 cm.",
       el="exercise", fam="NCERT-Maths-9",
       tr="Same melt-and-recast volume-conservation idea; cube->cylinders replaced by cuboid 44x30x21 -> one cylinder h=20, asks radius",
       note="Class 10 Hindi ch 12 (jhmh1) has no melt/recast section (rationalised)")
    nc(2, 55, mode="none", note=NONE_ARITH + "; compound interest only as AP example (Class 10 jhmh1-05 Ex 5.1 Q1(iv), PDF page 8) and Class 11 khmh1-08 Misc Q31 (PDF page 13): topic M4 only, no half-yearly deposits item")
    nc(2, 56, mode="none", note=NONE_ARITH + "; compound interest topic only (see Q55)")
    nc(2, 57, mode="upgrade", m="M2", e="Verified",
       seed="NCERT · गणित मंजरी भाग 1 (Ganita Manjari) · NCF-2023 · Class 9 · Hindi · Ch 3 'संख्याओं का संसार' · §3.6.2 'चक्रीय संख्याओं का जादू' · main-text",
       loc="ncert/Class 9/Mathematics/ihmh1 - 03 - संख्याओं का संसार.md line 1580 (PDF page 21)",
       snip="142857 × 1 = 142857 ... 142857 × 6 = 857142; समान अंक ही चक्रीय क्रम में स्थान परिवर्तित करते जाते हैं",
       el="main-text", fam="NCERT-Maths-9",
       tr="Same multiples x1..x6 of 142857; question recasts them in letter-scheme ABCDEF and asks digit sum (27)",
       note="web find (rec.puzzles) stays as the immediate source")
    nc(2, 58, mode="none", note=NONE_ARITH + "; simple interest mixture")
    nc(2, 59, mode="none", note=NONE_ARITH + "; marked price/discount")
    nc(2, 60, mode="none", note=NONE_ARITH + "; profit-loss percent")
    nc(2, 61, mode="none", note=NONE_ARITH + "; profit-loss percent")
    nc(2, 62, mode="none", note="tokens searched: none applicable (age-ordering puzzle); books checked: none; logical reasoning not in NCERT 9-12")
    nc(2, 63, mode="none", note=NONE_ARITH + "; man-days inverse proportion (Class 8)")
    nc(2, 64, mode="none", note="data sufficiency (GMAT-style); not in NCERT 9-12")
    nc(2, 65, mode="none", note=NONE_ARITH + "; CI/SI relation")
    nc(2, 66, mode="upgrade", m="M4", e="Verified",
       seed="NCERT · गणित (Mathematics) · old/rationalised · Class 11 · Hindi · Ch 6 'क्रमचय और संचय' · उदाहरण 3 · worked-example",
       loc="ncert/Class 11/Mathematics/khmh1 - 06 - क्रमचय और संचय.md line 170 (PDF page 4)",
       snip="उदाहरण 3 अंकों 1, 2, 3, 4, 5 से कितनी 2 अंकीय सम संख्याएँ बन सकती हैं, यदि अंकों की पुनरावृत्ति की जा सकती है?",
       el="worked-example", fam="NCERT-Maths-11",
       tr="Same digit set 1-5 and counting arrangements; question asks classical probability (divisible by 4) of 5-digit permutations", note="topic seed; probability in khmh1-14")
    nc(2, 67, mode="upgrade", m="M3", e="Verified",
       seed="NCERT · गणित · old/rationalised · Class 11 · Hindi · Ch 13 'सांख्यिकी' · §13.5 प्रसरण और मानक विचलन · Remark",
       loc=MH13 + " line 4366 (PDF page 28)",
       snip="यदि प्रत्येक प्रेक्षण को k से गुणा किया जाए, तो नए बने प्रेक्षणों का प्रसरण, पूर्व प्रसरण का k2 गुना हो जाता है",
       el="margin-note", fam="NCERT-Maths-11",
       tr="SD x2 -> variance x4 (k=2); question phrased as relation of variances of two datasets")
    nc(2, 68, mode="confirm", m="M3", e="Verified",
       seed=STSEED + " · मध्यिका का अभिकलन · main-text",
       loc=ST + " line 894 (PDF page 7)",
       snip="यदि आँकड़ों में सम संख्याएँ होती हैं, तब दो प्रेक्षण होंगे, जो मध्य में होंगे। ऐसी स्थिति में मध्यिका को इन दो मध्य मानों के समांतर माध्य द्वारा अभिकलित किया जाता है",
       el="main-text", fam="NCERT-Statistics-11",
       tr="Same rule, definitional MCQ")
    nc(2, 69, mode="none", note=NONE_ARITH + "; reverse percentage")
    nc(2, 70, mode="none", note=NONE_ARITH + "; area/perimeter of rectangle and square (Class 6-7)")
    nc(2, 71, mode="upgrade", m="M4", e="Verified",
       seed="NCERT · Ganita Manjari Part 2 · NCF-2023 · Class 9 · English · Ch 10 'How Quantities Combine' · §10.1.2 Mixtures · main-text",
       loc=IE10 + " line 286 (PDF page 4)",
       snip="Let us consider what happens when things are mixed. Two glasses of equal quantities of lemonade are prepared",
       el="main-text", fam="NCERT-Maths-9",
       tr="Mixture concentration (weighted mean) topic only; question is simple 7:3 ratio division", note="topic only")
    nc(2, 72, mode="none", note=NONE_ARITH + "; compound ratio (Class 8)")
    nc(2, 73, mode="none", note="tokens searched: योगानुपात, एकांतरानुपात, व्युत्क्रमानुपात, बाह्य पद/मध्य पद, componendo, alternendo, invertendo, dividendo; books checked: all ncert (Class 9-12); none teach properties of proportion")
    nc(2, 74, mode="none", note=NONE_ARITH + "; marked price/discount")
    nc(2, 75, mode="none", note=NONE_ARITH + "; simple interest on fractions of capital")
    nc(2, 76, mode="upgrade", m="M4", e="Verified",
       seed="NCERT · Ganita Manjari Part 2 · NCF-2023 · Class 9 · English · Ch 14 §14.5 Spheres and Hemispheres · main-text",
       loc=IE14 + " line 823 (PDF page 14)",
       snip="Archimedes showed that the surface area A of a sphere with radius r is equal to 4πr2",
       el="main-text", fam="NCERT-Maths-9",
       tr="Formula seed only (sphere SA = 4 pi r^2); the equal-surface-area sphere/cube comparison is not in NCERT",
       note="searched 'equal surface area', sphere+cube in all ncert: no item")
    nc(2, 77, mode="confirm", m="M3", e="Verified",
       seed=STSEED + " · §5.1 समांतर माध्य की दो रोचक विशेषताएँ · main-text",
       loc=ST + " line 705 (PDF page 6)",
       snip="औसत माध्य चरम मूल्यों द्वारा प्रभावित होता है। कोई भी चरम मूल्य, किसी भी तरफ, औसत माध्य को ऊपर या नीचे धकेल सकता है",
       el="main-text", fam="NCERT-Statistics-11",
       tr="Same property; also line 1551 (PDF page 13): mean is 'based on all observations'")
    nc(2, 78, mode="none", note="tokens searched: योगानुपात, एकांतरानुपात, बाह्य पद, मध्य पद, alternendo, invertendo; books checked: all ncert; properties of proportion not taught in Class 9-12")
    nc(2, 79, mode="confirm", m="M3", e="Verified",
       seed=STSEED + " · §5.1 समांतर माध्य की दो रोचक विशेषताएँ · main-text",
       loc=ST + " line 705 (PDF page 6)",
       snip="कोई भी चरम मूल्य, किसी भी तरफ, औसत माध्य को ऊपर या नीचे धकेल सकता है",
       el="main-text", fam="NCERT-Statistics-11",
       tr="Same idea (extreme value pushes mean toward it)")
    nc(2, 80, mode="none", note=NONE_ARITH + "; compound interest half-yearly (topic M4 only, see Q55)")
    nc(2, 81, mode="none", note=NONE_ARITH + "; cost price from SP")
    nc(2, 82, mode="none", note="tokens searched: -1 से गुणा, प्रत्येक प्रेक्षण; books checked: Class 11 khmh1-13, khst1-05; only the k-multiple variance rule (khmh1-13 line 4366), no sign-change statement for mean/median")
    nc(2, 83, mode="none", note=NONE_ARITH + "; successive percentage change on different bases")
    nc(2, 84, mode="none", note="tokens searched: एक प्रेक्षण, माध्य बढ़ना; books checked: khst1-05, khmh1-13; no explicit statement for one observation changed")
    nc(2, 85, mode="none", note=NONE_ARITH + "; ratio sharing")
    nc(2, 86, mode="upgrade", m="M4", e="Verified",
       seed="NCERT · गणित · old/rationalised · Class 11 · Hindi · Ch 8 'अनुक्रम तथा श्रेणी' · Misc Ex Q13-14 (किस्त + ब्याज) · exercise",
       loc="ncert/Class 11/Mathematics/khmh1 - 08 - अनुक्रम तथा श्रेणी.md line 1707 (PDF page 15)",
       snip="किसान ... शेष राशि को ` 500 की वार्षिक किस्त के अतिरिक्त ... 12% वार्षिक ब्याज भी देता है",
       el="exercise", fam="NCERT-Maths-11",
       tr="Instalment-with-interest topic (simple interest on unpaid balance); question needs compound-interest equal instalments", note="topic only")
    nc(2, 87, mode="none", note="tokens searched: समचतुर्भुज, rhombus, विकर्ण; books checked: Class 9 ihmh1/iemh2, Class 10 jhmh1; Heron's formula is not in the new Class 9 books; rhombus only mentioned in iemh2-12 Quadrilaterals (PDF page 6), no area item")
    nc(2, 88, mode="confirm", m="M3", e="Verified",
       seed=STSEED + " · §6 समांतर माध्य, मध्यिका एवं बहुलक की तुलना · main-text",
       loc=ST + " line 1553 (PDF page 13)",
       snip="यह चरम मदों की उपस्थिति से अनुचित रूप से प्रभावित होता है। इस प्रकार के आँकड़ों के लिए मध्यिका अच्छा संक्षेपण है",
       el="main-text", fam="NCERT-Statistics-11",
       tr="Same conclusion; also line 810 (PDF page 7) median unaffected by rise in maximum value")
    nc(2, 89, mode="upgrade", m="M4", e="Verified",
       seed="NCERT · Ganita Manjari Part 2 · NCF-2023 · Class 9 · English · Ch 10 §10.1.2 Mixtures / §10.1.3 weighted mean · main-text",
       loc=IE10 + " line 286 (PDF page 4)",
       snip="Let us consider what happens when things are mixed.",
       el="main-text", fam="NCERT-Maths-9",
       tr="Mixture topic only; question is plain 7:5 ratio share of 240 kg", note="topic only")
    nc(2, 90, mode="upgrade", m="M3", e="Verified",
       seed="NCERT · Computer Science · Class 11 · English (kecs1) · Ch 2 'Encoding Schemes and Number System' · §2.2 · main-text",
       loc=CS2 + " line 836 (PDF page 5)",
       snip="Number systems are also called positional number system because the value of each symbol in a number depends upon its position within the number",
       el="main-text", fam="NCERT-ComputerScience-11",
       tr="Same definition; MCQ asks the distinguishing property (positional vs non-positional)")
    nc(2, 91, mode="confirm", m="M3", e="Verified",
       seed="NCERT · गणित · old/rationalised · Class 11 · Hindi · Ch 13 'सांख्यिकी' · §13.5 · Remark + उदाहरण 13",
       loc=MH13 + " line 4366 (PDF page 28)",
       snip="यदि प्रत्येक प्रेक्षण को k से गुणा किया जाए, तो नए बने प्रेक्षणों का प्रसरण, पूर्व प्रसरण का k2 गुना हो जाता है",
       el="margin-note", fam="NCERT-Maths-11",
       tr="k = 1/3 gives 36/9 = 4; the +2 shift leaves variance unchanged (origin change)")
    nc(2, 92, mode="upgrade", m="M4", e="Verified",
       seed="NCERT · Ganita Manjari Part 2 · NCF-2023 · Class 9 · English · Ch 10 · Exercise Set 10.3 Q1 · exercise",
       loc=IE10 + " line 651 (PDF page 8)",
       snip="What is the percentage of profit on the total sales?",
       el="exercise", fam="NCERT-Maths-9",
       tr="Overall profit% on combined transactions; no equal-SP 20% profit/20% loss item", note="topic only")
    nc(2, 93, mode="confirm", m="M3", e="Verified",
       seed="NCERT · Ganita Manjari Part 2 · NCF-2023 · Class 9 · English · Ch 14 Exercise Set Q5 · exercise",
       loc=IE14 + " line 440 (PDF page 7)",
       snip="A solid metallic cube of side 12 cm is melted and recast into solid cylindrical rods",
       el="exercise", fam="NCERT-Maths-9",
       tr="Same melt-and-recast idea; sphere r=6 -> cone h=6",
       note="Hindi Class 10 ch 12 (jhmh1) lacks the conversion-of-solids section (rationalised); only English Class 9 iemh2 has a melt/recast exercise")
    nc(2, 94, mode="upgrade", m="M4", e="Verified",
       seed="NCERT · गणित मंजरी भाग 1 · NCF-2023 · Class 9 · Hindi · Ch 6 'समष्टि मापन' · opening (concentric running tracks) · main-text",
       loc=IH06 + " lines 29-34 (PDF page 1)",
       snip="बाह्य दौड़-पथों के धावक आंतरिक दौड़-पथों के धावकों से आगे से आरंभ कर रहे हैं",
       el="main-text", fam="NCERT-Maths-9",
       tr="Concentric circles (track gap vs circumference); question gives perimeters 88 and 132 and asks width", note="topic only; no path-width exercise found")
    nc(2, 95, mode="none", note=NONE_ARITH + "; price-consumption percentage")
    nc(2, 96, mode="upgrade", m="M3", e="Verified",
       seed="NCERT · Ganita Manjari Part 2 · NCF-2023 · Class 9 · English · Ch 10 · Exercise Set 10.3 Q1 · exercise",
       loc=IE10 + " line 651 (PDF page 8)",
       snip="A stationery shop owner made `8000 selling books, of which 30% is the profit amount, and `1000 selling book covers, of which 50% is the profit amount.",
       el="exercise", fam="NCERT-Maths-9",
       tr="Same idea (combined profit over two items via weighted mean); question has profit on CP and loss, asks rupee net")
    nc(2, 97, mode="none", note=NONE_ARITH + "; effective yield with reinvested half-yearly SI")
    nc(2, 98, mode="upgrade", m="M3", e="Verified",
       seed="NCERT · गणित · old/rationalised · Class 12 · Hindi · भाग 1 Ch 6 'अवकलज के अनुप्रयोग' · Exercise Q13 · exercise",
       loc="ncert/Class 12/Mathematics/lhmh1 - 06 - अवकलज के अनुप्रयोग.md line 3173 (PDF page 31)",
       snip="ऐसी दो संख्याएँ ज्ञात कीजिए जिनका योग 24 है और जिनका गुणनफल उच्चतम हो।",
       el="exercise", fam="NCERT-Maths-12",
       tr="Two numbers sum 24 -> three positive integers sum 30; answer by equal split (AM-GM), 10x10x10 = 1000")
    nc(2, 99, mode="confirm", m="M2", e="Verified",
       seed="NCERT · गणित · old/rationalised · Class 10 · Hindi · Ch 12 'पृष्ठीय क्षेत्रफल और आयतन' · उदाहरण 7 · worked-example",
       loc="ncert/Class 10/Mathematics/jhmh1 - 12 - पृष्ठीय क्षेत्रफल और आयतन.md line 696 (PDF page 10)",
       snip="एक ठोस खिलौना एक अर्धगोले के आकार का है जिस पर एक लंब वृत्तीय शंकु आरोपित है। इस शंकु की ऊँचाई 2 cm है और आधार का व्यास 4 cm है। इस खिलौने का आयतन निर्धारित कीजिए",
       el="worked-example", fam="NCERT-Maths-10",
       tr="Same hemisphere+cone toy volume (formula (2/3)pi r^3 + (1/3)pi r^2 h); numbers changed to h=4, d=6")
    nc(2, 100, mode="upgrade", m="M3", e="Verified",
       seed="NCERT · Computer Science · Class 11 · English (kecs1) · Ch 2 'Encoding Schemes and Number System' · §2.2.3 Octal Number System · main-text",
       loc=CS2 + " line 1001 (PDF page 7); radix definition line 786 (PDF page 4)",
       snip="Octal number system is called base-8 system; the count of these literals is called the radix or base",
       el="main-text", fam="NCERT-ComputerScience-11",
       tr="Inverse of 'octal digits are 0-7': highest digit 7 implies base >= 8",
       note="two's complement not needed for this paper-2 range")
