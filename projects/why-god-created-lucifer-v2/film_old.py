"""The whole film as shots. Times are words: "24:bite" = when David says "bite" in line 24; "24" = start of line 24; "24:bite+.3" works too.
Writes build/film.json for engine/src/flat. No captions at the bottom (owner)."""
import json, re, sys
from pathlib import Path
H = Path(__file__).parent; AR = json.loads((H / "build/art.json").read_text()); W = json.loads((H / "build/words.json").read_text(encoding="utf8")); LN = W["lines"]
N = {}
for k in sorted(AR): N[k[3:-3]] = k
N["foe-small"] = "ch-foe-small-03"
MISS = set(); LATE = []; nz = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
def T(a):
    if not isinstance(a, str): return None
    m = re.match(r"^(\d+)(?::([A-Za-z0-9']+))?([+-][\d.]+)?$", a); assert m, a
    l = LN[int(m[1])]; t = l["s"]
    if m[2]:
        w = nz(m[2]); q = next((x for x in l["words"] if nz(x[0]) == w), None) or next((x for x in l["words"] if nz(x[0]).startswith(w)), None); assert q, f"word {a!r} not in: {l['text']}"; t = q[1]
    return t + float(m[3] or 0)
def F(n, x, y, h, e="cut", at=0, **k):
    key = N.get(n)
    if not key: MISS.add(n); return None
    d = dict(img=f"art/{key}.png", ar=AR[key], x=x, y=y, h=h, enter=e, at=at)
    if n.startswith("foe"): d.update(cloth=1, idle="menace", shadow=False)
    if n.startswith("host"): d.update(idle="talk")
    d.update(k); return d
def K(t, x, y, s, at=0, **k): return dict(k="key", text=t, x=x, y=y, s=s, at=at, **k)
def RD(t, x, y, s, at=0, **k): return dict(k="red", text=t, x=x, y=y, s=s, at=at, **k)
def B(t, x, y, s, at=0, **k): return dict(k="box", text=t, x=x, y=y, s=s, at=at, rot=k.pop("rot", -2), **k)
def Q(t, x, y, s, at=0, **k): return dict(k="quiet", text=t, x=x, y=y, s=s, at=at, **k)
def BU(t, x, y, s, at=0, **k): return dict(k="bubble", text=t, x=x, y=y, s=s, at=at, **k)
def TAG(t, at=0): return dict(k="tag", text=t, x=0, y=0, s=30, at=at)
def GL(x, y, r, **k): return dict(k="glow", x=x, y=y, r=r, dur=k.pop("dur", .1), **k)
def DK(o=.6, **k): return dict(k="dark", op=o, dur=k.pop("dur", .1), **k)
def MO(n=30, c="#ffd98a", **k): return dict(k="motes", n=n, c=c, **k)
RAY = lambda x=960, y=420, o=.35, **k: dict(k="rays", x=x, y=y, op=o, **k)
STAR = dict(k="stars"); PAPER = "#e9e2d2"; NIGHT = "#0b0d1c"
def D(k, at=0, **q): return dict(k=k, at=at, **q)
def art(n): key = N.get(n); (key or MISS.add(n)); return f"art/{key}.png" if key else "logo.png"
def fig(n, x, h, b=0, flip=False): return dict(img=art(n), x=x, h=h, b=b, flip=flip)
bgf = lambda n: f"art/bg-{n}-01.jpg"
SH = []; AC = 0
CAMS = [dict(z=[1.02, 1.17]), dict(z=[1.18, 1.03]), dict(z=[1.11, 1.11], x=[70, -70], e="lin"), dict(z=[1.03, 1.17], y=[28, -34]), dict(z=[1.11, 1.11], x=[-70, 70], e="lin")]
def S(at, bg=None, L=(), X=(), fx=(), dev=(), cam=None, tr="cut", sfx=(), **k):
    d = dict(at=at, layers=[l for l in L if l], texts=list(X), fx=list(fx), dev=list(dev), cam=cam or CAMS[len(SH) % 5], trans=tr, sfx=list(sfx), **k)
    if bg: (d.update(bg=bgf(bg)) if not bg.startswith("#") else d.update(color=bg))
    SH.append(d)
SKY, LILAC, ROSE, MINT, PEACH = "#a9d3ee", "#cfc0ee", "#f3bcae", "#b9deb2", "#f7d2a4"
def V(at, ref, text, hl, end, L=(), sfx=("page_turn",), **k):
    """Bible page: every word lights up exactly when it is spoken. Every page has its own colour and its own picture (no two alike)."""
    S(at, k.pop("col", PAPER), L, tr=k.pop("tr", "slide"), sfx=sfx, cam=k.pop("cam", dict(z=[1.0, 1.12], x=[30, -58])), verse=dict(ref=ref.upper(), text=text, hl=hl, line=int(re.match(r"\d+", at)[0]), **k))
P7 = {1: "adam-eve-hide", 2: "cain-abel", 3: "basket-baby", 4: "joash-crown", 5: "haman-letter", 6: "baby-trough", 7: "jesus-cross"}
def CAL(at, open_=None, oat=0, done=0, zoom=None, zat=0, k=1.75, zd=1.0, L=(), X=(), tr="cut", sfx=(), **q):
    d = D("calendar", pics={n: art(P7[n]) for n in range(1, done + 1)}, done=list(range(1, done + 1)), open=[dict(n=open_, at=oat, img=art(P7[open_]))] if open_ else [], **q)
    if zoom: d["zoom"] = dict(n=zoom, at=zat, dur=zd, k=k)
    S(at, "#1d2550", L, X, [STAR, MO(26, "#fff")], [d], cam=dict(z=[1, 1.03]), tr=tr, sfx=sfx)

def GF(at, lvl, X=(), L=(), dev=(), bg="dining", x=960, y=960, s=1.4, fx=(), **k):
    g = {q: k.pop(q) for q in ("tear", "open", "label", "glow", "rattle") if q in k}
    S(at, bg, L, X, fx, [D("gift", lvl=lvl, x=x, y=y, s=s, **g), *dev], **k)
def SCORE(at, a, b, hit, who, X=(), **k):
    S(at, "dining", [F("mark-happy" if who == "mark" else "mark-think", 420, 1085, 640, flip=False), F("anna-happy" if who == "anna" else "anna-arms", 1500, 1085, 640)], X, [RAY(960, 330, .3)], [D("score", 0, x=960, y=290, s=1.15, a=a, b=b, hit=hit)], sfx=[f"stamp@{hit}", f"ding@{hit}+.15"] if a != b else ["pop"], shake=[hit] if a != b else [], **k)
RED, BLUE, GOLDC = "#8f1d24", "#1f4680", "#b9791c"
# ================================================================= kit helpers
def ST(x, y, *L, **k):
    """growing stack: each line (text, size, colour, time, extras)"""
    ls = [dict(t=l[0], s=l[1], c=l[2], at=l[3], **(l[4] if len(l) > 4 else {})) for l in L]; return dict(k="stack", text=" ", x=x, y=y, s=60, at=ls[0]["at"], lines=ls, **k)
