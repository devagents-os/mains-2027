ADD = {}
NOTE = {}
ACF = {}
VS = "vision-ias/GS-paper-3/science-and-technology/2025/ENGLISH/[ENGLISH] Science and Technology.md"
VE = "vision-ias/GS-paper-3/environment-dm/2025/ENGLISH/[ENGLISH] Environment.md"
VES = "vision-ias/GS-paper-3/environment-dm/2025/ENGLISH/[ENGLISH] Environment Summary.md"
VE26 = "vision-ias/GS-paper-3/environment-dm/2026/ENGLISH/[ENGLISH] Environment and Disaster Management.md"
SH = "books/Shankar-IAS-Environement/[ENGLISH] Environment - Shankar IAS Academy - Sixth Edition.md"
N9 = "ncert/Class 12/Biology/ENGLISH/lebo1 - 09 - Biotechnology - Principles and Processes.md"

NOTE["P2-Q012"] = "Searched Hayabusa/JAXA/asteroid sample across Vision S&T/IR/Env: only ISS-partner and LUPEX mentions of JAXA, no Hayabusa. Needs a space-missions compendium (ISRO/NASA/JAXA mission list)."
NOTE["P2-Q018"] = "Searched twos complement/binary in Vision S&T: nothing (only 'binary star'). Needs a computer-fundamentals/number-systems source (NCERT Class 11 CS/Informatics)."

NOTE["P2-Q019"] = "Vision Env 2025 only lists micro-watershed/National Watershed Project as past PYQs (no answer text); Shankar lists Integrated Watershed Management Programme under desertification (p.69) and has a one-line watershed definition. Topic-level only; needs a soil/water conservation text."
ADD["P2-Q019"] = [dict(unit="SHANKAR", g="C3", lift="topic",
    loc=SH + " · PDF page 69 · desertification programmes list",
    snip="Integrated Watershed Management Programme")]

NOTE["P2-Q025"] = "Searched Hubble/supernova/dark energy/accelerating expansion in Vision S&T 2025+2026: no Hubble mention at all; Vision only has JWST (2022 PYQ) and LHC/GW 'dark energy' mentions. Nothing supports or refutes the key. Key 'Hubble Space Telescope' remains the only sensible option vs COBE/WMAP/Planck (CMB missions); the 1998 discovery was ground-based with HST follow-up, so key is defensible but weak."
NOTE["P2-Q035"] = "Searched Dijkstra/shortest path/path planning in Vision S&T: nothing. Needs a CS algorithms source (NCERT Class 11/12 CS or algorithm text)."

NOTE["P2-Q039"] = "Vision Env 2025 has no ZLD text; Shankar mentions only 'Making Zero Liquid Discharge mandatory' under Namami Gange NirmalDhara (industrial discharge). Partial."
ADD["P2-Q039"] = [dict(unit="SHANKAR", g="C3", lift="topic",
    loc=SH + " · PDF page 90 · Namami Gange NirmalDhara",
    snip="Making Zero Liquid Discharge mandatory")]

NOTE["P2-Q045"] = "Vision Env 2025 'Environmental footprint of Digitalization' box: ICT 1.5-3.2% of global GHG, data centres 460 TWh, water/e-waste. Crypto mining absent, but data-centre energy/carbon framing matches the key. Pre-exam, topic-level lift."
ADD["P2-Q045"] = [dict(unit="VIS-2025-environment", g="C3", lift="topic",
    loc=VE + " · PDF page 49 · Environmental footprint of Digitalization box",
    snip="ICT sector is estimated to have accounted for 1.5– 3.2 % of global GHG emissions in 2020.")]

NOTE["P2-Q046"] = "Vision Env Summary 2025 (NGHM box, p25): GH2 via electrolysis with renewables; 'Lower emissions; Decarbonize sectors'; abatement of 50 MMT GHG. Urban air quality not explicit but supports clean-fuel key. Pre-exam, topic lift (NGHM standing theme)."
ADD["P2-Q046"] = [dict(unit="VIS-2025-environment-summary", g="C2", lift="topic",
    loc=VES + " · PDF page 25 · 4.3 National Green Hydrogen Mission",
    snip="Benefits of Hydrogen as a fuel: Lower emissions; Decarbonize sectors like transportation, shipping, and steel")]

NOTE["P2-Q005"] = "English NCERT 12 Ch9: plasmid = autonomously replicating circular extra-chromosomal DNA (p4) and ori lets linked DNA replicate in host (p9). Covers all ACF."
ADD["P2-Q005"] = [dict(unit="lebo1-09", g="C2", lift="close",
    loc=N9 + " · PDF page 9 · Origin of replication (ori)",
    snip="any piece of DNA when linked to this sequence can be made to replicate within the host cells."),
    dict(unit="lebo1-09", g="C3", lift="close", loc=N9 + " · PDF page 4 · first recombinant DNA",
    snip="native plasmid (autonomously replicating circular")]

