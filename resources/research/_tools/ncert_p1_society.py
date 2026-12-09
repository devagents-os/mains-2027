# -*- coding: utf-8 -*-
def register(nc):
    S1 = "ncert/Class 12/Sociology/lhsy1 - "
    S2 = "ncert/Class 12/Sociology/lhsy2 - "
    IS = "NCERT · भारतीय समाज (Indian Society) · old/rationalised · Class 12 · Hindi · "
    SC = "NCERT · भारत में सामाजिक परिवर्तन एवं विकास (Social Change and Development in India) · Class 12 · Hindi · "

    nc(1, 2, mode="none",
       note="tokens searched: निरपेक्ष गरीबी, गरीबी+निर्वाह, निर्धनता+निरपेक्ष, subsistence; books checked: Class 11 Sociology khsy1/khsy2, Class 11/10 Economics, Class 12 Geography lhgy1 (HDI/poverty), Class 12 Sociology. Only generic poverty mentions (khsy1 Ch1 p9 poverty box); no 'absolute = subsistence poverty' term.")

    nc(1, 3, mode="none",
       note="tokens searched: पाइप+संदूषण, पाइपलाइन, जल आपूर्ति, negative pressure; books checked: Class 12 Geography lhgy2 Ch4 जल-संसाधन, lhgy1 Ch7 (pipelines = transport only). No intermittent-supply contamination seed.")

    nc(1, 7, mode="confirm", m="M3", e="Verified",
       seed=SC + "Ch 6 'भूमंडलीकरण और सामाजिक परिवर्तन' · intro questions + §ब 'पारराष्ट्रीय निगम' · main-text",
       loc=S2 + "06 - भूमंडलीकरण और सामाजिक परिवर्तन.md lines 78-79 (PDF page 3) and 322 (PDF page 8)",
       snip="उसने बड़े भारतीय निगमों के पारराष्ट्रीय (ट्रांसनेशनल) निगम बन जाने की संभावनाओं को कैसे प्रभावित किया है?",
       el="main-text", fam="NCERT-Sociology-12",
       tr="NCERT only says some Indian corporations are becoming transnational (line 322); question asks the broader trend (expansion into international production/market networks).")

    nc(1, 15, mode="none",
       note="tokens searched: 21.9, 2011-12+गरीबी रेखा, गरीबी रेखा, प्रतिशत+2011; books checked: Class 10/11/12 Economics, Class 10 Political Science, Class 11/12 Sociology, Class 9 Economics folder is empty. No NCERT figure for the Planning Commission 2011-12 estimate.")

    nc(1, 17, mode="confirm", m="M4", e="Verified",
       seed=SC + "Ch 4 'ग्रामीण समाज में विकास एवं परिवर्तन' · Kerala para · main-text",
       loc=S2 + "04 - ग्रामीण समाज में विकास एवं परिवर्तन.md line 530 (PDF page 12)",
       snip="एक बड़ी संख्या में परिवार विदेश से भेजे जाने वाले धन पर निर्भर हैं।",
       el="main-text", fam="NCERT-Sociology-12",
       tr="Hindi text says 'विदेश से भेजे जाने वाला धन' (remittance not named as a term); question asks the term 'remittance'. Searched also प्रेषित/विप्रेषण/प्रेषण/रेमिटेंस: 0 relevant hits.")

    nc(1, 20, mode="confirm", m="M2", e="Verified",
       seed="NCERT · समाजशास्त्र परिचय (Introducing Sociology) · old/rationalised · Class 11 · Hindi · Ch 4 'संस्कृति तथा समाजीकरण' · opening section (tsunami example) · main-text",
       loc="ncert/Class 11/Sociology/khsy1 - 04 - संस्कृति तथा समाजीकरण.md lines 189-194 (PDF page 4)",
       snip="द्वीपों में रहने वाली 'आदिम' जनजातियों ने जैसे कि ओंगे, जारवा, ग्रेट अंडमानी और शोंपेन ... अनुभवी जानकारी के आधार पर आपदा का पूर्वानुमान लगा लिया",
       el="main-text", fam="NCERT-Sociology-11",
       tr="Seed names Jarawas among four Andaman/Nicobar tribes with experiential knowledge; question asks which of Bhil/Jarawa/Toda/Santhal. Confirmed in Hindi khsy1.")

    nc(1, 23, mode="confirm", m="M2", e="Verified",
       seed=IS + "Ch 3 'सामाजिक संस्थाएँ - निरंतरता एवं परिवर्तन' · §3.1 जाति एवं जाति व्यवस्था · main-text",
       loc=S1 + "03 - सामाजिक संस्थाएँ - निरंतरता एवं परिवर्तन.md lines 54-55 (PDF page 2)",
       snip="'जाति बहिष्कृत', विदेशियों, दासों, युद्धों में पराजित लोगों एवं अन्य लोगों से मिलकर बना है। इन्हें कभी-कभी 'पंचम' या पाँचवीं श्रेणी भी कहा जाता है।",
       el="main-text", fam="NCERT-Sociology-12",
       tr="Question asks the term for those outside the four varnas; NCERT gives 'पंचम'.")

    nc(1, 24, mode="confirm", m="M1", e="Verified",
       seed=SC + "Ch 6 'भूमंडलीकरण और सामाजिक परिवर्तन' · §य 'वित्त का भूमंडलीकरण' · main-text",
       loc=S2 + "06 - भूमंडलीकरण और सामाजिक परिवर्तन.md lines 382-383 (PDF page 8)",
       snip="मुख्य रूप से सूचना प्रौद्योगिकी की क्रांति के कारण, पहली बार, वित्त का भूमंडलीकरण हुआ है।",
       el="main-text", fam="NCERT-Sociology-12",
       tr="Near-verbatim; question turns it into a 'primarily attributed to' MCQ.")

    nc(1, 26, mode="confirm", m="M4", e="Verified",
       seed=IS + "Ch 2 'भारतीय समाज की जनसांख्यिकीय संरचना' · जन्म दर/प्रजनन para · main-text",
       loc=S1 + "02 - भारतीय समाज की जनसांख्यिकीय संरचना.md lines 638-640 (PDF page 12)",
       snip="जब एक बार शिशु मृत्यु दरों में गिरावट आ जाती है और शिक्षा और जागरूकता के स्तरों में ... वृद्धि हो जाती है तो फिर परिवार का आकार छोटा होने लगता है।",
       el="main-text", fam="NCERT-Sociology-12",
       tr="NCERT links education/awareness to smaller family size; no explicit 'literacy-fertility' relationship statement. Concept seed only.")

    nc(1, 27, mode="confirm", m="M1", e="Verified",
       seed=IS + "Ch 2 'भारतीय समाज की जनसांख्यिकीय संरचना' · §2.2 सामान्य संकल्पनाएँ एवं संकेतक (लिंग अनुपात) · main-text",
       loc=S1 + "02 - भारतीय समाज की जनसांख्यिकीय संरचना.md lines 346-350 (PDF page 8); glossary lhsy1 - gl line 398 (PDF page 7) 'पुत्र-अधिमान्यता'",
       snip="चीन, दक्षिण कोरिया और विशेषतः भारत जैसे कुछ देशों में स्त्री-पुरुष अनुपात घटता जा रहा है ... 'बेटे को अधिमान्यता' दी जाती है और बालिका शिशुओं की उपेक्षा की जाती है।",
       el="main-text", fam="NCERT-Sociology-12",
       tr="Hindi has 'बेटे को अधिमान्यता' (not 'पुत्र-पक्षपात'); sense identical.")

    nc(1, 30, mode="none",
       note="tokens searched: भरिया, Bharia, मक्का+मोटे अनाज; books checked: Class 11/12 Sociology, Class 12 Geography (all ncert, 'भरिया' 0 hits). Existing non-NCERT finding stands.")

    nc(1, 32, mode="none",
       note="tokens searched: मध्य प्रदेश+जनजाति, भील, अनुसूचित जनजाति साक्षरता; books checked: Class 12 Sociology lhsy1 Ch3 (tribes: only all-India 8% / 85% core-region figures, line 527 PDF page 10), lhsy1 Ch1. No MP ST statistics.")

    nc(1, 33, mode="confirm", m="M2", e="Verified",
       seed=IS + "Ch 6 'सांस्कृतिक विविधता की चुनौतियाँ' · धार्मिक समुदाय (जैन) · main-text (same Census religion paragraph)",
       loc=S1 + "06 - सांस्कृतिक विविधता की चुनौतियाँ.md lines 725-728 (PDF page 15); Jain 0.4% also line 412 (PDF page 9)",
       snip="जैनों का सर्वाधिक अनुपात महाराष्ट्र (1.3%), दिल्ली और गुजरात 1% में पाया जाता है।",
       el="main-text", fam="NCERT-Sociology-12",
       tr="EDITION CHECK: Hindi lhsy1 Ch 6 (Reprint 2026-27) says Maharashtra (1.3%), Delhi and Gujarat (1%) - same as English (Maharashtra, Delhi, Gujarat). Rajasthan is NOT listed for Jains in this passage (Rajasthan appears only in the Muslims para: 'राजस्थान में उनके काफ़ी बड़े आंतर निवास'). The question key (Maharashtra, Rajasthan, Gujarat) does not match NCERT on Rajasthan; only Maharashtra and Gujarat agree. Original is a running paragraph after Sikhs/Buddhists, not set in a side box in the Hindi file. Keep M2 (Probable).")

    nc(1, 35, mode="none",
       note="tokens searched: बैगा, बैगाचक, डिंडोरी, Baiga; books checked: all ncert Class 9-12 (only unrelated 'रिबैगाड' Biology hit). No NCERT seed.")

    nc(1, 36, mode="confirm", m="M1", e="Verified",
       seed=IS + "Ch 5 'सामाजिक विषमता एवं बहिष्कार के स्वरूप' · §5.1 सामाजिक विषमता · main-text",
       loc=S1 + "05 - सामाजिक विषमता एवं बहिष्कार के स्वरूप.md lines 135-136 (PDF page 4); intro at line 123 (PDF page 3)",
       snip="प्रतिष्ठा और शैक्षणिक योग्यताओं के रूप में सांस्कृतिक पूँजी; सामाजिक संगतियों एवं संपर्कों के जाल के रूप में सामाजिक पूँजी (बोर्दयू 1986)",
       el="main-text", fam="NCERT-Sociology-12",
       tr="Hindi: 'प्रतिष्ठा एवं शैक्षणिक योग्यताओं' (English: educational qualifications and status).")

    nc(1, 38, mode="confirm", m="M1", e="Verified",
       seed=SC + "Ch 6 'भूमंडलीकरण और सामाजिक परिवर्तन' · §अ उदारीकरण की नीति · main-text",
       loc=S2 + "06 - भूमंडलीकरण और सामाजिक परिवर्तन.md lines 291-295 (PDF page 7)",
       snip="संरचनात्मक समायोजन की नीति अपनानी होती है। इन समायोजनों का अर्थ सामान्यतः सामाजिक क्षेत्रों जैसे स्वास्थ्य, शिक्षा एवं सामाजिक सुरक्षा में राज्य के व्यय में कटौती है।",
       el="main-text", fam="NCERT-Sociology-12",
       tr="Near-verbatim; IMF loan conditions context.")

    nc(1, 48, mode="confirm", m="M1", e="Verified",
       seed=IS + "Ch 5 'सामाजिक विषमता एवं बहिष्कार के स्वरूप' · §5.1 सामाजिक विषमता · main-text",
       loc=S1 + "05 - सामाजिक विषमता एवं बहिष्कार के स्वरूप.md line 144 (PDF page 4)",
       snip="सामाजिक संसाधनों तक असमान पहुँच की पद्धति ही साधारणतया सामाजिक विषमता कहलाती है।",
       el="main-text", fam="NCERT-Sociology-12",
       tr="Hindi term is 'सामाजिक विषमता' (English 'social inequality'); option 'सामाजिक असमानता' is the same concept.")

    nc(1, 49, mode="confirm", m="M1", e="Verified",
       seed=IS + "Ch 2 'भारतीय समाज की जनसांख्यिकीय संरचना' · §2.2 सामान्य संकल्पनाएँ एवं संकेतक · main-text",
       loc=S1 + "02 - भारतीय समाज की जनसांख्यिकीय संरचना.md lines 314-316 (PDF page 7)",
       snip="मातृ-मृत्यु दर उन स्त्रियों की संख्या की सूचक है जो जीवित प्रसूति के 1,00,000 मामलों में अपने बच्चे को जन्म देते समय मृत्यु को प्राप्त हो जाती हैं।",
       el="main-text", fam="NCERT-Sociology-12",
       tr="Near-verbatim.")

    nc(1, 50, mode="confirm", m="M2", e="Verified",
       seed=IS + "Ch 1 'भारतीय समाज - एक परिचय' · समाजशास्त्रीय कल्पना / स्ववाचकता para · main-text",
       loc=S1 + "01 - भारतीय समाज - एक परिचय.md lines 64-69 (PDF page 2)",
       snip="इसे 'स्ववाचक' या कभी-कभी आत्मवाचक कहा जाता है। यह अपने बारे में सोचने, अपनी दृष्टि को लगातार अपनी तरफ़ घुमाने ... की क्षमता है। परंतु यह स्वनिरीक्षण आलोचनात्मक होना चाहिए",
       el="main-text", fam="NCERT-Sociology-12",
       tr="Hindi term is 'स्ववाचक/आत्मवाचक' (not 'आत्म-प्रतिबिंबशीलता'); concept identical to English 'self-reflexivity'.")
