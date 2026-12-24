"""100 shots after the spoken story (story.py): every device starts with its sentence, its event lands on the word. film.py --holds first (gives short sentences enough time), then align.py again, then film.py -> build/film.json + build/film_sfx.json"""
import json, re, sys; from pathlib import Path
H = Path(__file__).parent; sys.path.insert(0, str(H.parent / "cinema-kit")); import reel100 as K; from reel100 import f, sc, bg; from story import ALL
W = json.loads((H / "build/words.json").read_text(encoding="utf8")); LN = W["lines"]; nz = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
assert [l["text"] for l in LN] == [a[3] for a in ALL], "the voice is not from this story"
if "--holds" in sys.argv:  # nobody understands a picture in one second: at least 2 s, more for pictures that change
    old = json.loads((H / "holds.json").read_text()) if (H / "holds.json").exists() else {}; hold = {}
    for i, l in enumerate(LN[:-1]):
        ev = bool(ALL[i][2]); need = 2.25 if ev else 1.9; gap = LN[i + 1]["s"] - l["e"]; d = LN[i + 1]["s"] - l["s"]
        if d < need: hold[str(i)] = round(max(.05, need - d + float(old.get(str(i), 0))), 2)
        elif str(i) in old: hold[str(i)] = old[str(i)]
    for k, v in {0: 1.3, 65: .5, 68: 1.0, 78: .9}.items(): hold[str(k)] = max(v, float(hold.get(str(k), 0)))
    (H / "holds.json").write_text(json.dumps(hold)); print(len(hold), "holds"); sys.exit()
K.ART = H / "build/public/art"
O = {  # what differs from the show reel: people and words that fit the sentence
    "firstlight": dict(t="", ), "galaxy": dict(t=""), "starflight": dict(figs=[]), "oceanwaves": dict(t=""), "daynight": dict(t=""), "vinegrow": dict(t=""), "dustbreath": dict(t="", figs=[f("cain-alone", 50, 72, 5)]), "silhouette": dict(t="", figs=[f("cain-alone", 60, 66, 9)]),
    "rainfall": dict(t=""), "stormsea": dict(figs=[f("ark", 50, 40, 30, air=1)]), "sunshower": dict(t="A PROMISE", figs=[f("ark", 50, 40, 8)]), "whitebirds": dict(t=""), "deepcamera": dict(figs=[f("prophet", 50, 84, -4)]), "meteors": dict(t="SODOM"),
    "holyfire": dict(t="", figs=[f("bush", 56, 50, 10)], lx=.56, ly=.35), "bloodriver": dict(t=""), "partedsea": dict(t=""), "stonecarve": dict(t="THE LAW", fs=330), "goldmelt": dict(t="GOLD", fs=430), "sandstorm": dict(t="40 YEARS", figs=[f("moses-lead", 50, 40, 6)]), "clothwave": dict(t=""),
    "boltstrike": dict(t=""), "underwater": dict(t="", figs=[f("job", 50, 46, 26, air=1)]), "snowfall": dict(figs=[f("prophet", 36, 70, 5)]), "wildfire": dict(t=""), "furnace": dict(t="", figs=[f("three-men", 42, 62, 5), f("hands-light", 80, 22, 40, air=1)]), "leavesfall": dict(t="400 YEARS"), "frostover": dict(t="SILENCE", figs=[]),
    "torchlight": dict(figs=[f("soldier-torch", 24, 70, 5), f("jehosheba-hide", 74, 50, 6)]), "wineturn": dict(t="WINE"), "sketchin": dict(figs=[f("peter", 34, 74, 3), f("jesus-walk", 70, 74, 5, flip=True)]), "wetglass": dict(figs=[f("mothers-cry", 50, 50, 6)]), "sandwriting": dict(t="NO STONE", fs=300),
    "campfire": dict(bg="art/bg-palace-dark-01.jpg", figs=[f("servant-girl", 26, 62, 5), f("peter-deny", 78, 58, 4)]), "dollyzoom": dict(figs=[f("peter", 50, 84, -4)]), "dissolvedust": dict(figs=[f("joseph-staff", 50, 78, 4)]), "sunriser": dict(t="ALIVE", fs=210, ty=230), "cloudbreak": dict(t="FORGIVEN"), "firetext": dict(t="FIRE", fs=420), "oldfilm": dict(t="ROME"),
    "burnpaper": dict(b=sc("rome-sun", f("paul-write", 50, 70, 5))), "hologram": dict(figs=[f("bible-open", 50, 46, 26)]), "doublexposure": dict(), "freezeframe": dict(t="YOU", fs=260, ty=330), "starfall": dict(figs=[f("people", 50, 40, 5)]), "jewelcity": dict(t=""), "glory": dict(),
}
SND = {"dustbreath": "wind,shimmer@go", "firstlight": "whoosh@go,boom@go,choir@go", "thunder": "storm,thunder@go,thunder@+.95"}
X = {s["dev"][0]["k"]: s for s in K.X}; out = []; ev = []; st = [0 if i == 0 else l["s"] - .1 for i, l in enumerate(LN)]; TR = ["cut", "cut", "fade", "cut", "flash", "cut", "whip", "cut", "fade", "cut", "through", "cut"]
def word(l, w):
    m = re.match(r"([A-Za-z']+)([+-][\d.]+)?$", w); q = [x for x in l["words"] if nz(x[0]) == nz(m[1])] or [x for x in l["words"] if nz(x[0]).startswith(nz(m[1]))]; assert q, (w, l["text"]); return q[-1][1] + float(m[2] or 0)