def SL(*W, **k): ws = [dict(t=w[0], at=w[1], **(w[2] if len(w) > 2 else {})) for w in W]; return dict(k="slam", text=" ", s=60, at=ws[0]["at"], words=ws, **k)
def GI(t, x, y, s, at=0, **k): return dict(k="giant", text=t, x=x, y=y, s=s, at=at, behind=True, **k)
def HO(t, x, y, s, at=0, **k): return dict(k="hollow", text=t, x=x, y=y, s=s, at=at, **k)
def HA(t, x, y, s, at=0, **k): return dict(k="hand", text=t, x=x, y=y, s=s, at=at, **k)
def TYP(t, x, y, s, at=0, **k): return dict(k="type", text=t, x=x, y=y, s=s, at=at, **k)
def sc(bg, *figs, **k): return dict(bg=bgf(bg), figs=list(figs), **k)
# ================================================================= ACT 1
S("0", "heaven-gate", [F("hands-light", 960, 1130, 620, idle="float", shadow=False), F("clay-angel", 960, 900, 560, idle="none", shadow=False)], [ST(420, 170, ("THE MOST", 92, "w", "0:most"), ("beautiful", 150, "o", "0:beautiful", dict(it=1)), ("creature in heaven", 62, "w", "0:creature", dict(box=1)))], [GL(960, 620, 620), MO(60)], [D("lids", 0, open=[[0.15, 0.9, 0, .55], [1.0, 1.15, .55, .08], [1.2, 1.9, .08, 1.5]], z="top")], cam=dict(z=[1.0, 1.16], y=[10, -20]), bgBlur=1, sfx=["choir_swell", "swoosh_up@0:most", "sparkle@0:beautiful"])
S("1", "heaven-gate", [F("lucifer-glory", 960, 1420, 1120, "up", 0, cloth=.4)], [GI("PERFECT", 900, 200, 330, 0, c="w"), HO("THE END", 960, 900, 250, "1:how", fill="1:ends", c="r", c2="k")], [RAY(960, 420, .5), dict(k="grade", c="#7a1420", at="1:ends", dur=.8, op=.85)], [], cam=dict(z=[1.12, 1.0]), tr="through", sfx=["magic", "whoosh_soft@1:already", "boom_low@1:ends"])
STOPS = [dict(sc("garden", fig("adam-eve-hide", 50, 62), label="THE LIE"), x=300, y=760), dict(sc("field", fig("cain-alone", 40, 74), fig("abel-down", 66, 18), label="FIRST MURDER"), x=640, y=330), dict(sc("war", fig("soldiers-march", 50, 48), label="EVERY WAR"), x=980, y=780), dict(sc("palace-dark", fig("coffins", 50, 40, 12), label="EVERY COFFIN"), x=1320, y=330), dict(sc("golgotha", fig("jesus-cross", 50, 88), label="HIS OWN SON", c="#f0301f"), x=1650, y=740)]
S("2", NIGHT, [], [], [], [D("journey", 0, ground="#1c2148", stops=STOPS, fly=[["2:lie-.25", 0], ["2:first-.45", 1], ["3:every-.3", 2], ["3:coffin-.75", 3], ["3:and-.1", 4], ["3:on+.25", -1]])], cam=dict(z=[1, 1]), tr="iris", sfx=["whoosh_soft", "whip@2:lie-.2", "whip@2:first-.4", "whip@3:every-.25", "thud@3:coffin", "whip@3:and", "boom_low@3:cross"])
S("4", "#120a10", [F("clay-angel", 1380, 1050, 640, idle="none")], [SL(("STOP", "4:stop", dict(c="r")), ("IT ALL", "4:all", dict(c="w")), ("NOW", "4:now", dict(c="r")), x=560, y=500), TYP("just do nothing.", 200, 540, 92, "4:do", c="p", v=16)], [GL(1420, 640, 420)], [], tr="whip", shake=["4:stop"], sfx=["hit@4:stop", "stamp@4:all", "stamp@4:now", "typing@4:do"])
SH[-1]["texts"][0]["end"] = "4:do-.3"
S("5", "heaven-gate", [F("lucifer-glory", 1330, 1180, 1080, "up", "5:makes", cloth=.5)], [ST(560, 330, ("HE MAKES HIM", 104, "w", 0), ("ANYWAY", 210, "o", "5:anyway", dict(f="a", rot=-3)))], [RAY(1330, 420, .7), MO(80)], [], cam=dict(z=[1.0, 1.2]), tr="flash", shake=["5:anyway"], sfx=["choir_swell", "hit@5:anyway"])
S("6", RED, [F("lucifer-glory", 960, 1300, 1150, sil=True)], [SL(("WHY?", 0, dict(c="y", s=640)))], [RAY(960, 480, .35)], [], cam=dict(z=[1.0, 1.3]), shake=[0.05], sfx=["boom_low"])
S("7", None, [], [], [], [D("desk", 0, x=690, y=560, w=1060, rot=-5, notes=[dict(at="7:say-.3", x=1190, y=120, w=660, rot=5, s=84, lines=[dict(t="1. a mistake?", at="7:mistake-.2")]), dict(at="7:Some-.0" if False else "7:didn't-.75", x=1130, y=540, w=700, rot=-4, s=84, lines=[dict(t="2. he didn't", at="7:didn't-.1"), dict(t="    know?", at="7:know", c="r")])], z="top", **sc("heaven-gate", fig("clay-angel", 50, 62, 4), fig("hands-light", 50, 40, -6)))], cam=dict(z=[1, 1]), sfx=["glass", "paper_snap@7:say-.3", "typing@7:mistake", "paper_snap@7:didn't-.7", "stamp@7:know"], color="#4a2f1d")
S("8", "war", [F("foe-loom", 960, 1230, 1120, cloth=1.3)], [ST(400, 170, ("the worst", 84, "w", "8:worst"), ("ANSWER", 120, "r", "8:thing", dict(box=1, rot=-3))), HO("HE WANTED IT", 960, 900, 270, "8:That-.1", fill="8:wanted", c="r")], [dict(k="grade", c="#8a1c1c", at=0, dur=.3)], [], cam=dict(z=[1.0, 1.18], y=[0, 30]), tr="tear", sfx=["thunder", "riser@8:worst", "boom_low@8:wanted"])
S("9", "#f3efe6", [F("people", 420, 1190, 330, "up", "9:most")], [ST(960, 60, ("3 CLUES", 150, "o", "9:three")), HA("most people stop here", 520, 850, 62, "9:stop", c="r", rot=-5)], [dict(k="grid", dur=.01)], [D("medal", 0, x=430, y=520, r=200, label="CLUE 1", **sc("heaven-gate", fig("lucifer-glory", 50, 88))), D("medal", "9:three-.1", x=960, y=520, r=200, label="CLUE 2", mark="?", c="#58b7ff", color="#263c7c", figs=[]), D("medal", "9:three+.25", x=1490, y=520, r=200, label="CLUE 3", mark="?", c="#f0301f", color="#8f1d24", figs=[]), D("ring", "9:people", x=430, y=520, rx=250, ry=240)], cam=dict(z=[1.0, 1.11]), tr="whip", sfx=["pop", "pop@9:three-.1", "pop@9:three+.25", "typing@9:stop", "swoosh_up@9:first"])
SH[-1]["layers"] = []
S("10", None, [], [dict(ST(960, 60, ("ABOUT SATAN", 110, "w", "10:isn't", dict(strike="10:Satan+.2"))))], [], [D("cinema", 0, z="back", **sc("war", fig("foe-rage", 50, 92)))], cam=dict(z=[1.0, 1.08]), color="#1a1016", sfx=["wind_gust", "stamp@10:Satan+.2"])
S("11", "heaven-gate", [F("viewer", 960, 1200, 1010, "up", 0)], [GI("YOU", 960, 480, 900, "11:you", c="o")], [RAY(960, 420, .7), MO(70)], [], cam=dict(z=[1.0, 1.22]), tr="through", shake=["11:you"], sfx=["choir_swell", "boom_low@11:you"])

