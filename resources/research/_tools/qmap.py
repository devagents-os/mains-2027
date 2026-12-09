# -*- coding: utf-8 -*-
"""Question -> folder / level / gist mapping for MPSI Mains (papers sat 29-Apr-2026).
Shared by build_structure.py and build_reports.py. Edit here, then re-run the builders."""

P1A = "paper-1/part-a-history-society/"
P1B = "paper-1/part-b-polity-governance-social-justice/"
P2A = "paper-2/part-a-ca-st-economy-environment-security/"
P2B = "paper-2/part-b-reasoning-numeracy/"

# folder key -> (path, syllabus item label)
FOLDERS = {
    "1A1a": (P1A + "01-indian-history/ancient", "P1-A (i) Indian history - ancient (Harappa, Maurya, Gupta, Harsha)"),
    "1A1b": (P1A + "01-indian-history/medieval", "P1-A (i) Indian history - medieval (travellers, bhakti-sufi, Vijayanagara, Mughal)"),
    "1A1c": (P1A + "01-indian-history/modern", "P1-A (i) Indian history - modern (Company, 1857, colonial cities, Gandhi, Constitution-making)"),
    "1A2": (P1A + "02-post-independence-consolidation", "P1-A (ii) Post-independence consolidation"),
    "1A3": (P1A + "03-indian-society-diversity", "P1-A (iii) Indian society, diversity"),
    "1A4": (P1A + "04-demography-india-mp-tribes", "P1-A (iv) Demography of India & MP, MP tribes"),
    "1A5": (P1A + "05-women-population-poverty-urbanisation", "P1-A (v) Women, population, poverty, urbanisation"),
    "1A6": (P1A + "06-globalisation-indian-society", "P1-A (vi) Globalisation and Indian society"),
    "1B1": (P1B + "01-constitution", "P1-B (i) Constitution"),
    "1B2": (P1B + "02-federalism-local-bodies-finance", "P1-B (ii) Union-state, federalism, local bodies"),
    "1B3": (P1B + "03-separation-of-powers-disputes", "P1-B (iii) Separation of powers, dispute redressal"),
    "1B4": (P1B + "04-parliament-state-legislature", "P1-B (iv) Parliament and state legislatures"),
    "1B5": (P1B + "05-executive-judiciary-pressure-groups", "P1-B (v) Executive, judiciary, pressure groups"),
    "1B6": (P1B + "06-welfare-schemes-vulnerable-sections", "P1-B (vi) Welfare schemes, vulnerable sections"),
    "1B7": (P1B + "07-poverty-hunger", "P1-B (vii) Poverty and hunger"),
    "2A01": (P2A + "01-current-affairs", "P2-A (i) Current affairs"),
    "2A02": (P2A + "02-science-tech-daily-life", "P2-A (ii) Science & technology in daily life"),
    "2A03": (P2A + "03-it-space-computers-robotics-nano-biotech-ai-ipr", "P2-A (iii) IT, space, computers, robotics, nano, biotech, AI, IPR"),
    "2A04": (P2A + "04-environment-conservation-eia", "P2-A (iv) Conservation, pollution, EIA"),
    "2A05": (P2A + "05-indian-economy-planning-growth", "P2-A (v) Indian economy, planning, growth, employment"),
    "2A06": (P2A + "06-new-tech-applications", "P2-A (vi) New technology applications (ICT, RS, GIS, GPS ...)"),
    "2A07": (P2A + "07-energy-resources", "P2-A (vii) Conventional / non-conventional energy"),
    "2A08": (P2A + "08-police-in-democracy", "P2-A (viii) Role of police in democracy"),
    "2A09": (P2A + "09-development-extremism", "P2-A (ix) Development and extremism"),
    "2A10": (P2A + "10-state-non-state-actors-security", "P2-A (x) State and non-state actors"),
    "2A11": (P2A + "11-communication-media-cyber-money-laundering", "P2-A (xi) Communication networks, media, cyber security, money laundering"),
    "2A12": (P2A + "12-external-internal-security", "P2-A (xii) External and internal security"),
    "2A13": (P2A + "13-organised-crime-terrorism", "P2-A (xiii) Organised crime and terrorism"),
    "2B1": (P2B + "01-numbers-statistics-probability", "P2-B (i) Number systems, probability"),
    "2B2": (P2B + "02-data-interpretation-central-tendency", "P2-B (ii) Data handling, sufficiency, mean/median/mode/deviation"),
    "2B3": (P2B + "03-ratio-proportion-unitary", "P2-B (iii) Ratio, proportion, unitary method"),
    "2B4": (P2B + "04-profit-loss-percent-discount-interest", "P2-B (iv) Profit-loss, percentage, discount, SI/CI"),
    "2B5": (P2B + "05-mensuration", "P2-B (v) Mensuration"),
    "2B6": (P2B + "06-logical-reasoning", "P2-B (vi) Logical reasoning"),
}

