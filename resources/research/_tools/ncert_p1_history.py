# -*- coding: utf-8 -*-
H12 = "ncert/Class 12/History/"
C1 = H12 + "lhhs1 - 01 - ईंटें मनके तथा अस्थियाँ - हड़प्पा सभ्यता.md"
C2 = H12 + "lhhs1 - 02 - राजा किसान और नगर - आरंभिक राज्य और अर्थव्यवस्थाएँ.md"
C3 = H12 + "lhhs1 - 03 - बंधुत्व जाति तथा वर्ग - आरंभिक समाज.md"
C4 = H12 + "lhhs1 - 04 - विचारक विश्वास और इमारतें - सांस्कृतिक विकास.md"
C5 = H12 + "lhhs2 - 05 - यात्रियों के नजरिए - समाज के बारे में उनकी समझ.md"
C6 = H12 + "lhhs2 - 06 - भक्ति-सूफी परंपराएँ.md"
C7 = H12 + "lhhs2 - 07 - एक साम्राज्य की राजधानी - विजयनगर.md"
C8 = H12 + "lhhs2 - 08 - किसान जमींदार और राज्य.md"
C9 = H12 + "lhhs3 - 09 - उपनिवेशवाद और देहात.md"
C11 = H12 + "lhhs3 - 11 - महात्मा गाँधी और राष्ट्रीय आंदोलन.md"
J2 = "ncert/Class 10/History/jhss3 - 02 - भारत में राष्ट्रवाद.md"
K2 = "ncert/Class 11/History/khhs1 - 02 - तीन महाद्वीपों में फैला हुआ साम्राज्य.md"
K6 = "ncert/Class 11/History/khhs1 - 06 - मूल निवासियों का विस्थापन.md"
T1 = "NCERT · भारतीय इतिहास के कुछ विषय भाग 1 (Themes in Indian History I) · old/rationalised (Reprint 2026-27) · Class 12 · Hindi · "
T2 = T1.replace("भाग 1 (Themes in Indian History I)", "भाग 2 (Themes in Indian History II)")
T3 = T1.replace("भाग 1 (Themes in Indian History I)", "भाग 3 (Themes in Indian History III)")


