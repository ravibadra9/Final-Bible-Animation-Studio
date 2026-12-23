"""Show reel of kit part 2: every tool once, with its name in the corner. python reel2.py -> build/reel2.json (uses the art of why-god-created-lucifer)"""
import json; from pathlib import Path
H = Path(__file__).parent; P = H.parent / "why-god-created-lucifer/build"; AR = json.loads((P / "art.json").read_text()); a = lambda n: f"art/{n}.png"; b = lambda n: f"art/bg-{n}-01.jpg"
def L(n, x, y, h, **k): return dict(dict(img=a(n), ar=AR[n], x=x, y=y, h=h, enter="cut", at=0), **k)
def f(n, x, h, bt=0, flip=False): return dict(img=a(n), x=x, h=h, b=bt, flip=flip)
def sc(bg, *fs, **k): return dict(bg=b(bg), figs=list(fs), **k)
R = []
def S(name, d, bg=None, L=(), X=(), D=(), F=(), tr="cut", **k):
    s = dict(d=d, layers=list(L), texts=[*X, dict(k="tag", text=name, x=0, y=0, s=30, at=0)], dev=list(D), fx=list(F), cam=k.pop("cam", dict(z=[1, 1.07])), trans=tr, sfx=[], shake=k.pop("shake", []), **k)
    if bg: s.update(dict(color=bg) if bg.startswith("#") else dict(bg=b(bg)))
    R.append(s)