# (paper, qno): (folder key, level, gist)
Q = {}
def _add(p, rows):
    for line in rows.strip().splitlines():
        n, f, l, g = [x.strip() for x in line.split("|", 3)]
        Q[(p, int(n))] = (f, l, g)

_add(1, """
1|1A1a|L3|Ashoka's Rummindei pillar inscription: tax reduction at Buddha's birthplace
2|1A5|L2|Absolute poverty also called subsistence poverty
3|1A5|L4|Intermittent urban water supply: negative pressure draws in contaminants
4|1A1b|L3|Gangadevi (Madura Vijayam) wife of Kumara Kampana, son of Bukka I
5|1A1b|L2|Nirguna vs Saguna bhakti distinction
6|1A1a|L2|Mehrgarh earliest Neolithic settlement, pre-Harappan continuum
7|1A6|L2|Indian corporations as transnationals: expansion into global production networks
8|1A1b|L1|Francois Bernier physician to Dara Shukoh
9|1A1a|L2|Harappan drains: removable slabs/bricks for cleaning
10|1A1c|L3|Francis Buchanan surgeon to Lord Wellesley
11|1A1b|L4|Tabula Rogeriana by Al-Idrisi for Roger II of Sicily
12|1A1c|L2|Champaran 1917: tinkathia system, indigo on fixed share of land
13|1A1b|L4|Mirabilia Descripta by Friar Jordanus
14|1A1b|L1|Sources for religious traditions: odd one out (pie charts)
15|1A5|L2|Planning Commission poverty estimate 2011-12 = 21.9%
16|1A1b|L1|Vijayanagara sacked 1565
17|1A6|L1|Money sent home by migrants = remittance
18|1A1b|L4|Earliest detailed account of devadasi system by a foreign traveller
19|1A1c|L1|Permanent Settlement in Bengal 1793
20|1A3|L2|Andaman tribe known for traditional environmental knowledge (Jarawas)
21|1A1a|L3|Gupta term Mahasandhivigrahika = minister of war and peace
22|1A1b|L1|Chishti tradition: austerity, distance from worldly power
23|1A3|L2|Those outside the four varnas sometimes called panchamas
24|1A6|L2|Globalisation of finance attributed to IT revolution
25|1A1c|L3|Alienation of Indian middle/upper classes: exclusion from higher posts
26|1A5|L1|Higher literacy leads to lower fertility
27|1A4|L2|Declining sex ratio in India, China, South Korea: son preference
28|1A1a|L3|Xuanzang on Chandalas: institutionalised caste segregation
29|1A1c|L1|Dayanand Saraswati founded Arya Samaj
30|1A4|L4|Staple food of the Bharia tribe (MP)
31|1A1c|L1|Plassey 1757: Siraj-ud-daulah
32|1A4|L3|MP Scheduled Tribes: share >1/5, Bhil largest, literacy >60%? (statements)
33|1A3|L2|Jains concentrated in Maharashtra, Rajasthan, Gujarat
34|1A1c|L2|Khilafat: harsh terms on Turkey in Treaty of Sevres
35|1A4|L3|Baigachak area is in Dindori district
36|1A3|L2|Educational qualifications and status = cultural capital
37|1A1a|L1|Rajatarangini written by Kalhana
38|1A6|L3|Structural adjustment: cuts in public expenditure on social sectors
39|1A1b|L4|Mughal period: a single zamindari could include about how many villages
40|1A1c|L3|Permanent Settlement expected to create yeomen farmers and rich landowners
41|1A1b|L1|Babur founded Mughal empire 1526
42|1A1a|L3|Rise of Kayasthas in Gupta period: land grants needing scribes
43|1A1b|L3|Maasir-i-Alamgiri by Saqi Mustaid Khan
44|1A1c|L3|Deccan Riots Report presented to British Parliament 1878
45|1A1c|L4|Sayyid Ahmad Khan: 'inward fear and trembling' before British officials
46|1A1c|L1|Bhagat Singh's companion in 1929 Assembly bombing: Batukeshwar Dutt
47|1A1a|L3|Megasthenes: six military boards of five; which is not one
48|1A3|L1|Unequal access to valued social resources = social inequality
49|1A4|L2|Maternal mortality measured per 1,00,000 live births
50|1A3|L3|Self-reflexivity in sociology
51|1B1|L1|Uniform civil code: Article 44
52|1B1|L3|Sustainable development linked to right to life
53|1B1|L1|National emergency: Article 352
54|1B2|L2|Frequent use of Article 356 challenges state autonomy
55|1B4|L1|Upper house of Parliament: Rajya Sabha
56|1B1|L2|NCT of Delhi: 69th Amendment
57|1B1|L3|GoI Act 1935 'federation with strong centre' borrowed from Canada
58|1B2|L3|State not devolving an Eleventh Schedule function: discretionary power
59|1B1|L2|Amendment swapping 'internal disturbance' / 'armed rebellion' (44th)
60|1B5|L1|UPSC: Article 315
61|1B2|L2|Parliament legislating on State List: Rajya Sabha resolution under Art 249
62|1B4|L3|Lok Sabha Panel of Chairpersons: max ten nominated by Speaker
63|1B4|L3|Discussion on urgent public matter without voting: short duration discussion
64|1B1|L4|Where the word 'development' first appears in the Constitution
65|1B4|L3|Allocation of Lok Sabha seats among states
66|1B1|L1|Abolition of untouchability: Article 17
67|1B4|L2|Admissibility of questions in Lok Sabha: Speaker
68|1B1|L1|Objectives Resolution moved by Nehru
69|1B2|L1|Parliament legislating on State List in national interest: Article 249
70|1B5|L1|Vice-President's term: 5 years
71|1B4|L1|Minimum age for Legislative Council: 30
72|1B2|L3|Activity mapping: roles of each tier of Panchayat
73|1B4|L2|State legislature privileges: Article 194
74|1B1|L2|Schedules increased from 8 to 9: 1st Amendment
75|1B4|L1|Governor prorogues state legislature
76|1B4|L3|MLA arrested during session: Speaker must be informed
77|1B4|L3|Article 122: courts cannot inquire into procedural irregularity
78|1B3|L4|Retrospective law nullifying a Supreme Court judgment without changing its basis
79|1B5|L1|Governor's pardon: Article 161
80|1B4|L2|Rajya Sabha election by MLAs: proportional representation
81|1B2|L2|District Planning Committee: Article 243ZD
82|1B4|L3|Article 194(1) freedom of speech: subject to Constitution and House rules
83|1B4|L1|Maximum gap between two sessions: 6 months
84|1B5|L1|President's reference to Supreme Court: Article 143
85|1B3|L3|State legislature resolution to ignore Supreme Court ruling: unconstitutional
86|1B2|L2|State control over Panchayat functionaries challenges administrative autonomy
87|1B4|L2|President dissolves Lok Sabha: Article 85
88|1B2|L3|President's regulations for Andaman & Nicobar: Article 240
89|1B4|L3|MP arrested during session: Speaker/Chairman to be informed
90|1B1|L1|Ambedkar's 'heart and soul': right to constitutional remedies
91|1B3|L4|Expulsion of member without hearing: violation of natural justice
92|1B5|L2|Maximum life of an ordinance: six months and six weeks
93|1B4|L2|Vacation of seats in Parliament: Article 101
94|1B1|L1|Welfare state reflected in Directive Principles
95|1B3|L4|Law shifting civil-court jurisdiction to administrative bodies must satisfy natural justice
96|1B4|L2|Creation/abolition of Legislative Councils: Parliament
97|1B2|L2|No social audit in Panchayats: lack of public accountability
98|1B2|L4|Doctrine of occupied field: legislative relations
99|1B3|L4|One-year renewable tribunal tenures violate judicial independence
100|1B1|L3|43rd and 44th Amendments: common purpose
""")

