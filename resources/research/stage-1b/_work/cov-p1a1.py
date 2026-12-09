R = {}
H12 = "ncert/Class 12/History (English)/"
S12 = "ncert/Class 12/Sociology (English)/"
RSS = "research/_library/ncert-old/ancient-india-rs-sharma/old/english/class-11/rssharma.md"
NIOS = "research/_library/nios/history-315-senior-secondary/2023/english/all/nios315.md"
BIP = "research/_library/ncert-old/modern-india-bipan-chandra/pre-2006/english/class-12/bipan.md"

R["P1-Q001"] = dict(ans="Provides evidence of the reduction of land tax in the Buddha's birthplace", disputed=False,
  acf=["Rummindei/Lumbini pillar marks Buddha's birthplace", "Lumbini village exempted from bali and bhaga reduced to one-eighth"],
  cov=[dict(unit="LIB-rssharma", g="C2", loc=RSS + " · PDF page 103 · Rummindei inscription translation", snip="The village of Lumbini was exempted from bait (iribule) and bhaga (the royal share ol the produce) was reduced to one-eighth."),
       dict(unit="lehs1-04", g="C3", loc=H12 + "lehs1 - 04 - Thinkers, Beliefs and Buildings - Cultural Developments.md · PDF page 15 · sacred sites", snip="Asoka erected a pillar at Lumbini to mark the fact that he had visited the place.")],
  note="NCERT only gives the pillar at Lumbini, not the tax detail; tax reduction comes from R.S. Sharma (OCR text).")

R["P1-Q002"] = dict(ans="Subsistence poverty", disputed=False,
  acf=["Absolute poverty is based on minimum subsistence requirements, hence called subsistence poverty"],
  cov=[], note="No local English source uses the term; needs a sociology/economics coaching book or C.N. Shankar Rao.")

R["P1-Q003"] = dict(ans="Negative pressure in empty pipelines draws in contaminants through leaks and cracks", disputed=False,
  acf=["Intermittent supply empties pipes, creating negative pressure that sucks in contaminants via leaks"],
  cov=[], note="Current affairs (Indore contaminated-water deaths, 2025-26); needs news/article source.")

R["P1-Q004"] = dict(ans="Prince Kumara Kampana, son of Bukka I, as his wife who chronicled his Madurai campaign", disputed=False,
  acf=["Gangadevi wrote Madhura Vijayam", "She was wife of Kumara Kampana, son of Bukka I"],
  cov=[], note="Searched NCERT lehs2-07 and Satish Chandra: no mention of Gangadevi or Kumara Kampana. Needs Wikipedia or a Vijayanagara history text.")

R["P1-Q005"] = dict(ans="Nirguna = formless God; Saguna = anthropomorphic forms with attributes", disputed=False,
  acf=["Saguna = worship of specific deities in anthropomorphic forms", "Nirguna = worship of an abstract form of God"],
  cov=[dict(unit="lehs2-06", g="C2", loc=H12 + "lehs2 - 06 - Bhakti-Sufi Traditions - Changes in Religious Beliefs and Devotional Texts.md · PDF page 4 · intro classification", snip="Nirguna bhakti on the other hand was worship of an abstract form of god.")],
  note="")

R["P1-Q006"] = dict(ans="Mehrgarh", disputed=False,
  acf=["Mehrgarh (Bolan river, Balochistan) is the oldest Neolithic site, c.7000 BCE, earliest agricultural village"],
  cov=[dict(unit="iest1-04", g="C2", loc="ncert/Class 9/Social Science (History-Geography-Politics-Economics)/iest1 - 04 - Early Humans and Beginning of Civilisation.md · PDF page 13", snip="the site of Mehrgarh on the Bolan River (in present-day Pakistan) is the oldest Neolithic site."),
       dict(unit="LIB-nios315", g="C3", loc=NIOS + " · PDF page 24 · Geographical Distribution of the Neolithic Sites", snip="In the northwestern region Mehrgarh is a classic site in the Kachi plains of")],
  note="Not in lehs1-01 English (Mehrgarh absent) nor R.S. Sharma OCR; Class 9 iest1-04 is the best.")

R["P1-Q007"] = dict(ans="Expansion of Indian firms into international production and market networks", disputed=False,
  acf=["TNCs produce goods or market services in more than one country", "Some Indian corporations are becoming transnational"],
  cov=[dict(unit="lesy2-06", g="C2", loc=S12 + "lesy2 - 06 - Globalisation and Social Change.md · PDF page 7 · b. The transnational corporations", snip="TNCs are companies that produce goods or market services in more than one country.")],
  note="")

R["P1-Q008"] = dict(ans="Dara Shikoh", disputed=False,
  acf=["Bernier, a Frenchman, was physician to Prince Dara Shukoh, eldest son of Shah Jahan"],
  cov=[dict(unit="lehs2-05", g="C2", loc=H12 + "lehs2 - 05 - Through the Eyes of Travellers - Perceptions of Society.md · PDF page 8 · 3. Francois Bernier", snip="closely associated with the Mughal court, as a physician to Prince Dara Shukoh, the eldest son of Emperor Shah Jahan")],
  note="")

