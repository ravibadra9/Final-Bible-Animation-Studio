"""STEP 1 OF EVERY EDIT (locked by the owner, 2026-12-23): read the script, understand it, decide what every sentence shows. Only then shots are written.
  python scripts/analyse_script.py projects/<slug>          -> analysis.json (one entry per sentence, with signals and 6 device ideas; decided fields are kept) + ANALYSIS.md
  python scripts/analyse_script.py projects/<slug> --check  -> the gate: is every sentence decided, varied, and really built that way? (render.sh runs this first)
The program only finds signals. The DECISION is made by the editor (the AI) who reads the whole script: fields meaning, feeling, shows, device, why, moves, sound."""
import json, re, sys, collections
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); from device_brain import BRAIN, FIXED, FEEL, SIG, TALL, fmt
P = Path(sys.argv[1]); F = P / "analysis.json"; NEED = ["meaning", "feeling", "shows", "device", "why", "moves", "sound"]
raw = "===" + (P / "script.md").read_text(encoding="utf8").split("===", 1)[1]; L = []
for a, act in enumerate(re.split(r"(?m)^=== ", raw)[1:], 1):
    for l in act.split("\n")[1:]:
        t = re.sub(r"\s*\[\[.*?\]\]\s*", " ", l).strip(); m = re.search(r"\[\[PILL: (.*?)\]\]", l)
        if t: L.append(dict(n=len(L), act=a, text=t, ref=m and m[1]))
import collections; _n = collections.Counter(); nth = lambda c, t: (c.update([t]), (t, c[t]))[1]   # the same sentence can stand in a script twice: the first keeps its plan, the second its own
old = {nth(_n, q["text"]): q for q in json.loads(F.read_text(encoding="utf8"))["lines"]} if F.exists() else {}; _m = collections.Counter()
T = {}
if (P / "build/words.json").exists(): T = {l["n"]: l["e"] - l["s"] for l in json.loads((P / "build/words.json").read_text(encoding="utf8"))["lines"]}
used = collections.Counter(); OLD = {"why-satan-stop-christmas", "why-celebrate-christmas", "why-celebrate-christmas-v2", "why-god-created-lucifer", "why-god-created-lucifer-v2", "why-not-born-december-25", "jonah-demo", "signature-demo", "why-jesus-chose-peter"}  # made before the cinema kit
for i, q in enumerate(L):
    s = q["text"]; q["seconds"] = round(T.get(q["n"], len(s.split()) / 3.3), 1); q["signals"] = [k for k, r in SIG if re.search(r, s if k == "person" else s.lower())] + (["quote"] if q["ref"] else [])
    q["role"] = "HOOK" if i < max(3, len(L) * .06) else "END" if i >= len(L) - max(2, len(L) * .04) else "TURN" if re.match(r"(But|And then|Then|Until|Now)\b", s) else ""
    sc = {n: sum((3 if j == 0 else 2) for j, t in enumerate(b["tags"]) if t in q["signals"]) - 2.5 * used[n] + (1.6 if b["kit"] == "cine" else .6 if b["kit"] in ("our", "sig", "old") else 0) for n, b in BRAIN.items() if fmt(P) == "16:9" or n in TALL}
    top = sorted((v, n) for n, v in sc.items() if v > .7)[::-1][:6]; q["ideas"] = [n for _, n in top] or ["figure"]
    for n in q["ideas"][:2]: used[n] += .5
    o = old.get(nth(_m, s), {})
    for k in NEED: q[k] = o.get(k, "")
    if o.get("say"): q["say"] = o["say"]   # special voice tag
if "--check" not in sys.argv:
    head = {k: json.loads(F.read_text(encoding="utf8"))["film"].get(k, "") for k in ("one_line", "master_picture", "secret", "feeling_curve", "colours", "speed")} if F.exists() else dict(one_line="", master_picture="", secret="", feeling_curve="", colours="", speed="")
    F.write_text(json.dumps(dict(film=head, lines=L), ensure_ascii=False, indent=1), encoding="utf8")
    md = [f"# Script analysis: {P.name}\n", *[f"- **{k.replace('_', ' ')}:** {v or '...'}" for k, v in head.items()], "\n| # | s | Sentence | Feeling | Device | We see | Why this device | Moves | Sound |", "|---|---|---|---|---|---|---|---|---|"] + [f"| {q['n']} | {q['seconds']} | {q['text']} | {q['feeling']} | **{q['device'] or '? ' + ', '.join(q['ideas'][:4])}** | {q['shows']} | {q['why']} | {q['moves']} | {q['sound']} |" for q in L]
    (P / "ANALYSIS.md").write_text("\n".join(md) + "\n", encoding="utf8"); print(len(L), "sentences,", sum(1 for q in L if not q["device"]), "not decided yet")
    if "--show" in sys.argv: [print(q["n"], q["text"][:60], "|", ",".join(q["signals"]), "->", ",".join(q["ideas"])) for q in L]
    sys.exit()
