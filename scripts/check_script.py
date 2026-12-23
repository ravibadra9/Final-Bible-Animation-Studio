"""Length, voice cost and exact WEB verses of a script. Free. usage: check_script.py projects/<slug>"""
import re, sys, json, urllib.request, urllib.parse
s = open(sys.argv[1] + "/script.md", encoding="utf8").read(); acts = re.split(r"(?m)^=== ", "===" + s.split("===", 1)[1])[1:]; tw = tc = tl = 0; Q = []
nz = lambda x: " ".join(re.sub(r"[^a-z0-9\s]", "", x.lower().replace("\u2019", "").replace("'", "")).split())
for a in acts:
    h, t = a.split("\n", 1); L = []
    for l in t.splitlines():
        r = re.search(r"\[\[PILL: (.*?)\]\]", l); x = re.sub(r"\s*\[\[.*?\]\]\s*", " ", l).strip()
        if x: L.append(x)
        if r: Q.append((r[1], re.search(r'"(.*)"', x)[1]))
    tw += sum(len(x.split()) for x in L); tc += len(" ".join(L)); tl += len(L)
print(f"{len(acts)} acts, {tl} lines, {tw} words, about {tw/168:.1f} min, voice cost {tc} credits")
def fetch(u):
    import time
    for k in range(5):  # the free Bible site refuses fast questions: wait and ask again
        try: return json.loads(urllib.request.urlopen(u, timeout=15).read().decode("utf8"))["text"]
        except Exception as e: err = e; time.sleep(3 + 4 * k)
    raise err
for r, q in Q:
    u = urllib.request.Request("https://bible-api.com/" + urllib.parse.quote(r) + "?translation=web", headers={"User-Agent": "curl/8"}); t = fetch(u)
    print(" ", r, "EXACT" if nz(q) in nz(t) else "NOT EXACT: " + " ".join(t.split()))