# ================================================================= ACT 2
def PI(t, x, y, s, at=0, **k): return dict(k="pixel", text=t, x=x, y=y, s=s, at=at, **k)
def WH(t, at=.2, s=66): return dict(k="whisper", text=t, at=at, s=s)
def BA(a, b, at, bt, x=960, y=640): return dict(k="banner", text=" ", x=x, y=y, at=at, lines=[dict(t=a, at=at, c="k", s=100), dict(t=b, at=bt, c="o", s=140)])
def TH(t, sub, at=.2): return dict(k="third", text=t, sub=sub, at=at)
GRID = dict(k="grid", dur=.01); LUC = "lucifer-glory"
S("12", "#3a0d12", [], [ST(470, 330, ("WHO WAS", 130, "w", "12:who"), ("HE?", 260, "o", "12:he", dict(f="a")))], [RAY(1360, 520, .25)], [D("reveal", 0, img=art(LUC), x=1360, y=1080, h=800, show="13:Lucifer", qy=50)], tr="iris", sfx=["boom_low", "sparkle@13:Lucifer"])
S("14", "library", [F("bible-open", 960, 1010, 470, "up", 0, idle="none")], [ST(960, 170, ("LUCIFER", 230, "w", "14:But", dict(f="a", strike="14:gone")))], [GL(960, 800, 420)], sfx=["page_turn", "page_turn@14:modern", "stamp@14:gone"])
S("15", "#efe4cc", [F(LUC, 1500, 1120, 640)], [dict(k="dict", text="Lu·ci·fer", say="[LOO-si-fer] name, Latin", meaning="light-bringer; the morning star", x=170, y=240, s=140, w=820, at=.05)], tr="tear", sfx=["paper_snap", "sparkle@15:means"])
S("16", "night-count", [F("prophet", 480, 1090, 860)], [HA("one line in Isaiah", 1330, 640, 96, "16:one", c="w")], [], sfx=["typing@16:one"])
V("17", "Isaiah 14:12", "How you have fallen from heaven, morning star, son of the dawn!", [1, 5], 0, [F("lucifer-fall", 1600, 1010, 620, "drop", "17:fallen")], col=LILAC, tr="tear", x=760, y=470, cols=26, s=64)
S("18", "temple", [F("host-explain", 1430, 1100, 880)], [GI("HONEST", 660, 420, 270, 0, c="w")], [], cam=dict(z=[1, 1.15]), tr="whip", sfx=["pop@18:honest"])
S("19", "babylon", [F("king-babylon", 1230, 1090, 900, "right", 0)], [TH("KING OF BABYLON", "Isaiah chapter 14", "19:king")], [], sfx=["stone_roll", "thud@19:Babylon"])
S("20", "tyre", [F("king-tyre", 960, 1090, 900, "up", 0)], [BA("AND ANOTHER ONE", "KING OF TYRE", "20:another", "20:king", y=690)], [], tr="slide", sfx=["whip@20:another", "stamp@20:Tyre"])
S("21", "#050509", [], [WH("listen...", "21:listen-.3")], sfx=["heartbeat"])
S("22", "garden", [F("king-tyre", 1420, 1090, 860)], [ST(620, 170, ("You were in", 86, "w", 0, dict(it=1)), ("EDEN", 270, "o", "22:Eden", dict(f="a")), ("the garden of God", 70, "w", "22:garden")), TAG("EZEKIEL 28:13")], [RAY(900, 300, .3)], tr="iris", sfx=["choir_swell", "sparkle@22:Eden"])
V("23", "Ezekiel 28:14", "You were the anointed cherub who covers.", [3, 4], 0, [F(LUC, 1540, 1130, 700, "up", "23:cherub-.2")], col=SKY, x=700, y=470, cols=22, s=72)
S("24", "herod", [F("king-tyre", 960, 1130, 760)], [HO("A KING?", 960, 150, 230, 0, fill="24:ordinary", c="r")], [], [D("qs", "24:sound", n=7)], sfx=["pop@24:sound", "boing@24:ordinary"])
S("25", RED, [F(LUC, 960, 1210, 1180, "fade", "25:someone-.2", sil=True), F("king-babylon", 560, 1100, 640), F("king-tyre", 1370, 1100, 640)], [ST(960, 40, ("SOMEONE ELSE", 130, "o", "25:someone", dict(f="a")))], [RAY(960, 480, .4)], cam=dict(z=[1.0, 1.1]), tr="fade", sfx=["wind_gust", "boom_low@25:someone"])
S("26", "#f3efe6", [], [HA("not everyone agrees", 960, 130, 88, "26:Not", c="r", rot=-2)], [GRID], [D("scale", 0, x=960, y=370, left=[dict(t="NO", at="26:Not", w=1.2)], right=[dict(t="YES", at="26:everyone", w=1.3)])], tr="slide", sfx=["thud@26:Not", "thud@26:everyone"])
S("26:But", "#3a2a1c", [], [], [], [D("file", 0, name="LUCIFER", facts=[dict(t="Full of wisdom", at="27:full"), dict(t="Perfect in beauty", at="27:perfect"), dict(t="Covered in jewels", at="27:covered")], stamp=dict(t="HIS FILE", at="27:stones"), **sc("heaven-gate", fig(LUC, 50, 78)))], tr="tear", sfx=["paper_snap", "typing@27:full", "typing@27:perfect", "typing@27:covered", "stamp@27:stones"])
S("28", "#120a10", [F(LUC, 960, 1180, 1000, sil=True)], [dict(k="chapter", text="CLUE", num="1", at="28:first-.75")], [GL(960, 520, 700)], cam=dict(z=[1, 1.14]), tr="black", sfx=["riser", "boom_low@28:first"])
# ================================================================= ACT 3
V("29", "Ezekiel 28:15", "You were perfect in your ways from the day that you were created, until unrighteousness was found in you.", [13, 13], 0, [F(LUC, 1500, 1130, 660)], x=670, y=470, cols=27, s=60)
S("30", NIGHT, [], [HA("one small word", 960, 240, 90, "30:one", c="p", rot=-2), PI("UNTIL", 960, 560, 400, 0, clear="31")], [STAR], cam=dict(z=[1, 1.2]), shake=["31"], sfx=["magic", "hit@31"])
S("32", "war", [F("foe-rage", 960, 1130, 940)], [], [], [D("x", "32:didn't", x=960, y=560, s=8)], tr="flash", sfx=["thunder", "stamp@32:didn't"])
S("33", "heaven-gate", [F(LUC, 620, 1130, 920, kf=[dict(t="33:devil-.2", op=0)])], [GI("PERFECT", 960, 300, 380, "33:perfect", c="w", end="33:And")], [RAY(620, 400, .5)], [D("portal", "33:angel", z="back", x=1450, y=520, keys=[["33:And", 300], ["33:became", 2200]], **sc("war", fig("foe-loom", 66, 96, -4)))], sfx=["choir_swell", "whoosh_soft@33:And", "thunder@33:devil"])
S("34", "heaven", [F("lucifer-walk", 760, 1160, 800, kf=[dict(t="34:turned", x=1240)])], [HO("DARKNESS", 960, 210, 300, "34:darkness-.4", fill="34:turned", c="k", c2="w")], [GL(260, 480, 560), dict(k="grade", c="#20255a", at="34:darkness", dur=1.2)], cam=dict(z=[1.05, 1.05]), sfx=["sparkle", "wind_gust@34:darkness"])
S("35", "#1b2350", [], [SL(("WHAT", "35:what", dict(c="w")), ("TURNED", "35:turned", dict(c="o")), ("HIM?", "35:him", dict(c="r")))], [], cam=dict(z=[1, 1.1]), sfx=["hit", "stamp@35:turned", "boom_low@35:him"])
S("36", "heaven", [F("heel-serpent", 1400, 1000, 420, "right", "36:snake-.2", idle="none")], [], [], [D("boxes", 0, x=240, y=280, s=100, items=[dict(t="TEMPTED?", at="36:Nobody", tick="36:tempted", no=1), dict(t="A SNAKE?", at="36:There", tick="36:snake+.3", no=1)])], tr="fade", sfx=["click@36:tempted", "click@36:snake+.3"])
S("37", "palace-dark", [F("lucifer-mirror", 1050, 1130, 960, "up", 0)], [GI("ME", 960, 480, 900, "37:himself", c="y")], [RAY(1050, 460, .4)], cam=dict(z=[1, 1.25]), tr="through", sfx=["glass", "boom_low@37:himself"])
S("38", "heaven-gate", [F("lucifer-mirror", 1230, 1120, 900)], [ST(700, 90, ("PRIDE", 180, "r", "38:heart", dict(f="a"))), TAG("EZEKIEL 28:17")], [dict(k="grade", c="#a03028", at="38:lifted", dur=1.2, op=.55)], [D("meter", 0, x=330, y=560, w=210, h=760, bad=1, keys=[["38:heart", .3], ["38:lifted", .65], ["38:beauty-.3", 1.0]], **{"from": .08})], tr="whip", sfx=["riser", "ding@38:beauty"])
S("39", PAPER, [F("foe-think", 1500, 1090, 700, sil=True)], [TYP("one quiet thought...", 160, 430, 100, "39:started", v=15)], tr="fade", sfx=["typing"])
V("40", "Isaiah 14:13", "I will ascend into heaven! I will exalt my throne above the stars of God!", [5, 14], 0, [F("lucifer-walk", 1590, 1110, 640)], col=ROSE, tr="whip", x=760, y=470, cols=26, s=62)
S("41", "#8f1d24", [F(LUC, 1420, 1150, 900)], [ST(500, 90, *[("I WILL", 150 + 18 * i, "w" if i < 4 else "y", f"41:five+{.22 * i:.2f}", dict(f="a", rot=(-3, 2, -2, 3, -4)[i])) for i in range(5)])], [], sfx=["stamp", *[f"thud@41:five+{.22 * i:.2f}" for i in range(1, 5)]])
S("42", "heaven-gate", [F("lucifer-walk", 1330, 1100, 800, kf=[dict(t="42:thank", x=1700)])], [HA("Thank you", 640, 430, 190, "42:thank-.2", c="p", rot=-6)], [dict(k="grade", c="#4a5480", at=0, dur=.3)], [D("ring", "42:thank+.4", x=640, y=560, rx=420, ry=60, under=1)], sfx=["wind_gust", "typing@42:thank"])
S("43", "#08070f", [F("foe-back", 960, 1160, 960)], [], [], [D("laser", 0, z="back")], cam=dict(z=[1, 1.2]), tr="black", sfx=["riser"])
S("44", "war", [F(LUC, 1500, 1130, 780)], [dict(k="rank", label="I WILL BE LIKE THE", text="MOST HIGH", x=560, y=430, s=145, at=0, clear="44:most"), TAG("ISAIAH 14:14")], [RAY(1410, 420, .4)], shake=["44:most"], tr="flash", sfx=["thunder", "hit@44:most"])
S("45", NIGHT, [F(LUC, 480, 1150, 780, "up", 0), F("foe-loom", 1440, 1150, 820, "up", "45:himself-.3")], [HO("GOD: GOOD", 480, 140, 190, 0, fill="45:good", c="o", c2="k"), HO("HE: EVIL", 1440, 140, 190, "45:himself", fill="45:evil", c="r")], panels=[dict(x0=0, x1=960, bg=bgf("heaven-gate")), dict(x0=960, x1=1920, bg=bgf("war"), up=1)], sfx=["ding", "sparkle@45:good", "thunder@45:evil"])
S("46", None, [], [], [], [D("desk", 0, x=720, y=560, w=1080, rot=-4, notes=[dict(at="46:Case-.3", x=1150, y=330, w=640, rot=7, s=104, lines=[dict(t="CASE", at="46:Case", c="r"), dict(t="CLOSED", at="46:closed", c="r")])], z="top", **sc("heaven-gate", fig(LUC, 50, 86)))], cam=dict(z=[1, 1]), color="#4a2f1d", sfx=["glass", "paper_snap@46:Case-.3", "stamp@46:closed"])
S("47", "street", [F("viewer-doubt", 1300, 1110, 940, "up", 0)], [ST(560, 300, ("SATISFIED?", 130, "w", "47:satisfied", dict(strike="47:And"))), HA("good. you shouldn't be", 570, 620, 78, "47:And", c="k")], [], sfx=["boing", "stamp@47:And"])
# ================================================================= ACT 4
S("48", "#f3efe6", [], [GI("ANSWER", 960, 520, 420, 0, c="k")], [GRID], [D("crack", "48:hole")], tr="fade", shake=["48:hole"], sfx=["stone_roll@48:hole"])
S("49", "#050509", [], [SL(("GOD", "49:God", dict(c="w")), ("KNEW", "49:knew", dict(c="y")))], [], cam=dict(z=[1, 1.1]), sfx=["boom_low@49:knew"])
V("50", "Isaiah 46:10", "I declare the end from the beginning.", [1, 6], 0, [F("hands-light", 960, 1130, 470, "up", 0, idle="float", shadow=False)], col=SKY, tr="fade", y=330, cols=22, s=84)
S("51", "#000000", [], [], [], [D("three", 0, panels=[dict(sc("palace-dark", fig("lucifer-mirror", 50, 84)), t="THE PRIDE", at="51:pride-.7"), dict(sc("war", fig("soldiers-march", 50, 50)), t="THE WAR", at="51:war-.6"), dict(sc("garden", fig("foe-point", 30, 74), fig("eve-stand", 74, 58)), t="THE LIE", at="51:first-.5")])], cam=dict(z=[1, 1]), tr="whip", sfx=["whoosh_soft", "thud@51:pride-.6", "thud@51:war-.5", "thud@51:first-.4"])
SH[-1]["texts"] = [HA("nothing surprised him", 960, 120, 84, 0, c="w", rot=-2, end="51:pride-.4")]
S("52", "desert-road", [F("bridge", 1080, 960, 620, idle="none", kf=[dict(t="52:fall", rot=5, y=1080)]), F("viewer", 330, 1090, 640)], [ST(1080, 90, ("I BUILT IT", 100, "w", "52:build"), ("MY FAULT?", 170, "r", "52:blame", dict(f="a", rot=-3)))], [], shake=["52:fall"], sfx=["stone_roll@52:build", "thunder@52:fall", "stamp@52:blame"])
S("53", "library", [F("host-stop", 1240, 1100, 900, "right", 0)], [dict(k="sign", text="SERIOUSLY", x=560, y=440, s=110, at="53:let's")], [], sfx=["thud"])
S("54", "#f3efe6", [], [HA("not the same", 960, 950, 100, "54:isn't", c="r", rot=-3)], [GRID], [D("venn", 0, a=dict(t="KNOWING"), b=dict(t="CAUSING"), mid="", join=99)], tr="slide", sfx=["pop@54:Knowing", "typing@54:isn't"])
S("55", None, [], [], [], [D("cinema", 0, z="back", **sc("garden", fig("foe-point", 32, 80), fig("eve-stand", 72, 60)))], cam=dict(z=[1.0, 1.08]), color="#1a1016", sfx=["click", "curtain_whoosh"])
SH[-1]["texts"] = [dict(k="neon", text="2nd TIME", x=960, y=900, s=110, at="55:second")]
S("56", "#5b2f1c", [], [], [], [D("pile", 0, z="top", photos=[dict(sc("garden", fig("foe-point", 50, 82)), at=0, title="WHO WILL LIE"), dict(sc("field", fig("abel-down", 50, 30, 34)), at="56:die-.8", title="WHO WILL DIE", c="r"), dict(sc("street", fig("viewer-doubt", 50, 84)), at="56:But", title="NOT YOUR FAULT")])], tr="through", sfx=["paper_snap", "paper_snap@56:die-.7", "paper_snap@56:But"])
S("57", "heaven-gate", [F("hands-light", 1250, 1130, 620, idle="float", shadow=False), F("clay-angel", 1250, 900, 560, idle="none", shadow=False)], [ST(490, 260, ("ONLY WATCHING?", 88, "w", "57:only", dict(strike="57:He")), ("HE MADE", 150, "o", "57:made", dict(f="a")), ("the one who lied", 74, "w", "57:one"))], [RAY(1250, 420, .5)], sfx=["ding", "stamp@57:He", "boom_low@57:made"])
S("58", "#263c7c", [F("host-think", 1300, 1100, 900)], [HA("it helps...", 740, 300, 100, "58:helps", c="w"), HA("not enough", 760, 480, 120, "58:isn't", c="y")], [], [D("meter", 0, x=300, y=540, w=200, h=760, keys=[["58:helps", .6]], **{"from": .05})], sfx=["riser", "boing@58:enough"])
S("59", "idol-temple", [], [HA("most people won't say it", 960, 180, 92, "59:most", c="w", rot=-3)], [DK(.5)], [D("lock", 0, x=960, y=620, s=1.35, rattle="59:something", open="59:tell")], tr="fade", sfx=["wind_gust", "click@59:something", "magic@59:tell"])
S("60", "#4a2f1d", [], [], [], [D("pen", 0, x=900, y=240, w=1180, s=92, img=art("pen-hand"), hand=640, lines=[dict(t='"This is why', at="60:This"), dict(t='I made him."', at="60:why+.4")])], tr="tear", sfx=["page_turn", "typing@60:This"])
SH[-1]["texts"] = [dict(k="slam", text=" ", s=60, at="60:him", x=520, y=870, words=[dict(t="NOT IN THE BIBLE", at="60:him", c="r", s=130, rot=-4)])]
S("61", "field", [F("job", 560, 1050, 620, "up", 0)], [ST(1330, 200, ("JOB", 210, "o", "61:Job", dict(f="a")), ("lost almost everything", 66, "w", "61:lost"), ("NEVER TOLD", 130, "r", "61:never", dict(box=1, rot=-3)))], [dict(k="grade", c="#55608a", at=0, dur=.2)], sfx=["wind_gust", "thunder@61:lost", "stamp@61:never"])
S("62", "library", [F("host-explain", 1420, 1100, 860)], [], [], [D("boxes", 0, x=170, y=300, s=80, items=[dict(t="CLEAR? WE SHOW IT", at="62:clear", tick="62:show"), dict(t="NOT CLEAR?", at="62:When", tick="62:isn't", no=1), dict(t="WE SAY SO", at="62:say", tick="62:say+.3")])], tr="slide", sfx=["pop@62:clear", "click@62:show", "click@62:isn't", "ding@62:say+.3"])
S("63", "sheepfield", [F("viewer", 420, 1090, 860)], [HA("now it gets harder", 1220, 830, 90, "63:now", c="y")], [RAY(1230, 480, .5)], [D("btn", "63:looking", kind="sub", x=1230, y=480, s=1.25, hit="63:subscribe")], sfx=["pop@63:looking", "click@63:subscribe", "ding@63:subscribe+.1"])
S("64", "#120a10", [F("door-closed", 960, 1130, 1000, sil=True, idle="none")], [dict(k="chapter", text="CLUE", num="2", at="64:second-.75", c="b")], [GL(960, 520, 700)], cam=dict(z=[1, 1.14]), tr="black", sfx=["riser", "boom_low@64:second"])
S("65", "heaven-gate", [F("door-closed", 1420, 1010, 880, idle="none", shadow=False)], [GI("A DOOR", 690, 480, 260, "65:door", c="w")], [RAY(1420, 460, .6), MO(60)], cam=dict(z=[1, 1.2]), tr="through", sfx=["choir_swell", "door_creak@65:door"])
# ================================================================= ACT 5
S("66", "#33415f", [F("robot-angel", 1280, 1090, 880, "drop", 0)], [ST(540, 330, ("AN ANGEL WHO", 90, "w", "66:angel"), ("CAN'T LEAVE", 170, "r", "66:can't", dict(f="a")))], [], [D("chain", 0) if False else D("spot", 0, x=1280, y=600, r=620)], tr="whip", sfx=["stone_roll", "stamp@66:can't"])
S("67", "temple", [F("robot-angel", 960, 1090, 860)], [BA("HE SINGS", "BECAUSE HE HAS TO", "67:sings", "67:because", y=640)], [], sfx=["choir_swell", "whip@67:because"])
S("68", "#6a4a1d", [F("robot-angel", 520, 1060, 820, pivot="50% 100%", kf=[dict(t="68:bows", rot=26)])], [ST(1340, 330, ("he bows", 100, "w", "68:bows", dict(it=1)), ("HAS TO", 200, "y", "68:has", dict(f="a")))], [], sfx=["door_creak@68:bows", "stamp@68:has"])
S("69", "bedroom", [F("robot-angel", 520, 1090, 840)], [BU("I love you.", 1230, 330, 120, "69:I"), HA("built to say it", 1240, 700, 100, "69:built", c="y")], [], sfx=["pop@69:I", "typing@69:built"])
S("70", "#7a1836", [], [SL(("IS THAT", "70", dict(c="w")), ("LOVE?", "70:love", dict(c="y", s=520)))], [], cam=dict(z=[1, 1.1]), sfx=["heartbeat"])
S("71", "colonial-room", [F("doll", 640, 1000, 640, "drop", 0, idle="none")], [dict(k="sign", text="FOR SALE", x=1380, y=430, s=110, at="71:buy"), BU("I love you!", 760, 190, 88, "71:I")], [], sfx=["coin@71:buy", "boing@71:I"])
S("72", "#1f4680", [F("doll", 1290, 1080, 960, idle="none")], [HA("it never says no", 460, 480, 92, "72:never", c="w", rot=-3)], [], [D("ring", "72:button", x=1300, y=750, rx=130, ry=120)], cam=dict(z=[1, 1.15]), tr="iris", sfx=["click@72:Press", "ding@72:button", "boing@72:no"])
S("73", "bedroom", [F("viewer-sad", 620, 1040, 620), F("doll", 1330, 1030, 480, idle="none")], [HO("LOVED?", 960, 220, 280, 0, fill="73:loved", c="r")], [dict(k="grade", c="#3c4a86", at=0, dur=.3)], tr="fade", sfx=["wind_gust"])
S("74", "heaven", [F("door-closed", 960, 1040, 700, idle="none", shadow=False, kf=[dict(t="74:opens-.1", op=0)]), F("door-open", 960, 1040, 700, "fade", "74:opens-.2", idle="none", shadow=False)], [ST(270, 330, ("LOVE", 210, "o", "74:Love", dict(f="a")), ("needs a door", 74, "w", "74:door")), HA("both ways", 1650, 560, 90, "74:both", c="k")], [RAY(960, 460, .5)], sfx=["ding@74:Love", "door_creak@74:opens", "whoosh_soft@74:both"])
S("75", "garden", [F("eve-stand", 620, 1080, 640), F("fruit-hand", 1330, 700, 420, idle="float", shadow=False)], [TH("THE TREE", "Genesis chapters 2 and 3", "75:tree")], [GL(1360, 500, 420)], tr="iris", sfx=["sparkle@75:tree"])
S("76", None, [F("moses-lead", 960, 1090, 820)], [], [], [D("crowd", 0, z="back", n=70, imgs=[art("people"), art("slaves"), art("shepherds")], y=470, h=230, dur=1.6)], color="#b9791c", tr="whip", sfx=["crowd_shout", "thud@76:nation"])
SH[-1]["texts"] = [GI("A WHOLE NATION", 960, 250, 190, "76:whole", c="w")]
V("77", "Deuteronomy 30:19", "I have set before you life and death, the blessing and the curse. Therefore choose life.", [13, 15], 0, [F("moses-lead", 1470, 1100, 560, "right", 0)], col=MINT, x=650, y=440, cols=24, s=64)
S("78", "temple", [], [], [], [D("lock", 0, x=960, y=630, s=1.4, open="78:door")], cam=dict(z=[1, 1.1]), sfx=["click@78:lock", "magic@78:door"])
SH[-1]["texts"] = [HA("God doesn't lock it", 960, 130, 120, "78:God", c="k", rot=-2)]
S("78:He", NIGHT, [F("viewer", 960, 1100, 760)], [dict(k="sign", text="LIFE", x=420, y=420, s=150, at="78:what"), dict(k="sign", text="DEATH", x=1500, y=420, s=150, at="78:side"), HA("choose life", 960, 200, 140, "78:choose", c="y")], panels=[dict(x0=0, x1=960, bg=bgf("garden")), dict(x0=960, x1=1920, bg=bgf("war"))], sfx=["sparkle@78:what", "thunder@78:side", "ding@78:choose"])
S("79", "#f3efe6", [], [], [GRID], [D("scale", 0, x=960, y=330, left=[dict(t="NO REBEL", at="80:rebel", w=1), dict(t="NO WAR", at="80:war", w=1), dict(t="NO TEARS", at="80:tears", w=1)], right=[])], tr="slide", sfx=["thud@80:rebel", "thud@80:war", "thud@80:tears"])
S("81", "#050509", [F("robot-angel", 960, 1130, 700, sil=True)], [SL(("NO LOVE", "81:no", dict(c="r", s=430)))], [], tr="cut", shake=["81:love"], sfx=["boom_low@81:no"])
S("82", "sheepfield", [F("door-open", 960, 1050, 740, idle="none"), F("people", 460, 1080, 420, "fade", "82:everything"), F("foe-small", 1480, 1080, 420, "fade", "82:walk")], [ST(860, 40, ("EVERYTHING CAN WALK IN", 92, "w", "82:everything"))], [GL(960, 600, 420)], cam=dict(z=[1, 1.1]), tr="fade", sfx=["door_creak", "crowd_shout@82:everything", "thunder@82:walk"])
S("83", "#120f22", [], [dict(k="neon", text="LOVE IS POSSIBLE", x=960, y=500, s=170, at=0)], [STAR], cam=dict(z=[1, 1.1]), sfx=["choir_swell", "ding@83:love"])
S("84", "street", [F("viewer-doubt", 620, 1110, 900)], [BU("Fine. But why...", 1300, 260, 92, "84:Fine")], [], sfx=["pop@84:Fine"])
S("84:But", "heaven", [F("lucifer-fall", 1180, 760, 640, idle="float", shadow=False, kf=[dict(t="84:away", y=760), dict(t="84:fell", y=1700, rot=20)])], [ST(480, 330, ("THROW HIM", 120, "w", "84:throw"), ("AWAY!", 230, "r", "84:away", dict(f="a", rot=-4)))], [dict(k="grade", c="#a0502a", at=0, dur=.4, op=.5)], [D("arrows", "84:throw", x=1180, y=560, spread=170, n=7, gap=430, c="#ff4a3a", **{"from": -90})], tr="tear", sfx=["wind_gust", "whip@84:throw", "whoosh_soft@84:away"])
# ================================================================= ACT 6
S("85", "sheepfield", [F("jesus-teach", 560, 1090, 880, kf=[dict(t="85:about-.15", op=1), dict(t="85:about+.15", op=0)])], [TH("A STORY", "told by Jesus", "85:story")], [], [D("portal", "85:told", z="back", x=1430, y=500, keys=[["85:told", 320], ["85:about-.1", 2200]], **sc("wheat", fig("farmer", 62, 84)))], tr="fade", sfx=["magic@85:story", "whoosh_soft@85:farmer"])
S("86", "wheat", [F("farmer", 1330, 1090, 880)], [TH("GOOD WHEAT", "Matthew chapter 13", "86:good")], [], sfx=["sparkle@86:good"])
S("86:And", "wheat", [F("foe-sow", 700, 1090, 800, kf=[dict(t="86:plants", x=700), dict(t="86:field", x=1180)])], [HO("AT NIGHT", 960, 210, 300, 0, fill="86:enemy", c="r")], [dict(k="grade", c="#1c2560", at=0, dur=.2, op=.85)], [D("spot", 0, x=960, y=700, r=900)], tr="flash", sfx=["thunder", "wind_gust@86:enemy"])
S("87", "wheat", [F("servants-angry", 700, 1090, 760, "left", 0)], [BU("Pull them out!", 1350, 280, 110, "87:pull"), ], [], shake=["87:pull"], tr="whip", sfx=["crowd_shout", "stamp@87:pull"])
S("88", "#b9791c", [F("farmer", 1350, 1110, 940)], [SL(("NO.", "88:no", dict(c="w", s=640)), x=620, y=540)], [], shake=["88:no"], sfx=["hit@88:no"])
V("89", "Matthew 13:29", "No, lest perhaps while you gather up the darnel weeds, you root up the wheat with them.", [10, 16], 0, [F("wheat-weeds", 1500, 1080, 860, idle="none")], col=PEACH, tr="tear", x=660, y=470, cols=25, s=64)
S("90", "#5b3a22", [F("wheat-weeds", 960, 1050, 960, "up", 0, idle="none")], [HA("tangled", 1540, 660, 120, "90:tangled", c="y")], [], [D("ring", "90:roots", x=960, y=850, rx=330, ry=170)], cam=dict(z=[1, 1.18]), tr="through", sfx=["stone_roll", "typing@90:tangled"])
S("91", "#0b0d1c", [F("viewer", 960, 1100, 640, kf=[dict(t="92:minute", op=.08)])], [dict(k="neon", text="12:00", x=960, y=250, s=230, at="92:If", end="92:one"), dict(k="neon", text="12:01", x=960, y=250, s=230, at="92:one"), ST(960, 440, ("WHERE WOULD YOU BE?", 90, "y", "92:where"))], [STAR], cam=dict(z=[1, 1.12]), tr="black", sfx=["heartbeat", "tick@92:midnight", "tick@92:tonight", "boom_low@92:one"])
SH[-1]["texts"].insert(0, WH("think about this...", 0)); SH[-1]["texts"][0]["end"] = "92:If-.05"
S("93", "upper-room", [F("peter", 1290, 1100, 900, "right", 0)], [TH("PETER", "the apostle, 2 Peter chapter 3", "94:Peter")], [], sfx=["ding@94:Peter"])
V("94:not", "2 Peter 3:9", "not wishing that any should perish, but that all should come to repentance.", [6, 12], 0, [F("peter", 1500, 1110, 780, "right", 0)], col=LILAC, x=660, y=470, cols=24, s=66)
S("95", "garden", [F("viewer-walk", 460, 1090, 860)], [HA("he was patient with me", 1200, 850, 80, "95:patient", c="k", rot=-2)], [RAY(1230, 460, .5)], [D("btn", "95:glad", kind="like", x=1230, y=460, s=1.35, hit="95:like")], tr="slide", sfx=["pop@95:glad", "click@95:like", "ding@95:like+.1"])
S("96", "temple", [F("host-stop", 1430, 1100, 860)], [ST(620, 280, ("PATIENCE", 160, "o", "96:patience", dict(f="a")), ("is not", 80, "w", "96:with", dict(it=1)), ("WEAKNESS", 160, "r", "96:weakness", dict(f="a")))], [], sfx=["ding@96:patience", "thud@96:weakness"])
S("97", "palace-dark", [F("foe-loom", 1300, 1200, 1080)], [ST(520, 340, ("OPPOSITE", 150, "w", "97:opposite", dict(f="a", strike="97:God")), ("OF GOD", 150, "w", "97:God-.1", dict(f="a", strike="97:God+.3")))], [], tr="fade", sfx=["thunder", "stamp@97:God+.2"])
S("97:He's", "#3a3f55", [F("foe-leash", 1060, 1090, 620, idle="none")], [BA("ONLY A CREATURE", "ON A LEASH", "97:creature", "97:leash-.1", y=110)], [], shake=["97:leash"], sfx=["stone_roll", "stamp@97:leash"])
S("98", "field", [F("foe-rage", 1510, 1100, 820), F("job", 500, 1050, 560)], [dict(k="sign", text="ASK FIRST", x=980, y=420, s=100, at="98:permission-.3")], [dict(k="grade", c="#6a5a86", at=0, dur=.2, op=.5)], [D("ring", "98:one", x=500, y=790, rx=330, ry=320, c="y")], sfx=["wind_gust", "whoosh_soft@98:touch", "stamp@98:permission-.2"])
S("99", "library", [F("bible-open", 960, 1000, 640, "up", 0, idle="none")], [TYP("the last page", 560, 170, 120, "99:last", c="k", v=18)], [GL(960, 720, 520)], sfx=["page_turn", "typing@99:last"])
V("100", "Romans 16:20", "And the God of peace will quickly crush Satan under your feet.", [7, 11], 0, [F("heel-serpent", 1560, 1010, 480, "drop", "100:crush-.2", idle="none")], x=720, y=470, cols=24, s=66)
S("101", "#f3efe6", [], [], [GRID], [D("medal", 0, x=430, y=500, r=210, label="CLUE 1", **sc("heaven-gate", fig(LUC, 50, 88))), D("medal", "101:two-.2", x=960, y=500, r=210, label="LOVE'S DOOR", c="#58b7ff", **sc("heaven", fig("door-open", 50, 88))), D("medal", "101:patient", x=1490, y=500, r=210, label="CLUE 3", mark="?", c="#f0301f", color="#8f1d24", figs=[])], cam=dict(z=[1.0, 1.11]), tr="whip", sfx=["pop", "pop@101:two-.2", "pop@101:patient"])
SH[-1]["texts"] = [HA("something is missing", 1480, 850, 62, "102:something", c="r", rot=-4)]
S("103", "war", [F("soldiers-march", 1330, 1090, 420), F("foe-point", 480, 1100, 860)], [HO("HE KNEW", 1200, 280, 260, 0, fill="103:knew", c="y") if False else GI("NOT ONLY THIS", 960, 260, 230, "103:only", c="w")], [], sfx=["thunder"])
S("104", "#2a0d12", [F("cross", 1600, 1060, 860, "fade", "104:who", idle="none", sil=True), F("bill", 480, 1060, 980, "drop", 0, idle="none")], [ST(1040, 200, ("THE COST", 130, "w", "104:cost"), ("WHO PAYS?", 170, "y", "104:who", dict(f="a")))], [RAY(1420, 480, .35)], tr="black", sfx=["coin@104:cost", "boom_low@104:pay"])
# ================================================================= ACT 7
S("105", "#f3efe6", [], [HA("before the first star", 960, 170, 96, "105:Before", c="r", rot=-2)], [GRID], [D("timeline", 0, y=780, h=190, ih=420, go=[[0, 4], ["105:very", 2], ["105:Before", 0]], parts=[dict(t="?", c="#4a3b8f", w=1), dict(t="EDEN", c="#efc12f", w=1, img=art("eve-stand")), dict(t="ISRAEL", c="#4fae5a", w=1.4, img=art("moses-lead")), dict(t="CROSS", c="#3f8fd6", w=1, img=art("jesus-cross")), dict(t="TODAY", c="#e2574c", w=1, img=art("viewer"))])], tr="fade", sfx=["swoosh_up", "whip@105:very", "boom_low@105:Before"])
S("106", "colonial-room", [F("bill", 1540, 1100, 980, "drop", 0, idle="none")], [GI("THE BILL", 640, 430, 330, "106:bill", c="r")], [], sfx=["paper_snap", "coin@106:bill"])
S("107", "#4a2f1d", [F("bill", 380, 1150, 1100, idle="none"), F("mothers-cry", 1560, 1080, 470, "fade", 0)], [], [], [D("boxes", 0, x=680, y=200, s=94, items=[dict(t="EVERY TEAR", at="107:tear"), dict(t="EVERY COFFIN", at="107:coffin"), dict(t="EVERY HURT CHILD", at="107:child")])], cam=dict(z=[1, 1.1]), tr="slide", sfx=["click@107:tear", "click@107:coffin", "click@107:child", "heartbeat@107:hurt"])
S("108", "street", [F("viewer-sad", 1300, 1060, 660), F("bill", 560, 1080, 900, idle="none", kf=[dict(t="108:doesn't", x=560), dict(t="108:hand", x=-500, rot=-20)])], [HO("NOT YOU", 960, 220, 290, 0, fill="108:you", c="o")], [], sfx=["whip@108:hand", "sparkle@108:you"])
S("109", "upper-room", [F("peter", 560, 1100, 880)], [HA("Peter, about Jesus", 1370, 330, 96, "109:Peter", c="k")], [GL(560, 480, 480)], sfx=["typing"])
V("110", "1 Peter 1:20", "Who was foreknown indeed before the foundation of the world.", [4, 9], 0, [F("cross", 1500, 1060, 840, idle="none")], col=SKY, tr="whip", x=660, y=470, cols=22, s=74)
S("111", "#050509", [], [WH("read that slowly", 0)], sfx=["heartbeat"])
S("112", NIGHT, [F("cross", 960, 1010, 760, "fade", "112:already", idle="none", shadow=False)], [PI("THE CROSS", 960, 210, 210, 0, clear="112:cross")], [STAR, GL(960, 560, 620)], cam=dict(z=[1, 1.15]), tr="fade", sfx=["choir_swell", "magic@112:cross"])
S("113", None, [], [ST(960, 60, ('"I\'ll just watch"', 110, "w", "113:Let", dict(strike="113:watch")))], [], [D("cinema", 0, z="back", **sc("war", fig("mothers-cry", 50, 58)))], color="#1a1016", sfx=["curtain_whoosh", "stamp@113:watch"])
S("114", "heaven-gate", [F("hands-light", 960, 1130, 620, idle="float", shadow=False), F("clay-you", 960, 900, 560, idle="none", shadow=False)], [HA("I'll make them", 960, 150, 110, "114:I'll", c="k", dur=.4, rot=-3)], [RAY(960, 420, .5)], tr="fade", sfx=["sparkle"])
S("114:And", "bethlehem", [F("jesus-walk", 960, 1090, 900, "drop", 0)], [BA("I'LL GO DOWN THERE", "MYSELF", "114:go", "114:myself", y=700)], [GL(960, 420, 620)], tr="through", sfx=["choir_swell", "boom_low@114:myself"])
S("115", "golgotha", [F("jesus-cross", 1330, 1060, 860), F("foe-laugh", 480, 1130, 800, "left", "115:Satan-.3")], [BU("I'm winning!", 560, 190, 84, "115:winning-.6")], [], cam=dict(z=[1, 1.1]), sfx=["thunder", "hammer_clang@115:nailed", "stamp@115:winning-.6"])
S("116", "#2a0d12", [F("foe-back", 500, 1110, 820), F("chain", 1380, 960, 480, "pop", "116:break", idle="none")], [ST(1320, 120, ("HE BUILT IT", 110, "w", "116:build"), ("IT BROKE HIM", 160, "y", "116:break", dict(f="a", rot=-3)))], [RAY(1380, 700, .3)], shake=["116:break"], sfx=["hammer_clang@116:build", "glass@116:break"])
S("117", "desert-road", [F("slaves", 660, 1080, 640)], [TH("JOSEPH", "sold by his own brothers", "117:Joseph")], [], tr="slide", sfx=["coin@117:sold"])
S("117:Years", "egypt-hall", [F("joseph-egypt", 520, 1090, 880), F("brothers-bow", 1330, 1070, 470)], [dict(k="hand", text="years later", x=1330, y=250, s=120, at=0, c="w", rot=-4)], [], [D("curtain", 0, open=.1, z="front")], sfx=["curtain_whoosh"])
V("118", "Genesis 50:20", "You meant evil against me, but God meant it for good.", [5, 10], 0, [F("joseph-egypt", 1480, 1100, 860)], col=PEACH, tr="fade", x=640, y=470, cols=22, s=74)
S("119", NIGHT, [F("foe-rage", 480, 1120, 780), F("jesus-teach", 1440, 1110, 800)], [GI("EVIL", 480, 215, 210, 0, c="r", **{"from": "left"}), GI("GOOD", 1400, 215, 190, "119:good", c="o")], panels=[dict(x0=0, x1=960, bg=bgf("war")), dict(x0=960, x1=1920, bg=bgf("heaven"))], dev=[D("x", "119:call", x=960, y=560, s=4)], sfx=["stamp@119:call"])
S("120", "golgotha", [F("jesus-cross", 520, 1060, 860)], [GI("THE WORST", 1270, 250, 220, "120:worst", c="r", end="120:and")], [dict(k="grade", c="#7a2028", at=0, dur=.2, op=.5)], [D("wipe", 0, keys=[["120:and-.1", -.1]], **sc("tomb", fig("jesus-risen", 50, 84)))], sfx=["thunder", "choir_swell@120:and", "swoosh_up@120:and"])
SH[-1]["texts"].append(HA("love wins", 370, 330, 105, "120:serve", c="k", rot=-4))
# ================================================================= ACT 8
S("121", "#120a10", [F("viewer", 1420, 1130, 960, sil=True)], [dict(k="rank", label="CLUE 3 IS ABOUT", text="YOU", x=760, y=450, s=210, at="121:third-.4", clear="121:Here")], [GL(1420, 520, 640)], cam=dict(z=[1, 1.12]), tr="black", shake=["121:Here"], sfx=["riser", "boom_low@121:Here"])
SH[-1]["texts"].append(HA("I promised", 760, 200, 90, 0, c="p", end="121:third-.4"))
S("122", "upper-room", [F("jesus-table", 960, 1040, 700, idle="none")], [TH("ONE NIGHT", "Luke chapter 22", 0)], [GL(960, 520, 620)], cam=dict(z=[1, 1.14]), tr="fade", sfx=["flame_whoosh"])
S("123", "courtyard", [F("peter-deny", 430, 1090, 860), F("rooster", 1640, 1060, 420, "pop", "123:I")], [ST(1300, 150, *[("I DON'T KNOW HIM", 66 + 13 * i, ("w", "y", "r")[i], a) for i, a in enumerate(["123:three", "123:times", "123:I"])])], [GL(1150, 900, 320)], sfx=["flame_whoosh", "thud@123:three", "thud@123:times", "stamp@123:I"])
S("124", "sheepfield", [F("jesus-hug", 560, 1090, 760), F("peter", 1350, 1100, 700)], [GI("ANYWAY", 900, 260, 310, "124:anyway", c="o")], [RAY(960, 420, .5)], shake=["124:anyway"], sfx=["heartbeat", "choir_swell@124:chosen"])
V("125", "Luke 22:32", "I prayed for you, that your faith wouldn't fail.", [0, 3], 0, [F("jesus-table", 1500, 1000, 420, idle="none")], col=MINT, x=660, y=440, cols=20, s=78)
S("126", "#1f4680", [], [SL(("SEE IT?", 0, dict(c="o")), ("THE SAME", "126:same", dict(c="w")), ("QUESTION", "126:question", dict(c="y")))], [], [], cam=dict(z=[1, 1.12]), tr="iris", sfx=["pop", "hit@126:question"])
S("127", "#000000", [], [], [], [D("three", 0, panels=[dict(sc("heaven-gate", fig(LUC, 50, 74)), t="LUCIFER", at="127"), dict(sc("upper-room", fig("peter", 50, 78)), t="PETER", at="128"), dict(sc("street", fig("viewer", 50, 78)), t="YOU", at="129")])], cam=dict(z=[1, 1]), tr="cut", sfx=["thud", "thud@128", "boom_low@129"])
S("130", "sheepfield", [F("viewer", 960, 1110, 740)], [HO("HE KNEW YOU", 960, 160, 230, 0, fill="130:knew", c="o")], [GL(960, 420, 560)], cam=dict(z=[1, 1.2]), tr="fade", sfx=["heartbeat"])
S("131", "bedroom", [F("viewer-sad", 1380, 1060, 700)], [ST(570, 130, ("your worst day", 92, "w", "131:worst")), HA("the thing you did", 570, 440, 92, "131:thing", c="y"), PI("NEVER TOLD ANYONE", 570, 620, 92, "131:never", clear=99)], [dict(k="grade", c="#2c376e", at=0, dur=.2)], sfx=["wind_gust", "stamp@131:did", "stamp@131:never"])
S("132", "#120a10", [F("hands-light", 1360, 1140, 520, idle="float", shadow=False), F("clay-you", 1360, 960, 560, idle="none")], [TYP("just do nothing.", 200, 540, 92, "132:only", c="p", v=16)], [GL(1360, 560, 520)], cam=dict(z=[1, 1.1]), tr="fade", sfx=["typing@132:do"])
S("133", "heaven-gate", [F("viewer", 1330, 1100, 940, "up", 0)], [ST(560, 330, ("HE MADE YOU", 112, "w", 0), ("ANYWAY", 210, "o", "133:anyway", dict(f="a", rot=-3)))], [RAY(1330, 420, .7), MO(80)], cam=dict(z=[1.0, 1.2]), tr="flash", shake=["133:anyway"], sfx=["choir_swell", "hit@133:anyway"])
V("134", "Romans 5:8", "But God commends his own love toward us, in that while we were yet sinners, Christ died for us.", [15, 18], 0, [F("jesus-cross", 1490, 1080, 900)], col=ROSE, tr="fade", x=650, y=470, cols=26, s=60)
S("135", NIGHT, [F("lucifer-fall", 480, 1000, 760, "drop", 0, idle="float", shadow=False), F("peter-cry", 1440, 1050, 560, "up", "135:Peter-.3")], [], panels=[dict(x0=0, x1=960, bg=bgf("war")), dict(x0=960, x1=1920, bg=bgf("courtyard"), up=1)], sfx=["thunder", "thud@135:Peter"])
SH[-1]["texts"] = [SL(("FELL", "135:fell", dict(c="r", s=200)), x=480, y=150), SL(("FELL TOO", "135:too-.3", dict(c="b", s=200)), x=1440, y=150)]
S("136", "#2b1a3a", [F("door-open", 460, 1020, 860, idle="none"), F("lucifer-walk", 800, 1090, 760, kf=[dict(t="136:walked", x=800), dict(t="136:never", x=1600)])], [HO("NEVER CAME BACK", 1100, 190, 170, 0, fill="136:never", c="r")], [GL(460, 560, 420)], cam=dict(z=[1.03, 1.03]), sfx=["door_creak", "wind_gust@136:never"])
S("137", "courtyard", [F("peter-cry", 960, 1050, 640)], [HA("he wept", 1430, 400, 120, "137:out", c="w")], [dict(k="grade", c="#3a4a90", at=0, dur=.2, op=.5)], sfx=["heartbeat"])
S("137:and", "sheepfield", [F("jesus-hug", 1400, 1090, 740), F("peter-run", 300, 1080, 640, kf=[dict(t="137:and", x=300), dict(t="137:came", x=860)])], [GI("HOME", 960, 250, 420, "137:home", c="o")], [RAY(1400, 420, .6)], tr="flash", sfx=["choir_swell", "sparkle@137:home"])
S("138", "#5b2f1c", [F("viewer", 380, 1090, 780)], [ST(1200, 40, ("SO WHY?", 170, "w", "138:why", dict(f="a")))], [], [D("tangle", 0, x=1200, y=640, r=310, dur=1.4, pull="138:knew")], tr="whip", sfx=["riser", "swoosh_up@138:rebel"])
S("139", "#f3efe6", [], [], [GRID], [D("scale", 0, x=960, y=330, left=[dict(t="QUESTIONS", at="139:whole", w=1)], right=[dict(t="TRUST", at="139:enough", w=1.5)])], tr="slide", sfx=["thud@139:whole", "thud@139:enough"])
S("140", NIGHT, [], [], [], [D("journey", 0, ground="#2b2355", stops=[dict(sc("heaven-gate", fig(LUC, 50, 88)), label="MADE GOOD", x=400, y=640), dict(sc("heaven", fig("door-open", 50, 88)), label="OPEN DOOR", x=960, y=380, c="#58b7ff"), dict(sc("golgotha", fig("jesus-cross", 50, 90)), label="PAID", x=1520, y=640, c="#f0301f")], fly=[["140:good-.6", 0], ["140:left-.2", 1], ["140:paid-.5", 2]])], cam=dict(z=[1, 1]), tr="iris", sfx=["whip@140:good-.6", "whip@140:left-.2", "coin@140:paid"])
S("141", "heaven", [F("door-open", 1120, 1020, 900, idle="none", shadow=False), F("viewer-walk", 420, 1090, 640, kf=[dict(t="141:your", x=420), dict(t="141:open", x=800)])], [HA("still open", 235, 300, 60, "141:still", c="k")], [RAY(1120, 480, .7), GL(1120, 560, 620), MO(80)], cam=dict(z=[1, 1.2]), tr="fade", sfx=["choir_swell", "door_creak@141:door"])
S("142", "library", [F("host-think", 960, 1110, 780)], [HA("tell me below", 960, 130, 90, "142:tell", c="k", rot=-2)], [], [D("chips", 0, items=[dict(t="1  UNTIL", at="142:Which", flip="142:One"), dict(t="2  THE DOOR", at="142:clue", flip="142:two"), dict(t="3  THE BILL", at="142:hit", flip="142:three", c="#d0201a")])], sfx=["pop@142:Which", "click@142:One", "click@142:two", "ding@142:three"])
S("143", "#f3efe6", [], [], [GRID], [D("web", 0, nodes=[dict(t="YOU", img=art("viewer"), x=960, y=300, h=330, at=0, c="#b9791c"), dict(t="A FRIEND", img=art("mark-think"), x=440, y=760, h=300, at="143:someone", **{"from": 0}), dict(t="FAMILY", img=art("anna-quiet"), x=960, y=800, h=300, at="143:question", **{"from": 0}), dict(t="TONIGHT", img=art("viewer-sad"), x=1480, y=760, h=280, at="143:tonight", c="#c8202a", **{"from": 0})])], tr="slide", sfx=["pop@143:someone", "pop@143:question", "sparkle@143:tonight"])
S("144", "bethlehem", [F("foe-search", 520, 1110, 860, "left", 0), F("baby-trough", 1420, 1040, 420, "fade", "144:child-.3", idle="none")], [ST(1200, 160, ("DOESN'T END HERE", 104, "w", "144:doesn't"), ("A CHILD IS COMING", 104, "y", "144:child"))], [GL(1420, 860, 420), dict(k="grade", c="#34408a", at=0, dur=.2, op=.5)], tr="tear", sfx=["thunder", "sparkle@144:child"])
S("145", "stable", [F("foe-loom", 330, 1160, 780)], [ST(1060, 50, ("WATCH THIS NEXT", 96, "y", "145:story"))], [], [D("tv", 0, x=1190, y=610, w=940, **sc("stable", fig("baby-trough", 50, 60)))], sfx=["riser", "click@145:story"])

