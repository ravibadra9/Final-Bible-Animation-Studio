"""LOCKED (owner, 2026-12-23): no repetitive films. Reads build/film.json, lists every broken rule. usage: variety.py projects/<slug>"""
import json, sys, collections
S = json.load(open(sys.argv[1] + "/build/film.json", encoding="utf8"))["video"]["scenes"]; n = len(S); bad = []; Cn = collections.Counter
OLD = {"key", "red", "box", "quiet"}; sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent)); from device_brain import BRAIN; NEWDEV = set(BRAIN) | {"medal", "desk", "cinema", "lids", "wipe", "journey", "boxes", "crowd", "note", "ring", "pile", "pen", "scale", "three", "heads", "laser", "slices", "swap", "tv", "web", "armies", "wall", "meter", "timeline", "lock", "tangle", "ruler", "chips", "venn", "file", "portal", "rain", "arrows", "curtain", "board", "reveal"}
tx = Cn(x["k"] for s in S for x in s["texts"]); tot = max(1, sum(tx.values())); old = sum(tx[k] for k in OLD) / tot
pl = lambda s: s.get("bg") or next((d["bg"] for d in s["dev"] if d.get("bg")), None) or (s.get("color") if s.get("color") != "#000000" else "device " + "+".join(d["k"] for d in s["dev"]))  # a cinema device carries its place inside
def look(s): return (s.get("bg") or s.get("color"), tuple(sorted(x["k"] for x in s["texts"])), tuple(sorted(d["k"] for d in s["dev"])), len(s["layers"]))
def shape(s): return (tuple(sorted({x["k"] for x in s["texts"]})), tuple(sorted({d["k"] for d in s["dev"]})), min(3, len(s["layers"])))
if old > .35: bad.append(f"old text look {old:.0%} of all texts (limit 35 %)")
top = tx.most_common(1)[0] if tx else ("", 0)
if n >= 30 and top[1] / tot > .25: bad.append(f"one text look '{top[0]}' is {top[1]/tot:.0%} (limit 25 %)")
if len(tx) < min(7, n // 2): bad.append(f"only {len(tx)} text looks (want 7 or more)")
plain = [i for i, s in enumerate(S) if not s["dev"] and not s.get("verse") and not s.get("panels") and not any(l.get("kf") for l in s["layers"]) and all(x["k"] in OLD for x in s["texts"])]
if len(plain) / n > .15: bad.append(f"{len(plain)} plain shots (figure + old title), limit 15 %: first ones {plain[:12]}")
for i in range(n - 2):
    if shape(S[i]) == shape(S[i + 1]) == shape(S[i + 2]): bad.append(f"shots {i} to {i+2} are built the same way")
for i in range(n - 1):
    if S[i].get("bg") and S[i].get("bg") == S[i + 1].get("bg") and shape(S[i]) == shape(S[i + 1]): bad.append(f"shots {i} and {i+1}: same place, same build")
bg = Cn(pl(s) for s in S)
if n >= 30 and bg.most_common(1)[0][1] / n > .12: bad.append(f"place {bg.most_common(1)[0][0]} is used in {bg.most_common(1)[0][1]} shots (limit 12 %)")
nd = Cn(d["k"] for s in S for d in s["dev"] if d["k"] in NEWDEV)
if sum(nd.values()) < n * .25: bad.append(f"kit devices in only {sum(nd.values())} places (want {round(n*.25)})")
print(f"{n} shots | texts {dict(tx)} | kit devices {dict(nd)}"); print("VARIETY OK" if not bad else "VARIETY FAILED:\n  - " + "\n  - ".join(bad[:25])); sys.exit(bool(bad))