for i, (k, feel, w, text) in enumerate(ALL):
    s = X[k]; d = (st[i + 1] if i + 1 < len(st) else W["total"] - 1.2) - st[i]; dev = json.loads(json.dumps(s["dev"][0])); go0 = dev.get("go"); dev.update(O.get(k, {}))
    if not dev.get("t"): dev.pop("t", None)
    if go0 is not None: dev["go"] = round(max(.12, word(LN[i], w) - st[i]) if w else min(go0, d * .38), 3)
    tag = dict(k="tag", text=f"{i+1} / 100  {k.upper()}", x=0, y=0, s=26, at=0)
    out.append(dict(d=round(d, 4), color="#000000", layers=[], texts=[tag], dev=[dev], fx=[], cam=dict(z=[1.0, 1.0]), trans="black" if i in (0, 79) else TR[i % 12] if "b" not in dev else "cut", sfx=[], shake=[]))
    for q in [q for q in (SND.get(k) or re.sub(r"@([\d.]+)", lambda m: "@go" if go0 is not None and abs(float(m[1]) - go0) < .45 else "@" + m[1], X[k]["snd"] if "snd" in X[k] else "")).split(",") if q]:
        n, _, a = q.partition("@"); g = dev.get("go", 0); at = g if a == "go" else g + float(a) if a.startswith("+") else min(float(a), d * .6) if a else 0; ev.append([n, round(st[i] + at, 3), 0 if a else round(d, 3)])
tot = sum(s["d"] for s in out); assert not K.MISS, K.MISS
(H / "build/film.json").write_text(json.dumps(dict(video=dict(fps=30, scenes=out, logo="logo.png", audio="film_mix.wav")))); (H / "build/film_sfx.json").write_text(json.dumps(dict(total=tot, ev=ev)))
ds = sorted((s["d"], s["dev"][0]["k"]) for s in out); print(len(out), "shots,", len({s["dev"][0]["k"] for s in out}), "devices,", round(tot, 1), "s, shortest", [(b, round(a, 1)) for a, b in ds[:5]], "longest", [(b, round(a, 1)) for a, b in ds[-4:]], "sounds", len(ev))
print("late events", [(s["dev"][0]["k"], s["dev"][0]["go"], round(s["d"], 1)) for s in out if s["dev"][0].get("go", 0) > s["d"] - .7])