R["P1-Q009"] = dict(ans="The provision of removable stone slabs or bricks for regular cleaning and maintenance", disputed=False,
  acf=["Main drain channels were covered with loose bricks removable for cleaning (Mackay)"],
  cov=[dict(unit="lehs1-01", g="C2", loc=H12 + "lehs1 - 01 - Bricks, Beads and Bones - The Harappan Civilisation.md · PDF page 7 · Mackay box on drains", snip="The main channels were made of bricks set in mortar and were covered with loose bricks that"),
       dict(unit="LIB-rssharma", g="C3", loc=RSS + " · PDF page 50 · Mohenjo-daro drainage", snip="drains were covered with bricks and some­ times with stone slabs.")],
  note="'Distinguishes from other civilisations' is not explicit; options b/d rejected by general knowledge.")

R["P1-Q010"] = dict(ans="Lord Wellesley", disputed=False,
  acf=["Buchanan was for a few years surgeon to Governor-General Lord Wellesley"],
  cov=[dict(unit="lehs3-09", g="C2", loc=H12 + "lehs3 - 09 - Colonialism and the Countryside - Exploring Official Archives.md · PDF page 10 · box 'Who was Buchanan?'", snip="India, Lord Wellesley. During his stay in Calcutta (present-day")],
  note="Snippet is the line carrying 'Lord Wellesley'; the sentence is 'he was surgeon to the Governor-General ... Lord Wellesley'.")

R["P1-Q011"] = dict(ans="Al-Idrisi under the commission of King Roger II of Sicily", disputed=False,
  acf=["Tabula Rogeriana was made by Al-Idrisi for Roger II of Sicily"],
  cov=[], note="No local mention of Idrisi or Tabula Rogeriana. Needs Wikipedia/general reference.")

R["P1-Q012"] = dict(ans="Allocate a fixed portion of land for indigo under European planters", disputed=False,
  acf=["Champaran peasants compelled by European planters to grow indigo on a fixed share (3/20th) of land"],
  cov=[dict(unit="LIB-bipan", g="C2", loc=BIP + " · 'Champaran Satyagraha (1917)' section (no PDF page markers)", snip="They were compelled to grow indigo on at least 3/20th of their land and to sell"),
       dict(unit="lehs3-11", g="C3", loc=H12 + "lehs3 - 11 - Mahatma Gandhi and the Nationalist Movement - Civil Disobedience and Beyond.md · PDF page 4", snip="harsh treatment of peasants by British indigo planters.")],
  note="The word 'tinkathia' is not in any local text.")

R["P1-Q013"] = dict(ans="Friar Jordanus (Jourdain de Severac)", disputed=False,
  acf=["Mirabilia Descripta authored by Friar Jordanus Catalani of Severac"],
  cov=[], note="No local mention. Needs Wikipedia (Jordan Catala) / Yule's translation.")

R["P1-Q014"] = dict(ans="Pie charts", disputed=False,
  acf=["Sources for religious traditions: sculpture, architecture, stories about preceptors, compositions; no pie charts"],
  cov=[dict(unit="lehs2-06", g="C1", loc=H12 + "lehs2 - 06 - Bhakti-Sufi Traditions - Changes in Religious Beliefs and Devotional Texts.md · PDF page 26 · 9. Reconstructing Histories of Religious Traditions", snip="historians draw on a variety of sources to reconstruct histories of religious traditions – these include sculpture, architecture,")],
  note="Question paraphrases this passage.")

R["P1-Q015"] = dict(ans="21.9%", disputed=False,
  acf=["Planning Commission 2011-12 (Tendulkar) all-India poverty ratio 21.9% (rural 25.7, urban 13.7)"],
  cov=[dict(unit="khec1-08", g="C3", loc="ncert/Class 11/Economics/khec1 - 08 - भारत और इसके पड़ोसी देशों के तुलनात्मक विकास अनुभव.md · PDF page 11 · Table 8.5", snip="गरीबी रेखा से नीचे रहने वाले लोगों का (») (राष्ट्रीय) | 21.9*"),
       dict(unit="lesy1-05", g="C3", loc=S12 + "lesy1 - 05 - Patterns of Social Inequality and Exclusion.md · PDF page 9 · Table 1", snip="PERCENTAGE OF POPULATION LIVING BELOW THE POVERTY LINE, 2011–12")],
  note="khec1-08 Table 8.5 shows 21.9 for India (national poverty line) but no year/agency link in text. Lesy1-05 table is 2011-12 by group, no overall figure. Needs PIB/NITI press note.")