def register(nc):
    nc(1, 1, mode="upgrade", m="M3", e="Verified",
       seed=T1 + "Ch 4 'विचारक, विश्वास और इमारतें' · sacred sites section · main-text (Ashoka pillar at Lumbini)",
       loc=C4 + " line 846 (PDF page 15)",
       snip="असोक ने लुम्बिनी की अपनी यात्रा की याद में एक स्तंभ बनवाया",
       el="main-text", fam="NCERT-History-12",
       tr="NCERT gives only the Lumbini pillar commemorating Ashoka's visit; the tax-reduction (bali/bhaga) detail is not in the local Hindi text (Ch 2 PDF page 6 has Rummindei only as a map label)")
    nc(1, 4, mode="none", note="tokens searched: गंगादेवी, मदुरा, कम्पन, कुमार; books checked: Class 12 History lhhs1-3, Class 11 khhs1 (no hit)")
    nc(1, 5, mode="confirm", m="M2", e="Verified",
       seed=T2 + "Ch 6 'भक्ति-सूफी परंपराएँ' · intro classification (+ Kabir/Nanak sections) · main-text",
       loc=C6 + " line 224-226 (PDF page 4); Nanak line 1469 (PDF page 23)",
       snip="भक्ति परंपरा को दो मुख्य वर्गों में बाँटते हैंः सगुण (विशेषण सहित) और निर्गुण (विशेषण विहीन)",
       el="main-text", fam="NCERT-History-12",
       tr="NCERT defines saguna/nirguna (abstract formless God) and says Nanak preached nirguna bhakti; MCQ asks for the most accurate distinction")
    nc(1, 6, mode="confirm", m="M4", e="Verified",
       seed=T1 + "Ch 1 'ईंटें, मनके तथा अस्थियाँ' · section 2 early Harappan cultures, Map 2 (Amri-Nal) · main-text/map",
       loc=C1 + " line 176 (PDF page 2); Map 2 line 209-228 (PDF page 3)",
       snip="विकसित हड़प्पा संस्कृति कुछ ऐसे स्थानों पर पनपी जहाँ पहले आरंभिक हड़प्पा संस्कृतियाँ अस्तित्व में थीं",
       el="main-text", fam="NCERT-History-12",
       tr="Local Hindi text does not name Mehrgarh at all (only early-Harappan continuity, Amri-Nal on map); Mehrgarh answer is not from NCERT")
    nc(1, 8, mode="confirm", m="M1", e="Verified",
       seed=T2 + "Ch 5 'यात्रियों के नज़रिए' · 'फ्रांस्वा बर्नियरः एक विशिष्ट चिकित्सक' · main-text",
       loc=C5 + " line 521-522 (PDF page 8)",
       snip="पहले सम्राट शाहजहाँ के ज्येष्ठ पुत्र दारा शिकोह के चिकित्सक के रूप में",
       el="main-text", fam="NCERT-History-12", tr="sentence -> MCQ")
    nc(1, 9, mode="confirm", m="M3", e="Verified",
       seed=T1 + "Ch 1 · sec 3 नगर-नियोजन / जल निकास प्रणाली · side-box (Mackay on drains)",
       loc=C1 + " line 524-531 (PDF page 7)",
       snip="मुख्य नाले गारे में जमाई गई ईंटों से बने थे और इन्हें ऐसी ईंटों से ढँका गया था जिन्हें सफ़ाई के लिए हटाया जा सके",
       el="side-box", fam="NCERT-History-12",
       tr="NCERT describes removable covering and sumps; the distinguishes-from-other-Bronze-Age-civilizations framing is the examiner's")
    nc(1, 10, mode="confirm", m="M1", e="Verified",
       seed=T3 + "Ch 9 'उपनिवेशवाद और देहात' · sec 2.1 Buchanan box · side-box",
       loc=C9 + " line 805-807 (PDF page 10)",
       snip="कुछ वर्षों तक, वह भारत के गर्वनर जनरल लार्ड बेलेश्ली का शल्य-चिकित्सक रहा।",
       el="side-box", fam="NCERT-History-12", tr="box sentence -> MCQ")
    nc(1, 11, mode="none", note="tokens searched: इदरीसी, इदरिस, रोजर, सिसिली, Tabula; books checked: Class 12 History lhhs1-3, Class 11 khhs1, whole ncert (no hit)")
    nc(1, 12, mode="upgrade", m="M3", e="Verified",
       seed=T3 + "Ch 11 'महात्मा गाँधी और राष्ट्रीय आंदोलन' · sec 1 · main-text (Champaran peasant approaches Gandhi); also Class 10 Hindi jhss3 Ch 2",
       loc=C11 + " line 214 (PDF page 4); " + J2 + " line 161-163 (PDF page 3)",
       snip="1917 में उन्होंने बिहार के चंपारन इलाक़े का दौरा किया और दमनकारी बागान व्यवस्था के ख़िलाफ़ किसानों को संघर्ष के लिए प्रेरित किया",
       el="main-text", fam="NCERT-History-10",
       tr="NCERT names only the oppressive planter system; tinkathia and the fixed-land indigo obligation are not in the local Hindi text")
    nc(1, 13, mode="none", note="tokens searched: जॉर्डन, ओडोरिक, Mirabilia, पूर्व के चमत्कार; books checked: Class 12 History lhhs1-3, Class 11 khhs1 (no hit)")
    nc(1, 14, mode="confirm", m="M2", e="Verified",
       seed=T2 + "Ch 6 · closing section on sources · main-text",
       loc=C6 + " line 1604-1605 (PDF page 25)",
       snip="इतिहासकार धार्मिक परंपरा के इतिहास के पुनर्निर्माण के लिए अनेक स्रोतों का उपयोग करते हैं—जैसे मूर्तिकला, स्थापत्य",
       el="main-text", fam="NCERT-History-12", tr="list of sources -> NOT-a-source MCQ; pie charts is an absurd distractor")
    nc(1, 16, mode="confirm", m="M1", e="Verified",
       seed=T2 + "Ch 7 'एक साम्राज्य की राजधानी: विजयनगर' · chapter opening + sec 1 · main-text",
       loc=C7 + " line 27 (PDF page 1); line 256 (PDF page 4)",
       snip="1565 में इस पर आक्रमण कर इसे लूटा गया और बाद में यह उजड़ गया।",
       el="main-text", fam="NCERT-History-12", tr="sentence -> year MCQ")
    nc(1, 18, mode="none", note="tokens searched: देवदासी, मार्को पोलो, इदरीसी, मसूदी; books checked: Class 12 History lhhs1-3, Class 11 khhs1. Marco Polo appears only in the Ch 5 traveller timeline (lhhs2-05 line 1588, PDF page 23), no devadasi text")
    nc(1, 19, mode="confirm", m="M1", e="Verified",
       seed=T3 + "Ch 9 · sec 1 बंगाल और जमींदार · main-text",
       loc=C9 + " line 194 (PDF page 3); also line 114 (PDF page 2)",
       snip="जब 1793 में बंगाल में इस्तमरारी बंदोबस्त",
       el="main-text", fam="NCERT-History-12", tr="Hindi term is इस्तमरारी बंदोबस्त; year in text -> MCQ")
    nc(1, 21, mode="none", note="tokens searched: महासंधिविग्रहिक, संधिविग्रह, युद्ध और शांति; books checked: Class 12 History lhhs1-3, Class 11 khhs1, Class 9 iest1 (no hit)")
    nc(1, 22, mode="confirm", m="M1", e="Verified",
       seed=T2 + "Ch 6 · sec 7.4 'सूफ़ी और राज्य' · main-text",
       loc=C6 + " line 1213-1214 (PDF page 19)",
       snip="चिश्ती संप्रदाय की एक और विशेषता संयम और सादगी का जीवन था जिसमें सत्ता से दूर रहने पर बल दिया जाता था",
       el="main-text", fam="NCERT-History-12",
       tr="Hindi says एक और विशेषता (English a major feature); content identical")
    nc(1, 25, mode="none", note="tokens searched: उच्च पदों, ऊँचे पदों, मध्यम वर्ग, अलगाव; books checked: Class 12 lhhs3-09/10/11, Class 10 jhss3 (no hit). Existing finding is old Bipan Chandra text in research/_library, not in ncert/")
    nc(1, 28, mode="confirm", m="M3", e="Verified",
       seed=T1 + "Ch 3 'बंधुत्व, जाति तथा वर्ग' · sec on untouchables (चाण्डाल) · main-text",
       loc=C3 + " line 944-971 (PDF page 14)",
       snip="श्वैन-त्सांग (लगभग सातवीं शताब्दी ईसवी) कहता है कि वधिक और सफ़ाई करने वालों को नगर से बाहर रहना पड़ता था।",
       el="main-text", fam="NCERT-History-12",
       tr="Hindi gives the clapper (करताल) to Fa-Xian and outside-city residence to Xuanzang; the examiner merges them into wood-striking under Xuanzang")
    nc(1, 29, mode="none", note="tokens searched: दयानंद, दयान, आर्य समाज; books checked: Class 12 lhhs3, Class 10 jhss3, Class 9 iest, Class 11 khhs1 (no hit)")
    nc(1, 31, mode="upgrade", m="M2", e="Verified",
       seed="NCERT · विश्व इतिहास के कुछ विषय (Themes in World History) · Class 11 · Hindi · Ch 6 'मूल निवासियों का विस्थापन' · timeline · table",
       loc=K6 + " line 455-459 (PDF page 9)",
       snip="राबर्ट क्लाइव ने बंगाल के नवाब को प्लासी के युद्ध में पराजित किया (1757)",
       el="table", fam="NCERT-History-11",
       tr="timeline entry does not name Siraj-ud-daulah; lhhs3-10 line 486 (PDF page 7) mentions Plassey only in passing")
    nc(1, 34, mode="confirm", m="M3", e="Verified",
       seed="NCERT · भारत और समकालीन विश्व-2 · Class 10 · Hindi · Ch 2 'भारत में राष्ट्रवाद' · sec 1 पहला विश्वयुद्ध, ख़िलाफ़त और असहयोग · main-text; also Class 12 lhhs3 Ch 11 Khilafat box",
       loc=J2 + " line 239-244 (PDF page 4); " + C11 + " line 319-326 (PDF page 5)",
       snip="ख़लीफ़ा ऑटोमन सम्राट पर एक बहुत सख्त शांति संधि थोपी जाएगी",
       el="main-text", fam="NCERT-History-10",
       tr="NCERT says very harsh peace treaty on Ottoman Turkey but does not name Sevres")
    nc(1, 37, mode="upgrade", m="M1", e="Verified",
       seed="NCERT · विश्व इतिहास के कुछ विषय · Class 11 · Hindi · Ch 2 'तीन महाद्वीपों में फैला हुआ साम्राज्य' · timeline 1100-50 · table",
       loc=K2 + " line 440 (PDF page 8)",
       snip="कल्हण द्वारा राजतरंगिणी की रचना",
       el="table", fam="NCERT-History-11", tr="timeline entry; the Banabhatta/Megasthenes/Bilhana distractors are the examiner's")
    nc(1, 39, mode="confirm", m="M2", e="Verified",
       seed=T3 + "Ch 9 · sec 1 बंगाल और जमींदार · main-text",
       loc=C9 + " line 208 (PDF page 3)",
       snip="शमींदारों के नीचे अनेक (कभी-कभी तो 400 तक) गाँव होते थे।",
       el="main-text", fam="NCERT-History-12",
       tr="NCERT context is colonial Bengal under the Company, not the Mughal period")
    nc(1, 40, mode="confirm", m="M1", e="Verified",
       seed=T3 + "Ch 9 · sec 1 (aims of the Permanent Settlement) · main-text",
       loc=C9 + " line 183-186 (PDF page 3)",
       snip="आशा थी कि इस प्रक्रिया से छोटे किसानों (योमॅन) और धनी भूस्वामियों का एक ऐसा वर्ग उत्पन्न हो जाएगा",
       el="main-text", fam="NCERT-History-12", tr="officials hoped -> British officials expected")
    nc(1, 41, mode="confirm", m="M1", e="Verified",
       seed=T2 + "Ch 8 'किसान, जमींदार और राज्य' · timeline of Mughal empire; also Ch 7 timeline",
       loc=C8 + " line 1582-1583 (PDF page 26); " + C7 + " line 1407 (PDF page 24)",
       snip="दिल्ली के सुलतान, इब्राहिम लोदी को पानीपत में हराकर बाबर पहला",
       el="table", fam="NCERT-History-12", tr="timeline entry -> year MCQ")
    nc(1, 42, mode="none", note="tokens searched: कायस्थ, लिपिक, भूमि अनुदान, लेखक; books checked: Class 12 lhhs1-3, Class 11 khhs1 (no kayastha hit)")
    nc(1, 43, mode="none", note="tokens searched: मआसिर, आलमगीर, साकी, मुस्तैद, ख़ाफ़ी, भीमसेन; books checked: Class 12 lhhs2-05/08, Class 11 khhs1 (no hit)")
    nc(1, 44, mode="confirm", m="M1", e="Verified",
       seed=T3 + "Ch 9 · sec 3 दक्कन दंगा आयोग · main-text",
       loc=C9 + " line 2111-2114 (PDF page 29)",
       snip="आयोग ने एक रिपोर्ट तैयार की जो 1878 में ब्रिटिश पार्लियामेंट में पेश की गई।",
       el="main-text", fam="NCERT-History-12", tr="sentence -> year MCQ")
    nc(1, 45, mode="none", note="tokens searched: सैयद अहमद, सैय्यद, अंदरूनी भय; books checked: Class 12 lhhs3-10/11, Class 10 jhss3 (no hit). Existing finding is old Bipan Chandra text in research/_library, not in ncert/")
    nc(1, 46, mode="none", note="tokens searched: भगत सिंह, बटुकेश्वर, असेंबली; books checked: Class 12 lhhs3-11, Class 10 jhss3-02 (no hit). Existing finding is old Bipan Chandra text in research/_library, not in ncert/")
    nc(1, 47, mode="upgrade", m="M4", e="Verified",
       seed=T1 + "Ch 2 'राजा, किसान और नगर' · Maurya sources section · main-text (Megasthenes as a source)",
       loc=C2 + " line 346-350 (PDF page 5)",
       snip="चंद्रगुप्त मौर्य के दरबार में आए यूनानी राजदूत मेगस्थनीश द्वारा लिखा गया विवरण",
       el="main-text", fam="NCERT-History-12",
       tr="NCERT mentions Megasthenes only as a source; the six military boards are not in the text")
