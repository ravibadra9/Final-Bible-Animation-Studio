"""THE EDITOR'S CHECKLIST, LOCKED (owner, 2026-12-24): the FIRST thing after the script. Before voice, before any shot: for every sentence decide, like a professional editor, which locked style is used when:
device (300 cinema + 146 others: our own, the kits and the whole old collection), text look, transition, camera, light, sound. Nothing may repeat until it is boring.
  python scripts/edit_checklist.py projects/<slug>           -> checklist.json + CHECKLIST.md: 4 fitting devices per sentence (least used first, never the same family again and again) and a proposal for text look, transition, camera
  python scripts/edit_checklist.py projects/<slug> --fill    -> takes the best proposal for every device that is still empty. A start only: read the script and change what does not fit the MEANING, and write `why` in analysis.json
  python scripts/edit_checklist.py projects/<slug> --check   -> the gate. make_voice.py, filmlib.main() and render.sh stop without it
  python scripts/edit_checklist.py projects/<slug> --built   -> after film.py: is the plan really in the film?
  python scripts/edit_checklist.py --old                       -> all 318 entries of the old catalogue and where each one lives now
  python scripts/edit_checklist.py --list                    -> every locked style with how often it was used in our films"""
import collections, json, re, subprocess, sys; from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "scripts")); from device_brain import BRAIN, CINE, FIXED, SIG, TALL, fmt, old_collection; import cross_check
Cn = collections.Counter; OLDFILMS = {"why-satan-stop-christmas", "why-celebrate-christmas", "why-celebrate-christmas-v2", "why-god-created-lucifer", "why-god-created-lucifer-v2", "why-not-born-december-25", "jonah-demo", "signature-demo", "why-jesus-chose-peter", "cinema-demo", "mix-test", "format-test"}
# ---- the locked styles: name -> when. Text looks (Kit, Kit2, Kit3), "inside" = the word is part of the cinema picture (t=), "none" = the picture speaks alone
TEXT = dict(stack="a sentence builds up word by word|list,cause", giant="one huge word behind the person|person,king,many", hollow="an empty word fills with colour|question,change", hand="a small human comment by hand|you,heart", slam="hard words, one after another|danger,contrast,command", define="a word gets its meaning|word", chapter="a new part begins|structure", type="typewriter, a fact or a file|proof,hidden", sign="a wooden sign, a place, an invitation|journey,choice",
            pixel="a secret word, hidden first|hidden,question", rank="number 1, 2, 3|number,list", whisper="tiny words in the dark|prayer,deep", neon="a glowing offer|sin,lie", tiles="letter blocks, each with a meaning|word,list", banner="two strips from both sides|contrast,king", dict="dictionary entry|word", third="place or name, low left|person,journey,time", verse="the exact Bible words|quote", inside="the word is made of fire, gold, water, stone in the cinema picture|any", none="no text, the picture speaks|any")
TRANS = dict(cut="same thought, the energy stays", fade="time goes by, quiet", slide="next fact", iris="look into it, a secret", whip="fast, meanwhile", through="deeper into it", tear="the old view is torn away", shatter="an illusion breaks", flash="shock, light", black="end of a part, a silence", blur="a memory")
CAM = dict(push="closer, it gets important", pull="we see the whole picture", slide="we go along", rise="up, hope", shake="a hit, only on the word", travel="the camera walks from one point of the picture to the next (cam k=[...])", still="silence, only the picture moves inside")
LIGHT = json.loads((R / "data/cine_light.json").read_text()) if (R / "data/cine_light.json").exists() else {}
group = lambda d: CINE[d][0] if d in CINE else BRAIN[d]["kit"] if d in BRAIN else "?"; light = lambda d: "?" if d not in LIGHT else "dark" if LIGHT[d] < 62 else "bright" if LIGHT[d] > 112 else "middle"; parts = lambda s: [x.strip() for x in re.split(r"[+,]", s or "") if x.strip()]
def films():  # what our films used, oldest first
    F = []
    for p in (R / "projects").glob("*/analysis.json"):
        J = json.loads(p.read_text(encoding="utf8")); d = [x for q in J.get("lines", []) for x in parts(q.get("device")) if x in BRAIN]; c = p.parent / "checklist.json"
        if d: F.append((json.loads(c.read_text(encoding="utf8")).get("made", 0) if c.exists() else 0, p.parent.name, d))
    return sorted(F)
def whole_old():  # is the WHOLE old collection in the checklist?
    O = old_collection(); ids = re.findall(r"(?m)^\|\s*\**([A-Z]{1,3}\d+[a-z]?)\**\s*\|", (R / "docs/reference/DEVICE_CATALOG.md").read_text(encoding="utf8")); c = Cn(k for k, _ in O.values()); bad = [f"{i} is missing" for i in ids if i not in O] + [f"{i}: {k} '{v}' does not exist" for i, (k, v) in O.items() if v not in dict(dev=BRAIN, text=TEXT, trans=TRANS, cam=CAM).get(k, {v})]; return ids, O, c, bad
