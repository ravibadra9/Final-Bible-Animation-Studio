"""After shots.py is written the first time: cleans leftovers ("x" if 0 else), puts the film text of plan.json into film.py and makes guessed times and an empty checklist, so that planit.sh can test the plan before the voice. usage (film folder): start_plan.py "Title (16 minutes" """
import json, re, sys; from pathlib import Path
s = Path("shots.py").read_text(encoding="utf8"); o = []
for l in s.split("\n"):
    while True:
        n = re.sub(r'(?:"[^"\n]*"|\[F\([^\n]*?9999[^\n]*?\)\]) if 0 else ', '', l)
        if n == l: break
        l = n
    o.append(l)
s = "\n".join(o); Path("shots.py").write_text(s, encoding="utf8", newline="\n"); print("left", re.findall(r".{40}if 0.{20}", s), len(re.findall(r"(?m)^(?:A|E|VV)\(", s)), "sentences")
f = Path("film.py").read_text(encoding="utf8")
if "plan.json" not in f: a = f.index('J["film"] = dict('); b = f.index('\n    print("sentences without', a); f = f[:a] + 'J["film"] = json.loads((H / "plan.json").read_text(encoding="utf8"))' + f[b:]
f = re.sub(r'^"""[^(]*\(\d+ minutes', '"""' + sys.argv[1], f, count=1); Path("film.py").write_text(f, encoding="utf8", newline="\n")
A = json.loads(Path("analysis.json").read_text(encoding="utf8"))["lines"]; t = .3; L = []
for x in A: w = x["text"].split(); d = len(w) / 3.1 + .25; L.append(dict(n=x["n"], act=x["act"], text=x["text"], ref=None, s=t, e=t + d, words=[[q, t + j * d / len(w), t + (j + 1) * d / len(w)] for j, q in enumerate(w)])); t += d + .35
if not Path("build/heard.pkl").exists(): Path("build/words.json").write_text(json.dumps(dict(total=t, lines=L)), encoding="utf8")
Path("checklist.json").write_text(json.dumps(dict(made=0, lines=[dict(n=q["n"], text=q["text"], device="", family="", light="", look="none", trans="cut", cam="push", sound="", ideas=[]) for q in A])), encoding="utf8")
