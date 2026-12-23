"""All time words of film.py that do not exist in their line, at once. usage: check_words.py projects/<slug>"""
import re,json,sys; P=sys.argv[1]; W=json.load(open(P+"/build/words.json",encoding="utf8"))["lines"]; nz=lambda w:re.sub(r"[^a-z0-9]","",w.lower()); bad=set()
for m in re.finditer(r'["@](\d+):([A-Za-z][\w\']*)',re.sub(r'(?s)^""".*?"""','',open(P+"/film.py",encoding="utf8").read())):  # without the text at the top
    if int(m[1])>=len(W): bad.add((int(m[1]),m[2],"THIS LINE NUMBER DOES NOT EXIST")); continue
    l=W[int(m[1])]; w=nz(m[2])
    if not any(nz(x[0]).startswith(w) for x in l["words"]): bad.add((int(m[1]),m[2],l["text"]))
for b in sorted(bad): print(b)
print(len(bad),"bad words")