# ================================================================= times
def main():
    TOT = W["total"]; st = [max(0, T(s["at"]) - (0 if i == 0 else .07)) for i, s in enumerate(SH)]; st[0] = 0; out = []; sfx = []
    for i in range(len(st) - 1): assert st[i + 1] > st[i] + .45, (SH[i]["at"], SH[i + 1]["at"], st[i + 1] - st[i])
    def R(v, t0, key=None):
        if isinstance(v, str) and key in ("at", "end", "out", "x_at", "mark", "t", "rattle", "crossAt", "bw", "tear", "open", "hit", "fill", "strike", "hud", "cross", "tick", "mean", "clear", "join", "show", "pull", "flip", "close", "pick", "starsAt") and re.match(r"^\d+(:[\w']+)?([+-][\d.]+)?$", v): return round(max(0, T(v) - t0), 3)
        if isinstance(v, dict): return {k: R(q, t0, k) for k, q in v.items()}
        if isinstance(v, list) and key in ("fly", "keys", "go") : return [[round(max(0, T(a[0]) - t0), 3) if isinstance(a[0], str) else a[0], *a[1:]] for a in v]
        if isinstance(v, list): return [R(q, t0, key if key in ("shake",) else None) for q in v]
        return v
    for i, s in enumerate(SH):
        t0 = st[i]; d = (st[i + 1] if i + 1 < len(st) else TOT) - t0; q = dict(s); q.pop("at"); fxs = q.pop("sfx"); q.pop("short", 0)
        q["shake"] = [round(max(0, T(v) - t0), 3) if isinstance(v, str) else v for v in q.get("shake", [])]
        if isinstance((q.get("bgBright") or [0, 0, 0])[2], str): q["bgBright"] = [q["bgBright"][0], q["bgBright"][1], round(max(0, T(q["bgBright"][2]) - t0), 3)]
        for g in q["dev"]:
            if g["k"] == "lights": g["p"] = [[*p[:3], round(T(p[3]) - t0, 3) if isinstance(p[3], str) else p[3]] for p in g["p"]]
        for x in q["texts"]: x["text"] and None
        q["texts"] = [x for x in q["texts"] if x["text"]]
        if q.get("verse"):
            v = dict(q["verse"]); l = LN[v.pop("line")]; want = [nz(x) for x in v["text"].split()]; have = [nz(x[0]) for x in l["words"]]
            k0 = next((k for k in range(len(have)) if have[k:k + 3] == [x for x in want][:3]), None); assert k0 is not None, (v["ref"], want[:3], have)
            v["times"] = [round(l["words"][min(k0 + k, len(have) - 1)][1] - t0, 3) for k in range(len(want))]; v.pop("skip", None); q["verse"] = v
        q = R(q, t0); q["d"] = round(d, 4); out.append(q)
        for l in q["layers"]:  # nobody arrives late: whoever enters at the start is already on the way in
            if l["at"] <= .12 and l["enter"] in ("up", "left", "right", "drop", "pop", "fade") and i: l["at"] = -.3
        first = min([l["at"] for l in q["layers"]] + [x["at"] for x in q["texts"]] + [g.get("at", 0) if g["k"] != "check" else min(z["at"] for z in g["items"]) for g in q["dev"]] + [9])
        if first > .55 and not q.get("verse"): LATE.append((s["at"], round(first, 2)))
        if q.get("bg") and not any(f["k"] == "motes" for f in q["fx"]): q["fx"].append(dict(k="motes", n=22, c="#fff6dc", seed=str(i), dur=.1, at=0))
        for f in fxs:
            n, _, a = f.partition("@"); sfx.append([n, round(T(a) if a else t0, 3)])
        if i and not any("@" not in f for f in fxs): sfx.append([{"slide": "page_turn", "flash": "hit", "fade": "whoosh_soft", "black": "wind_gust"}.get(s["trans"], ["whoosh_soft", "whip", "curtain_whoosh", "swoosh_up", "paper_snap"][i % 5]), round(t0, 3), 1])
    sc = [dict(x, d=x["d"]) for x in out]
    (H / "build/film.json").write_text(json.dumps(dict(video=dict(fps=30, scenes=sc, logo="logo.png", audio="film_mix.wav"))), encoding="utf8"); (H / "build/film_sfx.json").write_text(json.dumps(dict(sfx=sfx, starts=st)))
    d = [x["d"] for x in out]; print(len(out), "shots", round(sum(d) / 60, 2), "min, middle", sorted(d)[len(d) // 2], "longest", [(SH[i]["at"], round(x, 1)) for i, x in enumerate(d) if x > 7.5]); print("late starts", LATE); print("sounds", len(sfx), "missing art", sorted(MISS))
main()
