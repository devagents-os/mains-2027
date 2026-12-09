# Container search: group `insec` (P2-Q002, 003, 006, 007, 008, 010, 011, 013, 021, 024, 027, 032, 048, 050)

## Questions
002 development concentrated in capital -> extremism; 003 police neutrality; 006 KYC; 007 Vienna 1988; 008 information warfare bots; 010 social media in COIN; 011 preventive policing; 013 poverty alone vs extremism; 021 Golden Triangle; 024 non-discriminatory policing; 027 online radicalisation/encryption; 032 digital divide; 048 regulatory gap; 050 cyber criminals.

## Candidates tried
| Candidate | Result |
|---|---|
| Local 2nd ARC reports 5/7/8 (grep) | Q011 C2 (arc05 5.2.2.12), Q013 C2 (arc08 UN strategy list), Q002/Q003/Q006/Q027 C3. No Golden Triangle, Vienna, KYC, social media, digital divide, regulatory gap. |
| Testbook Q&A pages (Mar-Apr 2026, ids 69c4..69d9, all < 69f18e00) | Q003 C2, Q006 C2, Q032 C2 (pages fetched and read). Per-question pages, not one compilation. |
| Testbook IAS-prep topic page "Golden Triangle" | Q021 C2 (read). |
| UNODC money-laundering overview (official) | Q007 C3: says Vienna 1988 Art 3.1 addresses laundering; does not say "foundation". |
| Vision IAS VAM PDFs (cdn.visionias.in: 585d1-internal-security, 5edaf communication-networks, 63b0a basics-of-cyber-security, 4678f mains_365_security) | Unreadable: curl 403, fetch_content target_unreachable. Not graded. Likely cover Q008/Q010/Q027/Q050 (expected, unverified). |
| IAS Score free internal-security notes PDF | DNS failure from this machine; not read. |
| vyyuha.com internal-security revision notes, Scribd notes | proxy error / Scribd client challenge; not read. |
| Ashok Kumar & Vipul, Challenges to Internal Security (paid) | Not read; expected, unverified for 002/008/010/013/027/050. |

## Chosen
No single container covers the group. Best: local ARC reports (5, 8) for the policing/extremism concepts, plus Testbook per-question pages and the Golden Triangle topic page as the web route. Total: C2 on 003, 006, 011, 013, 021, 032 (6/14); C3 on 002, 007, 027.

## Access
ARC: local md. Testbook: open the URLs in cov-extra-insec.py (free). UNODC: free.

## Uncovered
- 008 information warfare bots: only Vision IAS cyber PDFs / edurev lead, unreadable here.
- 010 social media in COIN: no readable source found.
- 024 non-discriminatory policing: only G.T. Marx concept (web.mit.edu/gtmarx/www/dempol.html), not checked here; arc05 has no stops/behaviour-criteria text.
- 048 regulatory gap: generic term, nothing searched beyond local.
- 050 cyber criminals: Vision IAS cyber PDF (403 from here); user can download in browser.
- 002, 007, 027 only partial (C3).
