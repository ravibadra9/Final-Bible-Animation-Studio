"""Show reel of kit part 3: every tool once, with its name in the corner. python reel3.py -> build/reel3.json (uses the art of why-god-created-lucifer)"""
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
MK, AN = "ch-mark-happy-01", "ch-anna-arms-01"
S("banner", 3.4, "heaven-gate", [L(LU, 960, 1330, 1080)], [dict(k="banner", text=" ", x=960, y=640, at=.2, lines=[dict(t="THE MOST BEAUTIFUL", at=.2, c="k", s=110), dict(t="ANGEL OF ALL", at=.7, c="o", s=150)])])
S("tiles", 4.4, "#f3efe6", [], [dict(k="tiles", text="FREE", x=960, y=470, s=270, at=.1, words=[dict(t="to love", at=1.4), dict(t="to obey", at=1.9), dict(t="to leave", at=2.4), dict(t="to fall", at=2.9)], ws=54)], F=[dict(k="grid", dur=.01)], tr="slide")
S("dict", 3.8, "#efe4cc", [L(LU, 1500, 1120, 640)], [dict(k="dict", text="Lu·ci·fer", say="[LOO-si-fer] name, Latin", meaning="light-bringer; the morning star", x=170, y=240, s=140, w=820, at=.1)], tr="tear")
S("third", 3.0, "garden", [L("ch-adam-eve-hide-01", 1250, 1050, 640)], [dict(k="third", text="THE GARDEN OF EDEN", sub="Genesis chapter 3", at=.3)], tr="iris")
S("meter", 4.0, "heaven-gate", [L(LU, 1180, 1120, 900)], [dict(k="stack", text=" ", x=640, y=80, s=60, at=.4, lines=[dict(t="PRIDE", s=130, c="r", at=.4)])], D=[dict(k="meter", at=0, x=330, y=540, w=210, h=760, **{"from": .1}, keys=[[.6, .4], [1.5, .72], [2.4, 1.0]], bad=1)], tr="whip")
S("timeline", 4.6, "#f3efe6", D=[dict(k="timeline", at=0, y=760, h=190, ih=430, go=[[1.2, 0], [2.0, 2], [2.8, 4]], parts=[dict(t="HEAVEN", c="#e2574c", w=1.2, img=a(LU)), dict(t="FALL", c="#f08a2c", w=.8), dict(t="EDEN", c="#efc12f", w=1, img=a("ch-eve-stand-01")), dict(t="ISRAEL", c="#4fae5a", w=1.6), dict(t="CROSS", c="#3f8fd6", w=1, img=a("ch-jesus-cross-01")), dict(t="TODAY", c="#8d5ac9", w=1.1)])], F=[dict(k="grid", dur=.01)], tr="fade")
S("lock", 3.6, "library", [L(HO, 420, 1090, 800)], [dict(k="hand", text="nobody asks this...", x=1230, y=170, s=80, at=.3, c="w")], D=[dict(k="lock", at=0, x=1230, y=560, s=1.25, rattle=.9, open=2.0)])
S("tangle", 4.4, "#5b2f1c", [L(VI, 380, 1090, 780)], [dict(k="stack", text=" ", x=1200, y=70, s=60, at=.5, lines=[dict(t="ONE BIG KNOT", s=110, c="w", at=.5)])], D=[dict(k="tangle", at=0, x=1200, y=620, r=330, dur=1.8, pull=3.0)], tr="through")
S("ruler", 3.8, "#f3efe6", D=[dict(k="ruler", at=0, a="GOD", b="PRIDE", **{"from": 0.02}, keys=[[1.0, .55], [2.2, .97]], img=a("ch-foe-think-01"), h=520, y=790, unit="steps", total=1000)], F=[dict(k="grid", dur=.01)], tr="slide")
S("chips", 4.2, "garden", [L("ch-host-think-01", 960, 1090, 880)], D=[dict(k="chips", at=0, items=[dict(t="A MISTAKE?", at=.2, flip=1.3), dict(t="A TEST?", at=.35, flip=1.8), dict(t="A PLAN?", at=.5, flip=2.3), dict(t="A CHOICE?", at=.65, flip=2.8, c="#d0201a")])], tr="whip")
S("venn", 3.8, "#f3efe6", D=[dict(k="venn", at=0, a=dict(t="LOVE"), b=dict(t="CHOICE"), mid="FREEDOM", join=1.4)], F=[dict(k="grid", dur=.01)], tr="fade")
S("file", 4.8, "#3a2a1c", D=[dict(k="file", at=0, name="LUCIFER", facts=[dict(t="Full of wisdom", at=.8), dict(t="Perfect in beauty", at=1.4), dict(t="Wanted the throne", at=2.2, no=1)], stamp=dict(t="FALLEN", at=3.2), **sc("heaven-gate", f(LU, 50, 78)))], tr="tear")
S("portal", 3.8, "heaven-gate", [L(LU, 560, 1130, 900)], D=[dict(k="portal", at=0, z="back", x=1500, y=520, keys=[[.5, 330], [2.4, 2100]], **sc("war", f(FO, 78, 92, -4)))])
S("rain", 3.2, "#04120a", [], [dict(k="stack", text=" ", x=960, y=390, s=60, at=.4, lines=[dict(t="THE SECRET", s=200, c="o", at=.4, f="a"), dict(t="nobody told you", s=84, c="w", at=1.0)])], D=[dict(k="rain", at=0, z="back", words=["ISAIAH", "EZEKIEL", "PRIDE", "HELEL", "STAR"])], tr="flash")
S("arrows", 3.2, "war", [L("ch-eve-stand-01", 960, 1010, 560)], D=[dict(k="arrows", at=.3, x=960, y=700, **{"from": -90}, spread=170, n=8, gap=390, c="#ff4a3a")])
S("curtain", 4.0, "heaven-gate", [L(LU, 960, 1120, 900)], D=[dict(k="curtain", at=0, open=.6, close=3.0, z="front")], F=[dict(k="rays", x=960, y=420, op=.5)])
S("board", 4.2, "#241a3f", D=[dict(k="board", at=0, mid="?", parts=[dict(sc("heaven-gate", f(LU, 50, 90)), t="THE ANGEL", open=1.2), dict(sc("war", f(FO, 50, 96)), t="THE WAR", open=1.8), dict(sc("garden", f("ch-eve-stand-01", 50, 80)), t="THE LIE", open=2.4), dict(sc("golgotha", f("ch-jesus-cross-01", 50, 94)), t="THE ANSWER", open=3.0)])], tr="through")
S("reveal", 3.8, "#3a0d12", [], [dict(k="stack", text=" ", x=430, y=380, s=60, at=.3, lines=[dict(t="WHO TAUGHT HIM", s=72, c="w", at=.3), dict(t="PRIDE?", s=200, c="o", at=.8, f="a")])], D=[dict(k="reveal", at=0, img=a(LU), x=1360, y=1080, h=800, show=2.2, qy=50)], F=[dict(k="rays", x=1360, y=520, op=.25)], tr="iris")
json.dump(dict(video=dict(fps=30, scenes=R, logo="logo.png")), open(H / "build/reel3.json", "w")); print(len(R), "tools", round(sum(s["d"] for s in R), 1), "s")
