# -*- coding: utf-8 -*-
"""Essence-stage corrections and classifications layered on Stage 1 + 1B data (read by essence.py).
Q[qid]   : field overrides: level, m, e, el, ans, origin, copy, route, conf, disputed, dispute_note, fix (shown as a note)
FAM[qid] : (origin family, closest-copy family) when the Stage 1 family tag is wrong or ambiguous
COV_FIX  : coverage grades to drop, e.g. {"P1-Q033": {"drop": [("WEB-x", "C2")]}}
Every override says why in `fix`."""
Q, FAM, COV_FIX = {}, {}, {}

# ---- depth / labels ------------------------------------------------------------------------
Q["P2-Q026"] = dict(level="L4", fix="Stage 1 level 'L5' is outside the L1-L4 scale; set to L4 (Jacobian in robotics is an obscure specific).")

# ---- families / routes ---------------------------------------------------------------------
FAM["P1-Q015"] = ("OFFICIAL-DATA", "OFFICIAL-DATA")   # 2013 Planning Commission press note: data, not current affairs
FAM["P1-Q099"] = ("CASELAW", "CA-NEWS")               # SC judgment of 19-Nov-2025 reached the paper as news; NCERT only gives the concept
Q["P1-Q099"] = dict(route="current affairs", fix="Origin is the Nov-2025 Madras Bar Association judgment (news), not NCERT Class 11, which only explains judicial independence.")
Q["P2-Q030"] = dict(route="bank copy", fix="2022 PIB item reached the paper through a PYQ/MCQ bank (identical stem and options), not through the 2026 current-affairs window.")
Q["P2-Q038"] = dict(route="bank copy", fix="COP28 (Dec 2023) is older current affairs that sits in CDS-II 2024 PYQ banks; treat as a bank item, not the 2026 window.")

# ---- disputed keys: reasons --------------------------------------------------------------
Q["P1-Q018"] = dict(dispute_note="key Marco Polo is the examiner's likely intent, but Al-Biruni also describes temple dancing women; no local text covers it.")
Q["P1-Q065"] = dict(dispute_note="key 'Parliament by law (Art 82)'; a textbook key could equally be 'Delimitation Commission' (option d).")
Q["P1-Q100"] = dict(dispute_note="key 'restoring judicial review'; both amendments mainly reversed the 42nd, so the stem is loose and option (a) is only the closest.")
Q["P2-Q025"] = dict(dispute_note="key 'Hubble'; the 1998 Type Ia discovery was mainly ground-based with Hubble follow-up, but Hubble is the only non-CMB option.")
Q["P2-Q036"] = dict(dispute_note="key MGNREGA; current NCERT Class 10 says MGNREGA was replaced in 2025 (VB-G RAM G), but it is still the only guaranteed-wage option.")
COV_FIX["P2-Q038"] = {"drop": [("VIS-2026-environment-and-disaster-management", "C2")]}  # box says 'phase-down', not 'transition away': partial only
Q["P1-Q033"] = dict(fix="Key says Maharashtra, Rajasthan, Gujarat; English and Hindi NCERT both say Maharashtra, Delhi, Gujarat. The examiner used a secondary source or misremembered; answer only by elimination.")

# ---- answerable by elimination ---------------------------------------------------------------
# Judgement made in this stage by reading every stem and its options: three options are absurd or absolute
# ('never', 'eliminates', 'guarantees', 'completely') or the key is a plain-language match to the stem, so a
# candidate with general sense picks the key without the specific fact. Not applied to P2-B (computation).
ELIM = set("""
P1-Q003 P1-Q007 P1-Q014 P1-Q017 P1-Q022 P1-Q026 P1-Q027 P1-Q045 P1-Q048 P1-Q050
P1-Q054 P1-Q072 P1-Q085 P1-Q086 P1-Q091 P1-Q097 P1-Q099
P2-Q002 P2-Q003 P2-Q004 P2-Q008 P2-Q010 P2-Q011 P2-Q013 P2-Q015 P2-Q019 P2-Q022 P2-Q024 P2-Q027
P2-Q033 P2-Q036 P2-Q039 P2-Q045 P2-Q046 P2-Q048 P2-Q050
""".split())

# ---- P2-B corrections from the R.S. Aggarwal / NCERT check (cov-new-p2b.py) -------------------
Q["P2-Q093"] = dict(m="M1", e="Probable", el="bank item",
    origin="Allen.in/Doubtnut listing with the same numbers: 'A sphere of radius 6 cm is melted and recast into a cone of height 6 cm. Find the radius of the cone.'",
    fix="Stage 1's NCERT pass replaced this with Ganita Manjari Ch 14 Exercise Q5, but that item recasts a cube into rods; the same-numbers Allen/Doubtnut item is the better origin lead.")
FAM["P2-Q093"] = ("MCQ-BANK", "MCQ-BANK")
Q["P2-Q096"] = dict(fix="NCERT Ganita Manjari Ch 10 Exercise 10.3 Q1 has the same structure (profit % on two items with different rates) but other numbers; R.S. Aggarwal P&L Ex. 29 teaches the exact method.")
Q["P2-Q050"] = dict(m="M4", e="Hypothesis",
    fix="Stage 1 guessed Vision IAS 'Basics of Cyber Security' (then not downloadable). The file is now local (vision-ias/[ENGLISH] Cyber Security.md) and has no cyber-actor typology (criminal vs hacktivist vs terrorist), so the lead fails.")
