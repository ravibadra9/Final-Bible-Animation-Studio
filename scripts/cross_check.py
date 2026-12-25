"""THE CROSS-CHECK FILTER (owner, 2026-12-24): a second, separate look at the plan and at the finished shots. The checklist asks "is everything decided and varied?", this filter asks "does it FIT, does it pull the viewer on, does it earn the subscribe, does it look like the last film?"
  python scripts/cross_check.py projects/<slug>           -> the plan (after the checklist)
  python scripts/cross_check.py projects/<slug> --built   -> the plan + the shots in build/film.json
edit_checklist.py --check / --built run it automatically: nobody can skip it. Fix the plan, never the filter."""
import collections, json, re, statistics, sys; from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "scripts")); from device_brain import BRAIN, CINE, FIXED, SIG, TALL, fmt
CTA = {"btn", "poll", "fork", "progress", "lock", "knock", "stage", "gift", "step", "stops", "peek", "scale", "window", "arches", "hourglass", "timer", "bubblepic"}
FULL = set(CINE) | {"arches", "duel", "strips", "rec", "worlds", "step", "slices", "cinema", "three", "splitscreen", "journey", "wall"}   # they fill the whole picture themselves
stem = lambda s: {w[:5] for w in re.findall(r"[a-z]{4,}", s.lower())} - {w[:5] for w in "that this with from they them have were what when then only just into your like will over very about because could would there their said come came went after before every never always somebody something one thing shows says".split()}
parts = lambda s: [x.strip() for x in re.split(r"[+,]", s or "") if x.strip()]; sig = lambda t: {k for k, r in SIG if re.search(r, t if k == "person" else t.lower())}
def plan(P):
    bad, note = [], []; L = json.loads((P / "analysis.json").read_text(encoding="utf8"))["lines"]; n = len(L); short = fmt(P) == "9:16"; sec = [q.get("seconds") or len(q["text"].split()) / 3.3 for q in L]; at = [sum(sec[:i]) for i in range(n)]; tot = sum(sec)
    # 1 does the device FIT the sentence? looked up again, without the checklist's own score
    weak = []
    for q in L:
        for d in parts(q["device"]):
            if d == "=" or d in FIXED or d not in BRAIN: continue
            S = stem(q["text"] + " " + q.get("meaning", "")); W = stem(BRAIN[d]["when"] + " " + d); own = stem(q["text"]) & stem(q.get("why", "") + " " + q.get("shows", ""))
            if not (S & W or set(BRAIN[d]["tags"]) & sig(q["text"]) or own): weak.append((q["n"], d))
    for i, d in weak: (bad if i < 5 else note).append(f"sentence {i}: nothing connects '{d}' ({BRAIN[d]['when'][:50]}) with the words. Say it in `why`/`shows` with a word of the sentence, or take another device")
    if len(weak) > n * .1: bad.append(f"{len(weak)} of {n} devices do not clearly fit their sentence (limit 10 %)")
    # 2 reasons that were copied are no reasons
    w = [re.sub(r"\W+", " ", q.get("why", "").lower()).strip() for q in L if q["device"].strip() != "="]
    if len(set(w)) < len(w) * .9: bad.append(f"only {len(set(w))} different reasons for {len(w)} decisions: reasons were copied, think about every sentence")
    # 3 the first seconds
    h = " ".join(q["text"] for q in L[:3]); f = L[0]["text"]
    if len(f.split()) > 16: bad.append(f"the first sentence has {len(f.split())} words (limit 16): too slow for a hook")
    if not (re.search(r"\?|\b(you|your|never|wrong|secret|nobody|impossible|lie|only|why|three|killed?|dead|hid)\b", h.lower())): bad.append("the first 3 sentences have no question, no 'you' and no surprise: nobody has a reason to stay")
    # 4 it must pull on all the time: a question, a turn or a surprise again and again
    gap, last = (11 if short else 40), 0; pull = re.compile(r"\?|^(but|and then|then|now|until|yet|so|wait|except)\b|\b(secret|hidden|hides?|clue|twist|wrong|never|nobody|strange|impossible|mistake|instead|however)\b", re.I)
    for i, q in enumerate(L):
        if pull.search(q["text"]):
            last = at[i] + sec[i]
        elif at[i] + sec[i] - last > gap: bad.append(f"around sentence {i} ({at[i]:.0f} s): {gap} s without a question, a turn or a surprise. The viewer can leave here"); last = at[i] + sec[i]
    early = [i for i, q in enumerate(L) if "?" in q["text"] and at[i] < (15 if short else 60)]
    if len(early) < (1 if short else 2): bad.append(f"{len(early)} open question(s) in the first {'15 s' if short else 'minute'} (want {1 if short else 2})")
    # 5 the subscribe must be EARNED: a reason, the right moment, a picture that acts. Never begging, never a trick
    sub = [i for i, q in enumerate(L) if re.search(r"\bsubscrib|\bfollow (me|us|for)", re.sub(r'["\u201c][^"\u201d]*["\u201d]', "", q["text"].lower()))]  # "follow me" inside a Bible quote is Jesus, not us
    beg = re.compile(r"please (subscribe|like)|smash|hit that|don'?t forget to|make sure (to|you)|support (the|my|our) channel", re.I)
    for i in [i for i, q in enumerate(L) if beg.search(q["text"])]: bad.append(f"sentence {i}: this is begging. Give a reason: a bet, a promise that is kept, the next secret")
    want = (1, 1) if short else (2, 4)
    if not want[0] <= len(sub) <= want[1]: bad.append(f"subscribe is said {len(sub)} times (want {want[0]}{'' if want[0] == want[1] else ' to ' + str(want[1])})")
    for i in sub:
        near = " ".join(q["text"] for q in L[max(0, i - 2):i + 2]).lower()
        if not re.search(r"\b(if|because|so|when|bet|deal|next|then|until|before|want|promise|why)\b|\?", near): bad.append(f"sentence {i}: subscribe without a reason in the sentences around it")
        if not set(parts(L[i]["device"])) & CTA and not (i and set(parts(L[i - 1]["device"])) & CTA): bad.append(f"sentence {i}: subscribe needs a picture that acts (one of {', '.join(sorted(CTA)[:9])} ...)")
    if sub and not short:
        if at[sub[0]] > max(90, tot * .25): bad.append(f"the first subscribe comes at {at[sub[0]]:.0f} s: make the bet or the promise in the first 90 s")
        if at[sub[-1]] < tot * .75: bad.append("no subscribe at the end, after the answer was given")
    if sub and short and at[sub[0]] < tot * .5: bad.append("Short: the subscribe comes before the answer. First give, then ask")
    # 6 the end opens the next film (long) or runs into the beginning again (Short)
    e = " ".join(q["text"] for q in L[-3:])
    if not short and "?" not in e and not re.search(r"\b(next|waiting|watch|open)\b", e.lower()): bad.append("the end does not open the next question: the viewer leaves the channel here")
    if short and tot > 58: bad.append(f"Short: {tot:.0f} s (limit 58)")
    if short and not stem(L[-1]["text"]) & stem(h): note.append("Short: the last sentence does not lead back to the first one (a loop is watched twice)")
    # 7 tall films: only devices that are drawn for the tall picture
    if short: bad += [f"sentence {q['n']}: '{d}' is only drawn for wide films" for q in L for d in parts(q["device"]) if d in BRAIN and d not in TALL and d not in FIXED]
    return bad, note