_add(2, """
1|2A11|L2|Passive attack in cyber security: eavesdropping
2|2A09|L2|Development concentrated in capital fuels resentment and extremism
3|2A08|L1|Why political neutrality of police matters
4|2A04|L2|Root cause of eutrophication: nutrient runoff
5|2A03|L2|Plasmids as vectors: replicate independently
6|2A11|L1|Customer identity verification against money laundering: KYC
7|2A11|L3|Vienna Convention 1988 as foundation of global anti-money-laundering cooperation
8|2A11|L2|Information warfare: bot networks spreading false narratives
9|2A03|L4|Friction and wear critical in nanodevices: high surface-to-volume ratio
10|2A11|L2|Social media in counter-insurgency (statements)
11|2A08|L2|Preventive police function: night patrols, problem-oriented policing
12|2A03|L2|Hayabusa spacecraft: JAXA
13|2A09|L2|Poverty alone does not explain extremism
14|2A02|L2|Escape velocity when mass becomes four times: doubles
15|2A05|L1|1991 reforms: abolition of industrial licensing
16|2A02|L1|Optical fibres use total internal reflection
17|2A06|L2|Not a GPS segment: 'independent segment'
18|2A03|L3|8-bit two's complement 11110110 = -10
19|2A04|L2|Integrated watershed management for degraded watershed
20|2A01|L4|Exercise 'Kalari Leap' conducted across which island group
21|2A13|L1|Golden Triangle: Thailand, Myanmar, Laos
22|2A05|L2|Rapid urbanisation and employment patterns
23|2A03|L3|Nanoparticle fabrication technique: lithography
24|2A08|L2|Non-discriminatory policing example
25|2A03|L3|Accelerated expansion via Type Ia supernovae: Hubble Space Telescope
26|2A03|L5|Jacobian matrix in robotics: end-effector velocity to joint velocities
27|2A10|L2|External online radicalisation: encryption and anonymity
28|2A02|L1|Weightlessness in orbit: continuous free fall
29|2A01|L4|9th India-Italy Foreign Office Consultations 2026: Indian delegation leader
30|2A01|L4|First BSL-3 mobile laboratory, February 2022: Nashik
31|2A03|L2|First restriction endonuclease: Hind II
32|2A02|L1|Digital divide definition
33|2A03|L2|Nanoparticles for targeted drug delivery
34|2A01|L4|IAF command that led Exercise 'Kalari Leap'
35|2A03|L4|Robot path planning shortest path: Dijkstra's algorithm
36|2A05|L1|Guaranteed rural wage employment: MGNREGA
37|2A03|L1|Restriction endonuclease cuts DNA at specific sequences
38|2A07|L2|COP28: transition away from fossil fuels
39|2A04|L2|Zero liquid discharge prevents effluent contamination
40|2A04|L2|National Biodiversity Authority under MoEFCC
41|2A03|L3|Database normalisation: eliminate redundancy
42|2A03|L2|CRISPR-Cas9: genome editing tool from bacterial immune system
43|2A03|L4|AI rational agent model
44|2A06|L2|Indigenous satellite navigation system: NavIC
45|2A04|L2|Data centres and crypto mining: carbon footprint
46|2A07|L1|Green hydrogen: cleaner urban air
47|2A05|L1|First five-year plan objective: agriculture
48|2A02|L2|Technology outpacing rules: regulatory gap
49|2A03|L2|Selectable marker genes identify transformed cells
50|2A11|L2|Cyber criminals: commercial gain via bank hacking, phishing, ransomware
51|2B2|L2|Condition guaranteeing a dataset has no mode
52|2B5|L2|Area of regular hexagon inscribed in circle of radius 14 cm
53|2B3|L2|A and B together 12 days, A twice as fast, A leaves after 4 days
54|2B5|L2|Cuboid 44x30x21 recast into cylinder of height 20
55|2B4|L3|5% CI half-yearly, Rs 1600 on 1 Jan and 1 Jul: interest gained
56|2B4|L2|Least years to more than double at 25% CI
57|2B1|L4|Six-digit cyclic number ABCDEF (142857): digit sum
58|2B4|L2|Rs 10,000 lent in two parts at 8% and 12% SI, interest 3000 in 3 years
59|2B4|L2|Marked at twice cost, 25% profit after discount: discount rate
60|2B4|L1|20% loss, sold for 4800: cost price
61|2B4|L2|10% loss; Rs 60 more gives 5% profit: cost price
62|2B6|L1|Six friends age ordering: youngest
63|2B3|L1|6 men 10 days; 15 men how many days
64|2B2|L2|Most critical mistake in data sufficiency problems
65|2B4|L2|CI for 2 years at 5% is 102.50: SI
66|2B1|L3|Five-digit numbers from 1-5: divisible by 4 and digit sum odd: probability
67|2B2|L2|SD of A twice SD of B: variance relation
68|2B2|L1|Median for even number of observations
69|2B4|L1|20% increase gives 600: original
70|2B5|L1|Rectangle and square equal area; side 12, length 18: perimeter
71|2B3|L1|Alcohol:water 7:3 in 200 mL: water
72|2B3|L2|Compound ratio of 3:5 and 7:9
73|2B3|L3|Property of proportion: combining/separating terms (componendo)
74|2B4|L2|40% discount still 20% profit: marked price as % of cost
75|2B4|L2|Half at 5%, third at 6%, rest at 8%; SI 1260 in 3 years (as printed): capital
76|2B5|L3|Sphere and cube with equal surface area: volume ratio
77|2B2|L2|Always true about the mean
78|2B3|L3|Property of proportion: interchange of extremes with means
79|2B2|L2|Effect of adding an extreme value
80|2B4|L3|10% CI half-yearly, Rs 8000 on 1 Jan and 1 Jul: amount
81|2B4|L1|SP 5000 at 25% above cost: cost price
82|2B2|L2|Every observation multiplied by -1
83|2B4|L2|20% fall needs 25% rise: different bases
84|2B2|L2|One observation increased: effect on mean
85|2B3|L1|Divide in 2:3, difference 50: total
86|2B4|L3|Rs 5000 at 5% CI repaid in 3 equal annual instalments
87|2B5|L2|Rhombus side 10, diagonal 16: area
88|2B2|L2|When median is more reliable than mean
89|2B3|L1|Alloys 7:5 making 240 kg: quantity of A
90|2B1|L2|Positional vs non-positional number systems
91|2B2|L3|Var(X)=36, Y=X/3+2: Var(Y)
92|2B4|L2|Same SP, 20% profit and 20% loss: overall
93|2B5|L2|Sphere radius 6 recast into cone of height 6: radius
94|2B5|L2|Circular garden path: perimeters 88 and 132: width
95|2B4|L2|Price falls 20%: increase in consumption
96|2B4|L2|Cost 1200 and 1800; +10% and -10%: net
97|2B4|L3|Moneylender Rs 100 at 10% SI, interest collected half-yearly and re-lent: effective yield
98|2B1|L2|Three positive integers summing to 30: maximum product
99|2B5|L2|Toy: hemisphere surmounted by cone, height 4, diameter 6: volume
100|2B1|L2|Highest digit 7: base at least 8
""")

assert len(Q) == 200, len(Q)
