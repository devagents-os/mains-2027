# -*- coding: utf-8 -*-
"""reading-list.md = rl_head.md + sections of greedy.md (from assemble.py) + rl_tail.md + rl_pred.md. Run after assemble.py."""
import re, os
W = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: open(os.path.join(W, f), encoding="utf-8").read()
sec = {}
for part in re.split(r"(?m)^## ", rd("greedy.md"))[1:]:
    t, b = part.split("\n", 1); sec[t.strip()] = b
get = lambda p: sec[[x for x in sec if x.startswith(p)][0]]
out = rd("rl_head.md")
out += "\n## 1. Book-level order (read these whole)\n\nColumns: step · source (exact edition / language / path) · pages · new questions covered (IDs) · new · cumulative · cumulative % of 150 · why it beats the next-best alternative (density = new questions per 100 pages).\n" + get("Book-level")
out += "\n## 2. Chapter-level order (read only these chapters) - the more efficient list\n" + get("Chapter-level")
out += "\n## 2c. Alternative book order by absolute new questions (ignores pages)\n" + get("Alternative")
out += "\n## 3. Questions covered only by single-question units (below the >= 2 rule)\n\nThese are not in the greedy list. Read the cheapest unit shown for each if you want full coverage.\n" + get("Covered, but only")
out += "\n" + rd("rl_tail.md") + "\n### 5a. Unit lists per part\n" + get("Per-part") + "\n" + rd("rl_pred.md")
open(os.path.join(W, "..", "reading-list.md"), "w", encoding="utf-8").write(out)
print("reading-list.md", len(out))
