# -*- coding: utf-8 -*-
"""Web first pass (protocol steps 2/4/5): exact-stem search for every question via DuckDuckGo HTML.
Writes research/_tools/web_first_pass.md (top results per question).
Testbook pages with ids starting '6af5b6' are post-exam uploads of THIS paper (Nov 2026) - flagged, not sources.
Run: python research/_tools/web_first_pass.py [P2-Q001 ...]"""
import os, re, sys, time, html, base64, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
from build_structure import parse

OUT = os.path.join(os.path.dirname(__file__), "web_first_pass.md")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126 Safari/537.36"

def stem(body):
    first = body.strip().split("\n\n")[0]
    first = re.sub(r"\s+", " ", first).strip()
    words = first.split()
    return " ".join(words[:14]).rstrip(":,.?_")

def ddg(q):
    data = urllib.parse.urlencode({"q": q}).encode()
    req = urllib.request.Request("https://html.duckduckgo.com/html/", data=data, headers={"User-Agent": UA})
    t = urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "replace")
    out = []
    for m in re.finditer(r'class="result__a" href="([^"]+)"[^>]*>(.*?)</a>.*?class="result__snippet"[^>]*>(.*?)</a>', t, re.S):
        u, ti, sn = m.group(1), re.sub("<[^>]+>", "", m.group(2)), re.sub("<[^>]+>", "", m.group(3))
        out.append((u, html.unescape(ti).strip(), html.unescape(sn).strip()))
    return out

def bing(q):
    url = "https://www.bing.com/search?" + urllib.parse.urlencode({"q": q, "setlang": "en", "count": "10"})
    t = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"}), timeout=40).read().decode("utf-8", "replace")
    out = []
    for blk in t.split('<li class="b_algo"')[1:]:
        m = re.search(r'<h2[^>]*><a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', blk, re.S)
        if not m:
            continue
        u = html.unescape(m.group(1))
        mu = re.search(r'[?&]u=a1([^&]+)', u)
        if mu:
            u = base64.urlsafe_b64decode(mu.group(1) + "==").decode("utf-8", "replace")
        sn = re.search(r'<p[^>]*>(.*?)</p>', blk, re.S)
        out.append((u, html.unescape(re.sub("<[^>]+>", "", m.group(2))).strip(),
                    html.unescape(re.sub("<[^>]+>", "", sn.group(1))).strip() if sn else ""))
    return out

def main():
    want = set(sys.argv[1:])
    papers = {p: parse(p) for p in (1, 2)}
    done = set()
    if os.path.exists(OUT):
        done = set(re.findall(r"^## (P\d-Q\d{3})", open(OUT, encoding="utf-8").read(), re.M))
    with open(OUT, "a", encoding="utf-8") as fh:
        for p in (1, 2):
            for n in range(1, 101):
                qid = "P%d-Q%03d" % (p, n)
                if (want and qid not in want) or qid in done:
                    continue
                q = '"%s"' % stem(papers[p][n])
                try:
                    res = bing(q)
                    if not res:
                        time.sleep(2)
                        q = q.strip('"') + "  (unquoted fallback)"
                        res = bing(q.replace("  (unquoted fallback)", ""))
                except Exception as e:
                    res = [("ERROR", str(e), "")]
                fh.write("## %s\nquery: %s\n" % (qid, q))
                for u, ti, sn in res[:8]:
                    flag = " [POST-EXAM COPY OF THIS PAPER]" if "6af5b6" in u else ""
                    fh.write("- %s%s | %s | %s\n" % (u, flag, ti[:120], sn[:220]))
                if not res:
                    fh.write("- (no results)\n")
                fh.write("\n")
                fh.flush()
                time.sleep(6)
    print("done")

if __name__ == "__main__":
    main()