# ================= THE GATE
J = json.loads(F.read_text(encoding="utf8")) if F.exists() else sys.exit("ANALYSIS MISSING: run analyse_script.py first, no editing before the analysis"); A = J["lines"]; bad = []
if [q["text"] for q in A] != [q["text"] for q in L]: bad.append("the script was changed after the analysis: run the analyser again and decide the new sentences")
for k, v in J["film"].items():
    if len(v) < 8: bad.append(f"film: '{k}' is not decided")
D = []
for q in A:
    e = [k for k in NEED if len(str(q.get(k, ""))) < dict(feeling=3, device=1, sound=3, meaning=4, moves=6).get(k, 8)]
    if e: bad.append(f"sentence {q['n']}: not decided: {', '.join(e)}"); continue
    if len(q["why"].split()) < 4: bad.append(f"sentence {q['n']}: 'why' is too thin")
    if q["feeling"] not in FEEL: bad.append(f"sentence {q['n']}: feeling '{q['feeling']}' (choose from {', '.join(FEEL)})")
    for d in re.split(r"[+,]\s*", q["device"]):
        d = d.strip()
        if d == "=": continue   # the shot before goes on
        if d not in BRAIN: bad.append(f"sentence {q['n']}: device '{d}' does not exist"); continue
        p = [m for m, n in D if n == d]
        if d not in FIXED and p and (len(p) > 1 or q["n"] - p[-1] < 12): bad.append(f"sentence {q['n']}: '{d}' comes back too soon or too often (before: {p})")
        D.append((q["n"], d))
kinds = {d for _, d in D}; n = len(A); want = min(45, round(n * .7))  # owner 2026-12-24: maximum variety (was .5)
if len(kinds) < want: bad.append(f"only {len(kinds)} different devices for {n} sentences (want {want})")
if sum(BRAIN[d]["kit"] in ("our", "sig", "cine", "old") for _, d in D) < sum(d != "verse" for _, d in D) * .4: bad.append("less than 40 % of the devices are our own")  # Bible pages do not count
cine = sum(BRAIN[d]["kit"] == "cine" for _, d in D)  # owner 2026-12-24: the real-motion look leads
if J["film"].get("style", "cinema") == "cinema" and P.name not in OLD and cine < n * .5: bad.append(f"only {cine} cinema devices for {n} sentences (want {round(n * .5)}: real rain, fire, water, light)")
for d in ("window", "truth") if fmt(P) == "16:9" else ():  # a Short has no time for them, there the logo is our mark
    if d not in kinds: bad.append(f"our trademark '{d}' is missing")
if sum(d == "figure" for _, d in D) > n * .3: bad.append("too many plain figure shots (limit 30 %)")
run = 1
for a, b in zip(A, A[1:]):
    run = run + 1 if a["feeling"] == b["feeling"] else 1
    if run == 6: bad.append(f"same feeling 6 times in a row up to sentence {b['n']}: the story has no wave")
if (P / "build/film.json").exists():
    S = json.loads((P / "build/film.json").read_text(encoding="utf8"))["video"]["scenes"]; built = {d["k"] for s in S for d in s["dev"]} | ({"verse"} if any(s.get("verse") for s in S) else set()) | {"figure"}; miss = sorted(kinds - built)
    if miss: bad.append("decided but not built: " + ", ".join(miss))
print(f"{n} sentences | {len(kinds)} different devices | feelings: {dict(collections.Counter(q['feeling'] for q in A))}"); print("ANALYSIS OK" if not bad else "ANALYSIS NOT READY:\n  - " + "\n  - ".join(bad[:30])); sys.exit(bool(bad))