NOTE["P2-Q031"] = "English NCERT 12 Ch9 p5 states the sentence the question paraphrases."
ADD["P2-Q031"] = [dict(unit="lebo1-09", g="C1", lift="verbatim",
    loc=N9 + " · PDF page 5 · restriction enzymes",
    snip="The first restriction endonuclease–Hind II, whose functioning")]

NOTE["P2-Q037"] = "English NCERT 12 Ch9 p5-6: restriction endonuclease recognises a specific (palindromic) sequence and cuts both strands at specific points."
ADD["P2-Q037"] = [dict(unit="lebo1-09", g="C2", lift="close",
    loc=N9 + " · PDF page 6 · Restriction Enzymes",
    snip="Each restriction endonuclease recognises a specific")]

NOTE["P2-Q049"] = "English NCERT 12 Ch9 p9 vector features: selectable marker identifies and eliminates non-transformants."
ADD["P2-Q049"] = [dict(unit="lebo1-09", g="C2", lift="close",
    loc=N9 + " · PDF page 9 · Selectable marker",
    snip="selectable marker, which helps in identifying and eliminating non-")]

NOTE["P2-Q004"] = "English NCERT 12 (lebo1-11/12/13): no eutrophication text. Shankar Ch.4.3 covers N/P from fertilizer, sewage, agricultural leaching, oxygen depletion and death of organisms (all ACF)."
ADD["P2-Q004"] = [dict(unit="SHANKAR", g="C2", lift="close",
    loc=SH + " · PDF page 74 · 4.3 Eutrophication",
    snip="It is primarily caused by the leaching of phosphate and")]

NOTE["P2-Q032"] = "Vision S&T 2025 (satellite internet significance) uses 'Bridges Digital Divide: Connects rural areas lacking internet'; no definition."
ADD["P2-Q032"] = [dict(unit="VIS-2025-science-and-technology", g="C3", lift="topic",
    loc=VS + " · PDF page 50 · Significance of Satellite Internet services",
    snip="Bridges Digital Divide: Connects rural areas lacking internet.")]

NOTE["P2-Q033"] = "Vision S&T 2025 has only 'Nanomedicine' as a keyword and a 2020 nanotech-in-health PYQ; 2026 has lipid nanoparticle mention (mRNA). No targeted-delivery text."

NOTE["P2-Q038"] = "Vision Env 2026 (post-exam) COP28 box: GST outcome; wording is 'phase-down of fossil fuels' (not 'transition away'), triple renewables, 43% cut by 2030. Vision 2025 mentions COP28 only for the Loss and Damage Fund."
ADD["P2-Q038"] = [dict(unit="VIS-2026-environment-and-disaster-management", g="C2", lift="topic",
    loc=VE26 + " · PDF page 64 · 3.6.3.1 COP28 - Dubai (2023)",
    snip="Global Stocktake: Positive outcome signalling the need to triple renewables, double energy")]

NOTE["P2-Q040"] = "Shankar Ch.27.3: NBA established 2003 under Biological Diversity Act 2002, statutory autonomous body; parent ministry not stated there. Vision 2025 mentions NBA only in ABS rules."
ADD["P2-Q040"] = [dict(unit="SHANKAR", g="C3", lift="topic",
    loc=SH + " · PDF page 360 · 27.3 National Biodiversity Authority",
    snip="The NBA is a Statutory, Autonomous Body")]

NOTE["P2-Q042"] = "Vision S&T 2025 has 'Gene Editing at a Glance' (infographic, no extractable text) and CRISPR-Cas9 keyword; 2026 mentions BIRSA-101 CRISPR therapy. No bacterial-immune-origin text found."

NOTE["P2-Q044"] = "Vision S&T 2025 section 3.12 NavIC (pre-exam, Operation Sindoor): developed by ISRO, formerly IRNSS, regional system; independence from GPS. Covers all ACF."
ADD["P2-Q044"] = [dict(unit="VIS-2025-science-and-technology", g="C2", lift="close",
    loc=VS + " · PDF page 49 · 3.12 NavIC",
    snip="During Operation Sindoor, India used NavIC (Navigation with Indian Constellation) across several layers of")]

NOTE["P2-Q017"] = "Vision S&T 2025 describes satellite internet (not GPS) with three segments: space, ground, user - a parallel only. No GPS segment text."
ADD["P2-Q017"] = [dict(unit="VIS-2025-science-and-technology", g="C3", lift="topic",
    loc=VS + " · PDF page 50 · Satellite Internet infrastructure",
    snip="User segment: Includes various communication terminals used by users.")]