LU, FO, HO, VI = "ch-lucifer-glory-01", "ch-foe-loom-01", "ch-host-explain-02", "ch-viewer-01"
S("whisper", 2.6, "#050509", X=[dict(k="whisper", text="look...", at=.3, s=64)])
S("rank + pixel", 3.6, "war", [L("ch-foe-rage-01", 1380, 1080, 900, cloth=1.2)], [dict(k="rank", label="ENEMY #1", text="LUCIFER", x=640, y=430, s=170, at=.2, clear=2.4)], tr="whip")
S("pixel", 3.2, "library", [L(HO, 420, 1090, 820)], [dict(k="stack", text=" ", x=1230, y=300, s=60, at=.2, lines=[dict(t="He was created", s=80, c="w", at=.2)]), dict(k="pixel", text="PERFECT", x=1230, y=520, s=180, at=.7, clear=2.0)], tr="fade")
S("neon", 2.8, "#120f22", [], [dict(k="neon", text="3 ANSWERS", x=960, y=500, s=210, at=.2)], F=[dict(k="stars")])
S("pile", 4.6, None, D=[dict(k="pile", at=0, z="top", photos=[dict(sc("garden", f("ch-adam-eve-hide-01", 50, 66)), at=.0, title="THE LIE"), dict(sc("field", f("ch-cain-alone-01", 45, 74)), at=1.1, title="MURDER", c="r"), dict(sc("nile", f("ch-mother-basket-01", 50, 64)), at=2.2, title="FEAR"), dict(sc("golgotha", f("ch-jesus-cross-01", 50, 90)), at=3.3, title="THE CROSS")])], tr="through")
S("pen", 4.2, "#4a2f1d", D=[dict(k="pen", at=0, x=900, y=210, w=1150, s=100, img=a("pr-pen-hand-01"), hand=640, lines=[dict(t="1. God knew.", at=.6), dict(t="2. God could stop it.", at=1.6), dict(t="3. He didn't.", at=2.8, c="r")])], tr="tear")
S("scale", 5.2, "#f3efe6", D=[dict(k="scale", at=0, x=960, y=330, left=[dict(t="PAIN", at=.5, w=1), dict(t="WAR", at=1.1, w=1)], right=[dict(t="LOVE", at=2.4, w=1.6), dict(t="FREEDOM", at=3.2, w=1.8)])], F=[dict(k="grid", dur=.01)], tr="slide")
S("three", 4.2, "#000000", D=[dict(k="three", at=0, panels=[dict(sc("garden", f("ch-eve-stand-01", 50, 58)), t="A MISTAKE?", at=0, out=1.8), dict(sc("war", f(FO, 50, 80)), t="EVIL?", at=.35, out=2.5), dict(sc("heaven-gate", f(VI, 50, 66)), t="A CHOICE?", at=.7)])], cam=dict(z=[1, 1]))
S("heads", 3.0, "herod", [L(LU, 960, 1010, 820)], D=[dict(k="heads", at=.2, n=7, cheer=1, z="front")], F=[dict(k="rays", x=960, y=420, op=.5)], tr="iris")
S("laser", 2.8, "#08070f", [L("ch-foe-back-01", 380, 1180, 960)], [dict(k="stack", text=" ", x=1230, y=380, s=60, at=.5, lines=[dict(t="THE BIGGEST", s=90, c="w", at=.5), dict(t="MYSTERY", s=190, c="o", at=.9, f="a")])], D=[dict(k="laser", at=0, z="back")])
S("slices", 3.0, "#000000", [], [dict(k="giant", text="WHY?", x=960, y=560, s=520, at=.8, c="y")], D=[dict(k="slices", at=0, z="back", scenes=[sc("heaven-gate", f(LU, 50, 86)), sc("war", f(FO, 50, 90)), sc("golgotha", f("ch-jesus-cross-01", 50, 92))])], tr="flash")
S("swap", 4.4, "#000000", [L("ch-host-think-01", 960, 1100, 900)], [dict(k="hand", text="everywhere the same question", x=960, y=130, s=76, at=.6, c="w", rot=-2)], D=[dict(k="swap", at=0, z="back", places=[dict(bg=b(n), at=i * .85) for i, n in enumerate(["garden", "field", "nile", "bethlehem", "golgotha"])])])
S("tv", 3.8, "colonial-room", D=[dict(k="tv", at=.1, x=960, y=510, w=1050, stars=2, starsAt=2.0, **sc("garden", f("ch-foe-point-01", 34, 78), f("ch-eve-stand-01", 74, 60)))], tr="fade")
S("web", 4.6, "#f3efe6", D=[dict(k="web", at=0, nodes=[dict(t="GOD'S PLAN", x=960, y=150, at=.2, s=60, c="#b9791c"), dict(t="LUCIFER", img=a(LU), x=440, y=610, h=330, at=1.0, **{"from": 0}), dict(t="ADAM + EVE", img=a("ch-adam-eve-hide-01"), x=960, y=640, h=270, at=1.8, **{"from": 0}), dict(t="YOU", img=a(VI), x=1480, y=610, h=330, at=2.6, c="#c8202a", **{"from": 0})])], F=[dict(k="grid", dur=.01)], tr="slide")
S("armies", 4.2, None, D=[dict(k="armies", at=0, z="back", units=[dict(x=250, y=500, to=[720, 500], at=.5, c="#fff", t="ANGELS", cols=9, rows=6), dict(x=1750, y=560, to=[1200, 520], at=.5, c="#d0202a", t="REBELS", cols=7, rows=5)])], tr="whip")
S("wall", 4.2, None, D=[dict(k="wall", at=0, z="back", dur=1.9, pick=2.6, scenes=[sc("heaven-gate", f(LU, 50, 88)), sc("garden", f("ch-eve-stand-01", 50, 70)), sc("field", f("ch-cain-alone-01", 50, 74)), sc("war", f(FO, 50, 90)), sc("nile", f("ch-mother-basket-01", 50, 66)), sc("bethlehem", f("ch-shepherds-01", 50, 60)), sc("golgotha", f("ch-jesus-cross-01", 50, 90)), sc("library", f("ch-paul-write-01", 50, 74))])], cam=dict(z=[1, 1]))
json.dump(dict(video=dict(fps=30, scenes=R, logo="logo.png")), open(H / "build/reel2.json", "w")); print(len(R), "tools", round(sum(s["d"] for s in R), 1), "s")