def main():
    if sys.argv[1:] == ["--old"]:
        ids, O, c, bad = whole_old(); K = collections.defaultdict(list); [K[k + " " + v].append(i) for i, (k, v) in O.items()]; [print(f"{k}: {', '.join(v)}") for k, v in sorted(K.items())]; print(f"\n{len(ids)} old entries: {dict(c)}"); print("ALL IN" if not bad else "\n".join(bad)); sys.exit(bool(bad))
    if sys.argv[1:] == ["--list"]:
        use = Cn(x for *_, d in films() for x in d); K = collections.defaultdict(list); [K[group(d)].append(d) for d in BRAIN]
        for g, L in K.items(): print(f"\n{g.upper()} ({len(L)}): " + ", ".join(f"{d}" + (f" x{use[d]}" if use[d] else "") for d in sorted(L, key=lambda d: use[d])))
        print(f"\n{len(BRAIN)} devices ({len(CINE)} cinema), never used in a film: {sum(not use[d] for d in BRAIN)}"); print(f"TEXT ({len(TEXT)}): " + ", ".join(TEXT)); print(f"TRANSITIONS ({len(TRANS)}): " + ", ".join(TRANS)); print(f"CAMERA ({len(CAM)}): " + ", ".join(CAM)); return
    P = Path(sys.argv[1]).resolve(); F = P / "checklist.json"; AF = P / "analysis.json"; run = lambda *a: subprocess.run([sys.executable, "-X", "utf8", str(R / "scripts/analyse_script.py"), str(P), *a], capture_output=True, text=True, encoding="utf8")
    if "--check" not in sys.argv and "--built" not in sys.argv: run()
    if not AF.exists(): sys.exit("CHECKLIST NOT READY: write script.md, then run scripts/edit_checklist.py " + P.name)
    A = json.loads(AF.read_text(encoding="utf8")); L = A["lines"]; others = [f for f in films() if f[1] != P.name]; use = Cn(x for *_, d in others for x in d); mine = json.loads(F.read_text(encoding="utf8")).get("made", 0) if F.exists() else 0; older = [f for f in others if not mine or f[0] < mine] or others; last = set(older[-1][2]) - FIXED if older else set(); openings = {d[0] for *_, d in others}
    if "--check" not in sys.argv and "--built" not in sys.argv:
        import time; short = fmt(P) == "9:16"
        old = json.loads(F.read_text(encoding="utf8")) if F.exists() else {}; _n = Cn(); _m = Cn(); nth = lambda c, t: (c.update([t]), (t, c[t]))[1]; O = {nth(_n, q["text"]): q for q in old.get("lines", [])}; out = []; hist = []; tl = []; tr = []; cm = []; when = {}; tuse = Cn()
        for i, q in enumerate(L):
            o = O.get(nth(_m, q["text"]), {}); s = q["text"].lower(); sig = set(q.get("signals", [])) | ({"quote"} if q.get("ref") else set()); wd = set(re.findall(r"[a-z]{4,}", s)) - set("that this with from they them have were what when then only just into your like will over very about because could would there their said come came went after before every never always".split())
            g2 = [group(d) for d in hist[-2:]]; li = [light(d) for d in hist[-3:]]
            def score(d):
                w = BRAIN[d]["when"].lower(); v = 3.2 * sum(bool(re.search(r"\b" + re.escape(x[:6]), w)) for x in wd) + 1.3 * len(sig & set(BRAIN[d]["tags"])) + (1.5 if d in CINE else 1.4 if BRAIN[d]["kit"] == "old" else 0) - 1.2 * use[d] - (3 if d in last else 0)
                if d in when and (d not in FIXED or i - when[d] < 6): v -= 30 if i - when[d] < 12 or d in FIXED else 6
                if len(g2) == 2 and g2[0] == g2[1] == group(d): v -= 9
                if len(li) == 3 and set(li) == {"dark"} and light(d) == "dark": v -= 7
                if i == 0 and d in openings: v -= 20
                return v - (2.5 if d in FIXED else 0)
            tr4 = sorted((d for d in BRAIN if not short or d in TALL), key=score, reverse=True)[:4]
            if q.get("ref"): tr4 = ["verse"] + tr4[:3]
            if "--fill" in sys.argv and not q.get("device"): q["device"] = tr4[0] if short else "window" if i in (3, len(L) - 2) and len(L) > 8 else "truth" if i == round(len(L) * .7) else "step" if i == round(len(L) * .3) else tr4[0]
            D = parts(q.get("device")); d0 = next((x for x in D if x in BRAIN), None); go = D == ["="]
            t = o.get("look") or ("none" if go else "verse" if d0 == "verse" else None)
            if not t:
                want = i % 2 == 0 or i < 3 or bool(sig & {"number", "question", "word"}); C = sorted((k for k in TEXT if k not in ("verse", "none", "inside") and k not in tl[-5:]), key=lambda k: (-len(sig & set(TEXT[k].split("|")[1].split(","))) + 1.1 * tuse[k], k)); t = C[0] if want and d0 not in ("window", "truth") else "none"
            x = o.get("trans") or ("cut" if i == 0 or go or i % 5 in (1, 3) else sorted((k for k in TRANS if k != "cut" and k not in tr[-4:]), key=lambda k: (Cn(tr)[k], (hash_(q["text"] + k))))[0])
            c = o.get("cam") or sorted((k for k in CAM if k not in cm[-2:]), key=lambda k: (Cn(cm)[k], hash_(k + q["text"])))[0]
            if t != "none": tl.append(t); tuse[t] += 1
            if x != "cut": tr.append(x)
            cm.append(c); [when.__setitem__(d, i) for d in D if d in BRAIN]; hist += [d for d in D if d in BRAIN][:1]
            out.append(dict(n=i, text=q["text"], device=q.get("device", ""), family=group(d0) if d0 else "", light=light(d0) if d0 else "", look=t, trans=x, cam=c, sound=q.get("sound", ""), ideas=tr4))
        AF.write_text(json.dumps(A, ensure_ascii=False, indent=1), encoding="utf8"); F.write_text(json.dumps(dict(made=old.get("made") or int(time.time()), lines=out), ensure_ascii=False, indent=1), encoding="utf8")
        md = [f"# Editor's checklist: {P.name}\n", "Made right after the script, before voice and shots. Change device in `analysis.json`; look, trans, cam in `checklist.json`; run the checklist again.\n", "| # | Sentence | Device | Family | Light | Text look | Transition | Camera | Other fitting devices |", "|---|---|---|---|---|---|---|---|---|"] + [f"| {q['n']} | {q['text']} | **{q['device'] or '?'}** | {q['family']} | {q['light']} | {q['look']} | {q['trans']} | {q['cam']} | {', '.join(q['ideas'])} |" for q in out]
        (P / "CHECKLIST.md").write_text("\n".join(md) + "\n", encoding="utf8", newline="\n"); print(len(out), "sentences,", sum(not q["device"] for q in out), "without a device. Plan: CHECKLIST.md"); return
    # ================= THE GATE
    if not F.exists(): sys.exit(f"CHECKLIST MISSING: the first step after the script is: python scripts/edit_checklist.py projects/{P.name}")
    C = json.loads(F.read_text(encoding="utf8"))["lines"]; n = len(C); bad = []; r = run("--check"); note = []
    if r.returncode: bad += ["script analysis: " + l.strip(" -") for l in r.stdout.splitlines() if l.startswith("  - ") and "not built" not in l][:12]
    if [q["text"] for q in C] != [q["text"] for q in L]: bad.append("the script changed: run the checklist again")
    elif [q["device"] for q in C] != [q.get("device", "") for q in L]: bad.append("a device was changed in analysis.json: run the checklist again")
    for q in C:
        for k, T in (("look", TEXT), ("trans", TRANS), ("cam", CAM)):
            if q.get(k) not in T: bad.append(f"sentence {q['n']}: {k} '{q.get(k)}' is not a locked style")
    M = [(q["n"], d) for q in C for d in parts(q["device"]) if d in BRAIN]; V = [d for _, d in M if d not in FIXED]; cine = [d for _, d in M if d in CINE]
    if len(cine) < n * .5: bad.append(f"only {len(cine)} cinema devices for {n} sentences (want {round(n * .5)})")
    oldd = [d for _, d in M if BRAIN[d]["kit"] == "old"]  # owner 2026-12-24: mix old and new
    if n >= 12 and len(oldd) < int(n * .12): bad.append(f"only {len(oldd)} devices of the old collection for {n} sentences (want {int(n * .12)}): they explain the facts, the cinema devices give the feeling")
    for a, b, c in zip(M, M[1:], M[2:]):
        if group(a[1]) == group(b[1]) == group(c[1]) and a[1] in CINE: bad.append(f"sentences {a[0]} to {c[0]}: three times '{group(a[1])}' in a row, boring")
    for k in range(len(cine) - 3):
        if {light(d) for d in cine[k:k + 4]} == {"dark"}: bad.append(f"four dark pictures in a row: {', '.join(cine[k:k + 4])}")
    if n >= 12 and len({group(d) for d in cine}) < 5: bad.append("use at least 5 of the 6 cinema families (sky, fire, water, light, earth, edit)")
    H = [d for _, d in M[:3]]
    if len({group(d) for d in H}) < min(2, len(H)) or sum(d in CINE for d in H) < min(2, len(H)): bad.append(f"weak hook: the first 3 devices {H} (2 cinema devices from different families)")
    if M and M[0][1] in openings and M[0][1] not in FIXED: bad.append(f"another film already opens with '{M[0][1]}'")
    if V and last and len(set(V) & last) > .4 * len(set(V)): bad.append(f"{len(set(V) & last)} of {len(set(V))} devices were also in the last film ({older[-1][1]}): choose new ones (limit 40 %)")
    X = [q for q in C if q["look"] not in ("none", "verse")]; T = Cn(q["look"] for q in X)
    for a, b in zip(X, X[1:]):
        if a["look"] == b["look"] != "inside": bad.append(f"sentences {a['n']} and {b['n']}: text look '{a['look']}' twice in a row")
    if len(X) >= 10:
        bad += [f"text look '{k}' is {v / len(X):.0%} of all texts (limit {35 if k == 'inside' else 18} %)" for k, v in T.items() if v / len(X) > (.35 if k == "inside" else .18)]
        if len(T) < min(12, round(len(X) * .45)): bad.append(f"only {len(T)} text looks (want {min(12, round(len(X) * .45))})")
    if n >= 8 and not .2 * n <= len(X) <= .7 * n: bad.append(f"text in {len(X)} of {n} sentences (want 20 to 70 %)")
    Y = [q["trans"] for q in C if q["trans"] != "cut"]
    if n >= 10 and (len(Y) < n * .25 or len(Y) > n * .7): bad.append(f"{len(Y)} special transitions for {n} sentences (want 25 to 70 %)")
    bad += [f"transition '{a}' twice in a row" for a, b in zip(Y, Y[1:]) if a == b][:3]
    if n >= 20 and len(set(Y)) < 6: bad.append(f"only {len(set(Y))} kinds of transition (want 6)")
    bad += [f"camera '{a['cam']}' three times in a row at {a['n']}" for a, b, c in zip(C, C[1:], C[2:]) if a["cam"] == b["cam"] == c["cam"]][:3]
    def file(f, *w):  # the other locked rules, read from the film's own files
        if (P / f).exists():
            s = (P / f).read_text(encoding="utf8"); [bad.append(f"{f}: locked setting is missing: {t}") for x, t in w if x not in s]
    file("make_voice.py", ("oyxaSt75JW8l04MCJaSo", "voice Jonathon"), ("eleven_v4", "Eleven v4")); file("align.py", ("SLOW=1.1", "speed 1.1")); file("film_sound.py", ("UNDER=-22.5", "music 22.5 dB under the voice")); file("render.sh", ("render_gpu.py", "render on the graphics card"), ("edit_checklist.py", "this checklist before the render"))
    if (P / "sound.json").exists() and len(json.loads((P / "sound.json").read_text())["beds"]) > 4: bad.append("music: at most 4 parts")
    if "--built" in sys.argv:
        S = json.loads((P / "build/film.json").read_text(encoding="utf8"))["video"]["scenes"] if (P / "build/film.json").exists() else sys.exit("no build/film.json: run film.py"); K = {d["k"] for s in S for d in s["dev"]} | {"figure"} | ({"verse"} if any(s.get("verse") for s in S) else set())
        looks = {x["k"] for s in S for x in s["texts"]} | ({"verse"} if "verse" in K else set()) | ({"inside"} if any(d.get("t") and d["k"] in CINE for s in S for d in s["dev"]) else set()) | {"none"}; tr = {s.get("trans", "cut") for s in S} | {"cut"}
        for name, want, have in (("devices", {d for _, d in M}, K), ("text looks", {q["look"] for q in C}, looks), ("transitions", {q["trans"] for q in C}, tr)):
            if want - have: bad.append(f"planned but not in the film, {name}: {', '.join(sorted(want - have))}")
    if all(q.get("device") for q in L):  # THE SECOND LOOK (cross_check.py): fit, pull, subscribe, likeness with the last films
        xb, xn, xs = cross_check.run(P, "--built" in sys.argv); bad += ["cross-check: " + x for x in xb]; note += xn; print(f"cross-check {xs}/100" + "".join("\n  note: " + x for x in xn[:8]))
    print(f"{fmt(P)} | {n} sentences | {len({d for _, d in M})} devices ({len(set(cine))} cinema, {len(set(oldd))} old, {sum(not use[d] for d in set(V))} never used before) | families {dict(Cn(group(d) for d in cine))} | {len(T)} text looks | {len(set(Y))} transitions")
    print("CHECKLIST OK" if not bad else "CHECKLIST NOT READY:\n  - " + "\n  - ".join(bad[:40])); sys.exit(bool(bad))
def hash_(s): import zlib; return zlib.crc32(s.encode())
if __name__ == "__main__": main()