def built(P):
    bad, note = [], []; V = json.loads((P / "build/film.json").read_text(encoding="utf8"))["video"]; S = V["scenes"]; n = len(S); tall = V.get("format") == "9:16"; D = [s["d"] for s in S]
    full = lambda s: any(d["k"] in FULL for d in s["dev"]); plain = [i for i, s in enumerate(S) if not s.get("bg") and not s.get("panels") and not s.get("verse") and not full(s)]
    if len(plain) > n * .15: bad.append(f"{len(plain)} of {n} shots are a plain colour with rays (limit 15 %): give them a real place. First ones {plain[:10]}")
    ppl = sum("/ch-" in json.dumps([s["layers"], s["dev"]]) for s in S)
    if ppl < n * .5: bad.append(f"people in only {ppl} of {n} shots (want half): things alone are boring")
    flat = [s for s in S if not any(d["k"] in CINE for d in s["dev"])]; zoom = [s for s in flat if not s.get("cam", {}).get("k") and not s.get("cam", {}).get("x") and not s.get("cam", {}).get("y") and (s.get("cam", {}).get("z") or [1, 1])[-1] >= (s.get("cam", {}).get("z") or [1, 1])[0]]
    if len(flat) >= 8 and len(zoom) > len(flat) * .45: bad.append(f"{len(zoom)} of {len(flat)} normal shots only zoom in slowly (limit 45 %): let the camera travel (cam=dict(k=[...])), pull, slide")
    if n >= 10 and statistics.pstdev(D) / statistics.mean(D) < .3: bad.append("all shots have nearly the same length: mix quick ones with some of 6 to 9 s")
    for i, s in enumerate(S):
        ev = sorted({round(float(x), 1) for x in re.findall(r'"(?:at|go|t|open|hit|show|end)": ([\d.]+)', json.dumps(s)) if 0 < float(x) < s["d"]} | {0, s["d"]}); q = max(b - a for a, b in zip(ev, ev[1:]))
        if q > (3.5 if tall else 5) and not s.get("verse") and not any(d["k"] in CINE for d in s["dev"]): note.append(f"shot {i}: {q:.1f} s where nothing new happens")
        if any(d["k"] in CINE for d in s["dev"]) and s["d"] > (4.5 if tall else 7): note.append(f"shot {i}: the same cinema picture for {s['d']:.1f} s")
    if len(note) > n * .12: bad.append(f"{len(note)} shots stand still too long (limit 12 %)")
    t = 0; k = 0
    while k < n and t < (9 if tall else 20): t += D[k]; k += 1
    if k and t / k > (2.8 if tall else 3.6): bad.append(f"the opening is slow: {t / k:.1f} s per shot (limit {2.8 if tall else 3.6})")
    if tall:
        for i, s in enumerate(S):
            for x in s["texts"]:
                if x.get("y") and x["k"] not in ("tag",) and not (150 <= x["y"] <= 1500 and 90 <= x.get("x", 540) <= 990): bad.append(f"shot {i}: text '{(x['text'].strip() or x['k'])[:20]}' sits under the Shorts buttons or at the edge (x 90 to 990, y 150 to 1500)")
    mine = [tuple(sorted({d["k"] for d in s["dev"]})) for s in S[:3]]
    for q in (R / "projects").glob("*/build/film.json"):
        if q.parent.parent.name == P.name: continue
        o = json.loads(q.read_text(encoding="utf8"))["video"]["scenes"]
        if len(o) > 30 and mine and mine[0] and mine[0] == tuple(sorted({d["k"] for d in o[0]["dev"]})): bad.append(f"the first shot is built like the one of {q.parent.parent.name}")
    return bad, note
def run(P, film=False):
    b, m = plan(P)
    if film and (P / "build/film.json").exists(): x, y = built(P); b += x; m += y
    return b, m, max(0, 100 - 9 * len(b) - 2 * len(m))
if __name__ == "__main__":
    b, m, s = run(Path(sys.argv[1]).resolve(), "--built" in sys.argv); [print("  note:", x) for x in m[:12]]; print(f"CROSS-CHECK {'OK' if not b else 'FAILED'}: {s}/100" + "".join("\n  - " + x for x in b[:30])); sys.exit(bool(b))