R["P1-Q016"] = dict(ans="1565", disputed=False,
  acf=["Vijayanagara sacked in 1565 after Rama Raya's defeat"],
  cov=[dict(unit="lehs2-07", g="C2", loc=H12 + "lehs2 - 07 - An Imperial Capital - Vijayanagara.md · PDF page 1 · chapter opening", snip="In 1565 the city was sacked and subsequently deserted.")],
  note="")

R["P1-Q017"] = dict(ans="Remittance", disputed=False,
  acf=["Money sent home by migrants/family members abroad is called remittance"],
  cov=[dict(unit="lesy2-04", g="C3", loc=S12 + "lesy2 - 04 - Change and Development in Rural Society.md · PDF page 12 · Kerala para", snip="a large number of families are dependent on remittances from abroad.")],
  note="Term used but not defined; other options are easily rejected. Also kesy1-03 PDF page 4 'stop sending remittance to their wives' (not graded).")

R["P1-Q018"] = dict(ans="Marco Polo in Il Milione", disputed=True,
  acf=["Marco Polo (13th c.) described temple dancing girls of Ma'bar/Pandya kingdom"],
  cov=[], note="Disputed in Stage 1. No local text mentions devadasis; Satish Chandra mentions Marco Polo only for Kerala/Cholas. Needs a specialist source.")

R["P1-Q019"] = dict(ans="1793", disputed=False,
  acf=["Permanent Settlement in Bengal came into operation in 1793"],
  cov=[dict(unit="lehs3-09", g="C2", loc=H12 + "lehs3 - 09 - Colonialism and the Countryside - Exploring Official Archives.md · PDF page 2 · sec 1", snip="come into operation in 1793. The East India Company had fixed the revenue that each zamindar")],
  note="")

R["P1-Q020"] = dict(ans="Jarawas", disputed=False,
  acf=["Andaman tribes Onges, Jarawas, Great Andamanese, Shompens foresaw the tsunami from experiential knowledge of the environment"],
  cov=[dict(unit="kesy1-04", g="C2", loc="ncert/Class 11/Sociology (English)/kesy1 - 04 - Culture and Socialisation.md · PDF page 2 · tsunami example", snip="the ‘primitive’ tribal communities in the islands like the Onges, Jarawas, Great Andamanese or Shompens")],
  note="Bhils, Todas, Santhals are not Andaman tribes (general knowledge).")

R["P1-Q021"] = dict(ans="The Minister of War and Peace", disputed=False,
  acf=["Mahasandhivigrahika = minister for war and peace (Harisena)"],
  cov=[dict(unit="LIB-nios315", g="C2", loc=NIOS + " · PDF page 111 · Gupta administration", snip="a mahasandhivigrahika (minister for war and peace)")],
  note="")

R["P1-Q022"] = dict(ans="Austerity and distance from worldly power", disputed=False,
  acf=["A major feature of the Chishti tradition was austerity, including distance from worldly power"],
  cov=[dict(unit="lehs2-06", g="C1", loc=H12 + "lehs2 - 06 - Bhakti-Sufi Traditions - Changes in Religious Beliefs and Devotional Texts.md · PDF page 20 · sufis and the state", snip="A major feature of the Chishti tradition was austerity, including maintaining a distance from worldly power.")],
  note="")

R["P1-Q023"] = dict(ans="Panchamas", disputed=False,
  acf=["Outcastes outside the four varnas are sometimes called panchamas or the fifth category"],
  cov=[dict(unit="lesy1-03", g="C2", loc=S12 + "lesy1 - 03 - Social Institutions - Continuity and Change.md · PDF page 2 · caste and the caste system", snip="sometimes refered to as the panchamas or fifth category."),
       dict(unit="kesy1-02", g="C2", loc="ncert/Class 11/Sociology (English)/kesy1 - 02 - Terms, Concepts and Their Use in Sociology.md · PDF page 8", snip="the Panchamas, sometimes called the ‘outcastes’ are inferior to all other")],
  note="")

R["P1-Q024"] = dict(ans="Information technology revolution", disputed=False,
  acf=["Globalisation of finance mainly due to the IT revolution"],
  cov=[dict(unit="lesy2-06", g="C1", loc=S12 + "lesy2 - 06 - Globalisation and Social Change.md · PDF page 8 · e. Globalisation of finance", snip="for the first time, mainly due to the information technology revolution, there has been a globalisation of finance.")],
  note="")

R["P1-Q025"] = dict(ans="Their systematic exclusion from higher administrative posts", disputed=False,
  acf=["Middle and upper classes hit by exclusion from well-paid higher posts in administration (and loss of state employment)"],
  cov=[dict(unit="LIB-bipan", g="C1", loc=BIP + " · 'The Revolt of 1857' causes, social/economic (no PDF page markers)", snip="The middle and upper classes of Indian society, particularly in the North, Were hard hit by their exclusion from the well-paid higher posts")],
  note="Bipan lists exclusion as a cause for the Revolt; the question's 'early phase of British rule' wording is a paraphrase.")
