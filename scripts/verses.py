"""Print Bible passages (World English Bible), to write a script from. usage: verses.py "John 11:1-46" "Genesis 24:10-20" """
import json, sys, time, urllib.request, urllib.parse
for r in sys.argv[1:]:
    for k in range(5):
        try: d = json.loads(urllib.request.urlopen(urllib.request.Request("https://bible-api.com/" + urllib.parse.quote(r) + "?translation=web", headers={"User-Agent": "curl/8"}), timeout=15).read()); break
        except Exception: d = {}; time.sleep(4 + 5 * k)
    print(f"## {r}\n" + " ".join(f"[{v['verse']}] {' '.join(v['text'].split())}" for v in d.get("verses", [])) if d else f"## {r} FAILED"); time.sleep(1.6)
