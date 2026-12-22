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
CAMS = [dict(z=[1.02, 1.12]), dict(z=[1.14, 1.03]), dict(z=[1.09, 1.09], x=[45, -45], e="lin"), dict(z=[1.03, 1.13], y=[20, -24]), dict(z=[1.09, 1.09], x=[-45, 45], e="lin")]
def S(at, bg=None, L=(), X=(), fx=(), dev=(), cam=None, tr="cut", sfx=(), **k):
    d = dict(at=at, layers=[l for l in L if l], texts=list(X), fx=list(fx), dev=list(dev), cam=cam or CAMS[len(SH) % 5], trans=tr, sfx=list(sfx), **k)
    if bg: (d.update(bg=bgf(bg)) if not bg.startswith("#") else d.update(color=bg))
    SH.append(d)
def V(at, ref, text, hl, end, L=(), sfx=("page_turn",), **k):
    """Bible page: every word lights up exactly when David says it."""
    S(at, PAPER, L, tr=k.pop("tr", "slide"), sfx=sfx, cam=dict(z=[1.0, 1.05]), verse=dict(ref=ref, text=text, hl=hl, line=int(re.match(r"\d+", at)[0]), **k))
P7 = {1: "adam-eve-hide", 2: "cain-abel", 3: "basket-baby", 4: "joash-crown", 5: "haman-letter", 6: "baby-trough", 7: "jesus-cross"}
def CAL(at, open_=None, oat=0, done=0, zoom=None, zat=0, k=1.75, zd=1.0, L=(), X=(), tr="cut", sfx=(), **q):
    d = D("calendar", pics={n: art(P7[n]) for n in range(1, done + 1)}, done=list(range(1, done + 1)), open=[dict(n=open_, at=oat, img=art(P7[open_]))] if open_ else [], **q)
    if zoom: d["zoom"] = dict(n=zoom, at=zat, dur=zd, k=k)
    S(at, "#1d2550", L, X, [STAR, MO(26, "#fff")], [d], cam=dict(z=[1, 1.03]), tr=tr, sfx=sfx)

# ================================================================= ACT 1
S("0", "stable", [F("mary-sit", 560, 985, 500), F("joseph-staff", 1400, 1000, 690), F("baby-trough", 965, 1005, 330, idle="none")], [K("SILENT NIGHT", 960, 190, 150, "0")], [GL(960, 800, 620), MO(36, front="in")], cam=dict(z=[1.0, 1.13], y=[0, -18]), bgBlur=2, sfx=["choir_swell"])
S("2:not", "stable", [F("mary-sit", 560, 985, 500, bright=.42), F("joseph-staff", 1400, 1000, 690, bright=.42), F("baby-trough", 965, 1005, 330, idle="none", bright=.85)], [RD("NOT", 975, 430, 120, "2:silent"), RD("SILENT", 975, 555, 120, "2:silent+.12")], [GL(960, 800, 420, op=.55), D("eyes", "2:everyone", x=960, y=250, s=74, front="in")], cam=dict(z=[1.13, 1.24], y=[-18, -40]), bgBlur=2, bgBright=[.35, .3, 0], shake=[0], sfx=["thud", "boom_low@2:everyone"])
S("3", "bethlehem", [], [B("BETHLEHEM", 860, 215, 92, "3:Bethlehem")], [MO(16, "#fff")], cam=dict(z=[1.0, 1.2], y=[0, -40]), bgBlur=0, tr="fade", sfx=["sparkle"])
S("3:baby", "stable", [F("foe-loom", 960, 1180, 1120, "up", "4:something"), F("baby-trough", 960, 1010, 300, idle="none")], [], [GL(960, 870, 480)], cam=dict(z=[1.45, 1.0], y=[-150, 0]), bgBlur=5, bgBright=[.85, .35, "4:something"], sfx=["riser@4", "boom_low@4:something+.2", "heartbeat@4:over"])
S("5", NIGHT, [F("foe-rage", 960, 1030, 850, cloth=1.4)], [K("GREAT DRAGON", 960, 120, 104, "5:great", end="5:deceiver"), RD("THE DECEIVER", 960, 120, 116, "5:deceiver"), TAG("Revelation 12:9")], [STAR, GL(960, 560, 900, c="rgba(200,20,20,.75)", op=.7), dict(k="earth", x=960, y=1390, r=640, front="in")], cam=dict(z=[1, 1.14]), tr="flash", sfx=["thunder", "hit@5:deceiver"])
S("6", "herod", [F("foe-loom", 960, 740, 760), F("pharaoh-point", 430, 1020, 390, "drop", "6:moved", idle="puppet"), F("herod-smile", 960, 1020, 390, "drop", "6:kings", idle="puppet"), F("athaliah-throne", 1480, 1020, 390, "drop", "6:kings+.18", idle="puppet")], [B("KINGS", 330, 190, 96, "6:kings")], [dict(k="strings", at="6:moved", dur=.2, to=[[735, 560, 430, 650], [790, 585, 880, 655], [1175, 560, 1480, 650]], front="in")], bgBlur=6, bgBright=[.6, .6, 0], sfx=["whip@6:moved", "whip@6:kings"])
S("7", "stable", [F("baby-trough", 1290, 975, 230, idle="none"), F("foe-back", 470, 1130, 900, idle="shiver", depth=1.5, bright=.8)], [K("AFRAID", 1290, 300, 170, "7:afraid", end="8"), K("OF A BABY?", 1290, 300, 150, "8")], [GL(1290, 850, 430)], cam=dict(z=[1.0, 1.22], x=[0, -120], y=[0, -30]), bgBlur=4, bgBright=[.45, .45, 0], sfx=["heartbeat@7:tonight", "heartbeat@7:afraid"])
S("9", "heaven", [F("prophet", 470, 1040, 780, "left", 0, idle="talk")], [K("THE LAST BOOK", 1230, 330, 110, "9:last"), Q("pulls back the curtain", 1230, 460, 58, "9:pulls")], [RAY(1230, 380)], tr="blur", sfx=["curtain_whoosh@9:pulls"])
V("10", "REVELATION 12:4", "The dragon stood before the woman who was about to give birth, so that when she gave birth he might devour her child.", [18, 22], None, [F("foe-think", 300, 1170, 680, "left", "10:dragon"), F("mary-baby", 1610, 1130, 600, "right", "10:woman")], sfx=["page_turn", "hit@10:devour"])
S("11", NIGHT, [F("foe-think", 560, 1060, 860, "fade", 0)], [Q("waiting...", 1330, 860, 74, "11:waiting")], [STAR], [D("clock", 0, x=1330, y=480, s=1.45, v=50)], sfx=["tick", "tick@11:this"])
S("12", "#4a2c1d", [], [RD("NOT HIS FIRST TRY", 960, 930, 118, "12:first")], [GL(960, 480, 900, c="rgba(255,190,110,.5)")], [D("photo", "12:this", x=430, y=430, w=520, rot=-7, bg=bgf("nile"), figs=[fig("pharaoh-point", 45, 88)]), D("photo", "12:not", x=960, y=410, w=520, rot=3, bg=bgf("palace-dark"), figs=[fig("athaliah-throne", 50, 92)]), D("photo", "12:first", x=1490, y=440, w=520, rot=8, bg=bgf("persia"), figs=[fig("haman-letter", 50, 92)])], sfx=["paper_snap@12:this", "paper_snap@12:not", "paper_snap@12:first"])
S("13", "garden", [F("foe-point", 420, 1060, 860, "left", 0)], [K("SINCE PAGE ONE", 1250, 250, 116, "13:since"), B("GENESIS", 1250, 400, 78, "13:first")], [DK(.25)], tr="blur", sfx=["whoosh_soft", "ding@13:first"])
CAL("14", X=[], tr="fade", sfx=["magic", "sparkle@14:seven"], glow=0)
CAL("15", X=[Q("one part of his hunt", 960, 1010, 60, "15:hunt")], sfx=["tick@15:each"], glow=3, L=[F("foe-peek", 1640, 1090, 560, "up", "15:his")])
CAL("16", open_=6, oat="16:opens", zoom=6, zat="16", k=2.6, sfx=["whoosh_soft", "door_creak@16:opens", "ding@16:six"], glow=6)
CAL("17", zoom=7, zat="17", k=2.5, rattle="17:locked", leak=1, sfx=["whoosh_soft", "click@17:locked", "click@17:locked+.3"], X=[RD("LOCKED", 960, 960, 130, "17:locked")])
S("18", NIGHT, [F("foe-laugh", 960, 1090, 820, "up", 0)], [K("THE PLAN THAT WORKED?", 960, 150, 92, "18:only")], [STAR, GL(960, 600, 800, c="rgba(200,20,20,.7)", op=.6)], sfx=["riser"])
S("19", NIGHT, [F("foe-small", 960, 1000, 620)], [RD("DESTROYED HIM", 960, 180, 124, "19:destroyed")], [STAR], [D("crack", "19:destroyed", z="front"), D("dawn", 0, x=960, y=-150, op=.55, dur=1.6, z="back")], shake=["19:destroyed"], tr="flash", sfx=["glass@19:destroyed", "boom_low@19:destroyed"])
S("20", "stable", [F("baby-trough", 960, 780, 330, idle="none"), F("foe-peek", 960, 1100, 460, "up", "20:he", idle="shiver")], [K("WHY?", 960, 190, 190, "20:why")], [GL(960, 640, 520)], [D("qs", "20:afraid", x=960, y=430, w=1500, hh=500, n=8)], sfx=["pop@20:why", "heartbeat@20:afraid"])
CAL("21", open_=1, oat="21:first", zoom=1, zat="21:go", k=3.6, zd=1.4, sfx=["swoosh_up", "door_creak@21:first"], glow=1)

# ================================================================= ACT 2
S("22", "garden", [F("eve-stand", 1330, 1010, 560)], [B("DOOR ONE", 960, 180, 100, 0)], [MO(30, "#fff")], cam=dict(z=[1.35, 1.0]), bgBlur=0, tr="flash", sfx=["hit", "sparkle"])
S("23", "garden", [F("foe-laugh", 620, 1060, 900, "up", 0)], [K("HE WON", 1350, 330, 160, "23:won", end="23:At"), RD("HE THINKS...", 1350, 330, 130, "23:thinks")], [DK(.2)], sfx=["swoosh_up", "boing@23:thinks"])
S("24", "#c4150f", [F("foe-point", 480, 1070, 860)], [K("ONE LIE", 1280, 540, 190, 0)], [RAY(480, 400, .25, c="#ff8a6a")], sfx=["hit"])
S("24:bite-.25", "garden", [F("fruit-hand", 1180, 960, 760, "right", 0, shadow=False, idle="float")], [K("ONE BITE", 560, 300, 160, "24:bite")], [DK(.15)], bgBlur=9, shake=["24:bite"], sfx=["rock_strike@24:bite"])
S("24:And", "garden", [F("adam-eve-hide", 1080, 1040, 640, "up", 0, idle="shiver"), F("foe-back", 260, 1160, 900, "left", "24:hiding", depth=1.4, bright=.75)], [Q("hiding", 1080, 260, 92, "24:hiding")], cam=dict(z=[1.0, 1.18], x=[0, -90]), sfx=["whoosh_soft", "heartbeat@24:hiding"])
S("25", "garden", [F("foe-think", 560, 1060, 860), F("adam-eve-hide", 1450, 1030, 440, idle="shiver")], [B("GOD WILL BE ANGRY", 1260, 250, 72, "25:angry")], [DK(.4), D("eyes", 99, x=0, y=0, s=1)][:1], sfx=["riser"])
S("26", "garden", [F("god-hand", 960, 640, 700, "drop", "26:turns", shadow=False, idle="float"), F("foe-small", 960, 1050, 430, "cut", 0, idle="shiver")], [K("TO HIM", 1480, 420, 150, "26:him")], [RAY(960, 0, .5), GL(960, 250, 800, c="rgba(255,250,220,.95)")], shake=["26:turns"], sfx=["choir_swell", "boom_low@26:turns"])
V("27", "GENESIS 3:15", "He will bruise your head, and you will bruise his heel.", [0, 4], None, [F("heel-serpent", 960, 1170, 720, "drop", "27:head-.2", shadow=False, idle="none")], sfx=["page_turn", "hit@27:head"], y=300)
S("28", PAPER, [F("host-stop", 960, 1090, 760, "up", 0)], [B("READ IT AGAIN", 960, 130, 92, "28:again")], tr="blur", sfx=["whoosh_soft"])
S("29", "#7d1016", [F("heel-serpent", 960, 1080, 900, "drop", "29:bruise-.2", shadow=False, idle="none")], [K("YOUR HEAD", 960, 150, 170, "29:head")], [RAY(960, 600, .3, c="#ff9a80")], shake=["29:bruise"], sfx=["thud@29:bruise", "hit@29:head"])
S("30", "garden", [F("eve-stand", 520, 1030, 720), F("eve-seth", 1350, 1050, 700, "fade", "30:child", sil=True, op=.85)], [K("SOMEONE", 960, 170, 130, "30:someone", end="30:child"), K("A CHILD", 960, 170, 160, "30:child")], [RAY(1350, 500, .5), MO(30)], sfx=["magic@30:child"])
S("31", "#7d1016", [F("foe-small", 960, 1050, 520, idle="shiver")], [RD("CRUSH HIM", 960, 890, 150, "31:crush", behind=True)], [], [D("line", "31:child", d="M960,-40 L960,420", w=60, c="#fffaf0", dur=.3)], shake=["31:crush"], sfx=["riser", "stone_roll@31:crush"])
S("32", NIGHT, [F("foe-rage", 1400, 1070, 900)], [], [STAR], [D("check", items=[dict(t="HIS NAME?", at="32:name", ok=False, mark=.25), dict(t="THE YEAR?", at="33:year", ok=False, mark=.25)], x=230, y=430, s=104, gap=230)], sfx=["stamp@32:name+.25", "stamp@33:year+.25"])
S("34", "bethlehem", [F("baby-trough", 420 + i * 270, 1010, 230, "pop", f"34:every+{.12 * i:.2f}", idle="float") for i in range(5)] + [F("foe-search", 200, 1060, 820, go=[190, 0], idle="walk", bright=.95)], [RD("EVERY BABY", 960, 190, 150, "34:every")], [DK(.35)], sfx=["pop@34:every", "pop@34:every+.24", "pop@34:every+.48"])
S("35", "#7d1016", [F("foe-think", 960, 1080, 960)], [K("WHICH ONE?", 960, 930, 170, "35:which")], [], [D("qs", "35:question", x=960, y=430, w=1700, hh=620, n=12)], cam=dict(z=[1, 1.3], y=[0, 60]), sfx=["ding@35:question", "hit@35:which"])

# ================================================================= ACT 3
CAL("36", open_=2, oat="36:two", done=1, zoom=2, zat="36", k=3.4, zd=.9, sfx=["whoosh_soft", "door_creak@36:two"], glow=2)
S("36:field-.15", "field", [], [B("A FIELD", 960, 200, 100, "36:field")], [MO(24, "#ffcf7a")], cam=dict(z=[1.3, 1.0]), bgBlur=0, tr="flash", sfx=["wind_gust"])
S("37", "field", [F("cain-abel", 960, 1040, 760, "left", 0, idle="walk")], [B("CAIN", 780, 200, 84, "37:Cain"), B("ABEL", 1230, 160, 84, "37:Abel", rot=3)], sfx=["whoosh_soft", "stamp@37:Cain", "stamp@37:Abel"])
S("38", PAPER, [F("eve-stand", 360, 1040, 640), F("cain-abel", 1500, 1040, 560, "pop", "38:son")], [B("THE PROMISE", 960, 170, 84, "38:promise")], [], [D("arrow", "38:through", p=[560, 640, 1190, 660], c="#ffb02e")], sfx=["whoosh_soft@38:through", "pop@38:son"])
S("39", "#7d1016", [F("cain-abel", 960, 1030, 720)], [RD("GET RID OF THEM", 960, 140, 120, "39:rid")], [], [D("x", "39:sons", x=830, y=600, s=6), D("x", "39:sons+.18", x=1130, y=580, s=6)], shake=["39:sons"], sfx=["sword_ring@39:rid", "hit@39:sons"])
S("40", "field", [F("foe-point", 480, 1070, 880, "left", 0), F("cain-alone", 1450, 1030, 640, flip=False)], [BU("God likes him more.", 1010, 250, 52, "40:jealousy")], [DK(.35)], [D("check", items=[dict(t="WEAPON", at="40:weapon", ok=False), dict(t="JEALOUSY", at="40:jealousy", ok=True)], x=790, y=470, s=60, gap=130)], sfx=["click@40:weapon", "pop@40:jealousy"])
S("41", "field", [F("cain-abel", 500, 1030, 600, go=[240, 0], idle="walk"), F("foe-peek", 1600, 1110, 520, "up", "41:field")], [], cam=dict(z=[1.1, 1.1], x=[60, -80], e="lin"), sfx=["wind_gust"])
S("42", "field", [F("cain-alone", 1250, 1010, 520, go=[-85, 0], idle="walk")], [Q("only one", 960, 230, 80, "42:one")], [DK(.45, c="#1c0a12")], cam=dict(z=[1.0, 1.12]), bgBlur=1, tr="fade", sfx=["heartbeat@42:walks"])
S("43", "field", [F("foe-laugh", 960, 1090, 800, "up", 0)], [K("SO NEAT", 960, 130, 150, "43:neat")], [DK(.4)], sfx=["swoosh_up"])
S("44", NIGHT, [F("abel-down", 480, 900, 250, "fade", "44:dead"), F("cain-alone", 1440, 1030, 720, "right", "44:other")], [RD("DEAD", 480, 270, 140, "44:dead"), RD("MURDERER", 1440, 190, 120, "44:murderer")], panels=[dict(x0=0, x1=960, bg=bgf("field"), f="grayscale(1) brightness(.6)"), dict(x0=960, x1=1920, color="#7d1016", at="44:other", up=1)], sfx=["thud@44:dead", "whip@44:other"])
S("45", NIGHT, [], [Q("in one afternoon", 960, 800, 74, "45:afternoon")], [STAR], [D("count", 0, **{"from": 2, "to": 0, "dur": 1.1, "x": 960, "y": 470, "s": 420, "red": 1})], sfx=["tick", "boom_low@45:gone"])
S("46", "field", [F("foe-loom", 960, 1130, 1080, "fade", "46:behind"), F("cain-alone", 960, 1050, 560)], [K("WHO WAS BEHIND HIM?", 960, 110, 92, "46:who")], [DK(.55)], sfx=["riser", "boom_low@46:behind"])
V("47:was-.5", "1 JOHN 3:12", "...was of the evil one, and killed his brother.", [2, 4], None, [F("foe-point", 330, 1130, 700, "left", "47:evil"), F("abel-down", 1430, 1010, 220, "fade", "47:killed", shadow=False)], y=310)
S("48", "#050509", [], [RD("OVER?", 960, 880, 150, "48:over")], [], [D("flame", 0, x=960, y=640, s=2.4, out="48:over")], cam=dict(z=[1.2, 1.0]), tr="black", sfx=["flame_whoosh", "whoosh_soft@48:over"])
S("49", "garden", [F("eve-seth", 960, 1080, 800, "up", "49:Eve", idle="float")], [K("ANOTHER BABY", 960, 120, 116, "49:another")], [RAY(1130, 420, .5), MO(40)], tr="flash", sfx=["choir_swell", "ding@49:another"])
S("50", "garden", [F("eve-seth", 470, 1080, 760)], [B("SETH", 470, 170, 96, "50:Seth"), BU("God has given me", 1330, 330, 56, "50:God"), BU("another child instead of Abel.", 1330, 500, 56, "50:another"), TAG("Genesis 4:25", "50:God")], [MO(20)], sfx=["stamp@50:Seth", "pop@50:God", "pop@50:another"])
S("51", "garden", [F("eve-seth", 1300, 900, 560), F("foe-peek", 560, 1100, 640, "up", "51:looks")], [], [DK(.3)], cam=dict(z=[1.0, 1.2], x=[0, 100], y=[0, -60]), sfx=["heartbeat"])
S("52", "#160508", [F("foe-peek", 960, 1330, 1250, idle="shiver")], [Q("something terrible", 960, 170, 76, "52:terrible")], cam=dict(z=[1.0, 1.35], y=[0, 30]), sfx=["riser"])
S("53", "heaven", [F("eve-seth" if i % 2 else "baby-trough", 270 + i * 345, 1000, 330, "pop", f"53:always+{.16 * i:.2f}", idle="cheer") for i in range(5)], [K("ANOTHER. AND ANOTHER.", 960, 220, 104, "53:another")], [RAY(960, 300, .5)], sfx=["pop@53:always", "pop@53:always+.32", "pop@53:always+.64", "sparkle@53:child"])
S("54", "#160508", [F("foe-think", 480, 1080, 900), F("abel-down", 1370, 950, 210, bright=.8)], [RD("ONE IS NOT ENOUGH", 1250, 300, 84, "54:one")], [], [], sfx=["hit@54:enough"])
S("55", NIGHT, [F("foe-rage", 960, 960, 760, cloth=1.6), F("people", 960, 1140, 420, "up", "55:all")], [RD("ALL OF THEM", 960, 105, 140, "55:all")], [GL(960, 500, 900, c="rgba(210,20,20,.8)", op=.8)], shake=["55:all"], tr="flash", sfx=["thunder@55:all", "boom_low@55:all"])

# ================================================================= ACT 4
CAL("56", open_=3, oat="56:three", done=2, zoom=3, zat="56", k=3.4, sfx=["whoosh_soft", "door_creak@56:three"], glow=3)
S("56:hear-.1", "nile", [], [B("DOOR THREE", 960, 180, 100, "56:hear")], [MO(20, "#fff")], cam=dict(z=[1.3, 1.0], y=[60, 0]), bgBlur=0, tr="flash", sfx=["wind_gust"])
S("57", NIGHT, [], [Q("hundreds of years", 960, 900, 84, "57:hundreds")], [STAR], [D("clock", 0, x=960, y=460, s=1.7, v=330)], sfx=["tick", "tick@57:years", "tick@57:passed"])
S("58", "nile", [F("people", 960, 1060, 640, "up", 0)], [B("ISRAEL", 960, 330, 100, "58:Israel")], [GL(960, 640, 700)], [D("flame", "58:promise", x=960, y=250, s=1.3)], sfx=["flame_whoosh@58:promise"])
S("59", "nile", [F("slaves", 620, 1040, 620, go=[95, 0], idle="walk")], [RD("SLAVES", 960, 180, 160, "59:slaves")], [DK(.3)], cam=dict(z=[1.1, 1.1], x=[50, -60], e="lin"), sfx=["stone_roll", "hit@59:slaves"])
S("60", "herod", [F("pharaoh-point", 440, 1050, 860, idle="shiver")] + [F("baby-trough", 980 + (i % 4) * 240, 700 + (i // 4) * 290, 210, "pop", f"60:many+{.09 * i:.2f}", idle="cheer") for i in range(8)], [BU("Too many!", 720, 130, 60, "60:scared")], sfx=["pop@60:many", "pop@60:many+.3", "pop@60:many+.6"])
S("61", "#7d1016", [F("pharaoh-point", 820, 1090, 1000, "left", 0), F("foe-loom", 420, 1160, 1050, "fade", "61:cruel", op=.55)], [RD("AN ORDER", 1420, 260, 140, "61:order")], [RAY(1100, 400, .2, c="#ff8a6a")], shake=["61:order"], sfx=["thud@61:order"])
V("62", "EXODUS 1:22", "You shall cast every son who is born into the river.", [3, 4], None, [F("mothers-cry", 960, 1080, 470, "up", "62:son", idle="sob")], y=300)
S("63", "nile", [F("basket-baby", 960, 900, 200, idle="float")], [RD("EVERY SON", 960, 330, 190, "63")], [DK(.62)], cam=dict(z=[1.0, 1.2]), shake=["63"], sfx=["boom_low"])
S("64", PAPER, [F("host-stop", 960, 1090, 760, "up", 0)], [B("LET ME BE HONEST", 960, 130, 88, "64:honest")], tr="blur", sfx=["whoosh_soft"])
S("65", PAPER, [F("host-think", 430, 1090, 840)], [Q("", 0, 0, 1)], [], [D("check", items=[dict(t="SATAN'S NAME IN EXODUS 1?", at="65:name", ok=False, mark=.5)], x=880, y=440, s=54)], sfx=["stamp@65:name+.5"])
S("66", "#4a2c1d", [F("host-explain", 330, 1100, 820)], [K("REMEMBER THE DRAGON", 1220, 960, 76, "66:dragon")], [], [D("photo", "66:dragon", x=1220, y=470, w=980, rot=-3, bg=bgf("stable"), figs=[fig("foe-loom", 50, 100), fig("baby-trough", 50, 32)])], sfx=["paper_snap@66:dragon"])
S("67", NIGHT, [F("foe-loom", 480, 1130, 860), F("mary-baby", 480, 1060, 420, "up", "67:woman"), F("foe-loom", 1440, 1130, 860, "fade", "67:goes"), F("mother-basket", 1440, 1060, 400, "up", "67:child")], [B("REVELATION", 480, 110, 60, 0), B("EGYPT", 1440, 110, 60, "67:goes")], panels=[dict(x0=0, x1=960, bg=bgf("stable")), dict(x0=960, x1=1920, bg=bgf("nile"), at="67:goes", up=1)], sfx=["whip@67:goes", "heartbeat@67:child"])
S("68", "#4a2c1d", [], [K("THE PATTERN", 960, 940, 130, "68:pattern")], [], [D("photo", 0, x=400, y=440, w=500, rot=-6, bg=bgf("field"), figs=[fig("cain-abel", 50, 88)]), D("photo", .15, x=960, y=420, w=500, rot=2, bg=bgf("nile"), figs=[fig("pharaoh-point", 50, 88)]), D("photo", .3, x=1520, y=440, w=500, rot=6, bg=bgf("stable"), figs=[fig("baby-trough", 50, 60)]), D("line", "68:pattern", d="M400,250 Q680,130 960,230 T1520,250", c="#f0301f", w=12, dur=.7)], sfx=["paper_snap", "paper_snap@68:see", "whoosh_soft@68:pattern"])
S("69", "nile", [F("mother-basket", 960, 1050, 800, "up", 0)], [K("ONE MOTHER SAYS NO", 960, 140, 104, "69:won't")], [RAY(960, 420, .35)], tr="flash", sfx=["ding@69:won't"])
S("70", "nile", [F("mother-basket", 500, 1050, 820, idle="talk")], [], [DK(.2)], [D("check", items=[dict(t="A LITTLE BASKET", at="70:basket", ok=True), dict(t="COVERED WITH TAR", at="70:tar", ok=True), dict(t="HER SON INSIDE", at="70:son", ok=True)], x=1010, y=350, s=66, gap=165)], sfx=["pop@70:basket", "pop@70:tar", "pop@70:son"])
S("71", "nile", [F("basket-baby", 560, 960, 330, go=[95, 0], idle="float", shadow=False), F("foe-peek", 1500, 1120, 560, "up", "71:kill", shadow=False)], [Q("into the river", 760, 260, 78, "71:river")], [MO(20, "#fff")], cam=dict(z=[1.05, 1.15], x=[40, -60]), bgBlur=1, sfx=["riser@71:supposed"])
S("72", "nile", [F("basket-baby", 960, 980, 430, idle="float", shadow=False)], [K("WHO FINDS IT?", 960, 180, 130, "72:finds")], [], [D("qs", "72:who", x=960, y=430, w=1500, hh=360, n=7)], sfx=["pop@72:who"])
S("73", "nile", [F("basket-baby", 520, 1010, 330, idle="float", shadow=False), F("princess", 1230, 1050, 820, "right", 0)], [B("HIS OWN DAUGHTER", 960, 150, 90, "73:daughter")], [RAY(1230, 400, .3)], sfx=["whoosh_soft", "ding@73:daughter"])
S("74", "herod", [F("princess", 760, 1050, 760, flip=True, idle="walk", go=[70, 0]), F("basket-baby", 1130, 830, 230, go=[70, 0], idle="walk", shadow=False)], [K("TO THE PALACE!", 960, 150, 120, "74:palace")], tr="slide", sfx=["swoosh_up", "sparkle@74:palace"])
S("75", "herod", [F("pharaoh-point", 480, 1050, 800, flip=False), F("basket-baby", 1330, 1010, 300, "pop", "75:food"), F("foe-rage", 960, 1130, 700, "fade", 0, op=.95, depth=.8)], [K("HE PAYS FOR IT", 960, 130, 120, "75:paying")], [], [], sfx=["coin@75:paying", "coin@75:paying+.2", "boing@75:food"])
S("76", "desert-road", [F("moses-lead", 760, 1040, 700, go=[85, 0], idle="walk")], [B("MOSES", 960, 160, 110, "76:Moses"), K("ALL OF THEM, FREE", 960, 320, 84, "76:nation")], [MO(24)], cam=dict(z=[1.08, 1.08], x=[60, -60], e="lin"), bgBright=[1.15, 1.15, 0], sfx=["hit@76:Moses", "crowd_shout@76:nation"])
CAL("77", done=3, X=[K("STILL ALIVE", 960, 990, 110, "77:alive")], cross=1, crossAt="77", sfx=["stamp", "stamp@77:doors", "stamp@77:open", "ding@77:alive"])
CAL("78", done=3, cross=1, zoom=4, zat="78", k=2.6, zd=1.6, glow=4, X=[RD("THE CLOSEST ONE", 960, 960, 110, "78:closer")], sfx=["riser"])
S("79", PAPER, [F("host-think", 520, 1100, 900, "left", 0)], [K("ALMOST NOBODY", 1310, 380, 104, "79:most"), K("KNOWS THIS STORY", 1310, 520, 88, "79:heard")], sfx=["whoosh_soft", "pop@79:heard"])

# ================================================================= ACT 5
S("80", "palace-dark", [F("foe-think", 560, 1070, 900, "fade", 0)], [B("DOOR FOUR", 1350, 200, 96, 0), Q("he knows more now", 1350, 340, 62, "80:lot")], tr="flash", sfx=["door_creak", "hit"])
S("81", "temple", [F("prophet", 960, 1060, 840, "up", 0, idle="talk", out="81:The+.0")], [K("ONE ROYAL FAMILY", 960, 120, 104, "81:royal", end="81:The")], [RAY(960, 300, .3)], sfx=["choir_swell"])
S("81:The", "temple", [F("david-harp", 960, 1060, 740, "pop", 0)], [B("KING DAVID", 960, 150, 104, "81:David")], [GL(960, 600, 800), MO(30)], sfx=["stamp@81:David"])
S("82", NIGHT, [F("people", 960, 1080, 700, kf=[dict(t="82:nation", op=.12)])], [], [STAR], [D("x", "82:nation", x=960, y=640, s=7)], sfx=["whip@82:nation"])
S("83", "bethlehem", [], [K("ONE HOUSE", 960, 200, 140, "83:one")], [DK(.62)], [D("lights", 0, p=[[960, 690, 90, "83:dark"]])], sfx=["click@83:dark", "thud@83:dark"])
S("84", PAPER, [F("host-stop", 480, 1100, 880, "left", 0)], [Q("", 0, 0, 1)], [], [D("check", items=[dict(t="HIS NAME IN THE TEXT?", at="84:name", ok=False), dict(t="HIS PLAN? WATCH.", at="84:fits", ok=True)], x=900, y=390, s=60, gap=190)], tr="blur", sfx=["stamp@84:name+.3", "ding@84:fits+.3"])
S("85", NIGHT, [F("soldier-torch", 960, 1070, 820, "up", 0, sil=True, out="85:grandmother"), F("athaliah-throne", 960, 1090, 960, "fade", "85:grandmother", sil=True)], [K("A SOLDIER?", 960, 130, 116, "85:soldier", end="85:grandmother"), RD("A GRANDMOTHER", 960, 130, 130, "85:grandmother")], [GL(960, 560, 800, c="rgba(210,60,30,.8)")], sfx=["heartbeat", "boom_low@85:grandmother"])
S("86", "herod", [F("athaliah-throne", 1230, 1090, 960)], [B("ATHALIAH", 480, 400, 116, "86:Athaliah")], [DK(.3), GL(1230, 560, 700, op=.5)], cam=dict(z=[1.2, 1.02]), tr="flash", sfx=["hit@86:Athaliah"])
S("87", "herod", [F("athaliah-throne", 1450, 1070, 800), F("princes", 640, 1050, 520, "left", "87:grandchildren")], [K("IN THE WAY", 700, 260, 130, "87:way")], [DK(.25)], [D("arrow", "87:way", p=[1230, 420, 860, 540], c="#ff4a33")], sfx=["whoosh_soft@87:grandchildren", "whip@87:way"])
V("88", "2 KINGS 11:1", "She arose and destroyed all the royal offspring.", [3, 7], None, [F("athaliah-point", 1580, 1130, 760, "right", 0), F("princes", 560, 1070, 400, "up", "88:royal", kf=[dict(t="88:offspring+.3", bright=.0)])], y=310)
S("89", "palace-dark", [F("princes", 960, 1030, 520, sil=True, kf=[dict(t=.55, op=.0)])], [Q("her own family", 960, 230, 88, "89:own")], [DK(.5)], cam=dict(z=[1.0, 1.15]), tr="black", sfx=["heartbeat"])
S("90", "palace-dark", [F("foe-back", 480, 1140, 980, depth=1.5)], [], [DK(.2), GL(1190, 560, 260)], cam=dict(z=[1.0, 1.25], x=[0, -100]), sfx=["wind_gust"])
S("91", "#17122f", [], [RD("EVERY LIGHT IS OUT", 960, 930, 110, "91:out")], [], [D("lights", 0, p=[[360 + (i % 5) * 300, 260 + (i // 5) * 300, 88, f"91:room+{.27 * i:.2f}"] for i in range(10)])], cam=dict(z=[1.0, 1.08]), sfx=[f"click@91:room+{.27 * i:.2f}" for i in range(0, 10, 1)])
S("92", "#050509", [F("david-harp", 400, 900, 420, kf=[dict(t="92:finished", bright=.25)])], [RD("FINISHED", 1240, 860, 150, "92:finished")], [], [D("line", 0, d="M620,640 L1060,640", w=16, c="#ffd23e", dur=.7), D("x", "92:finished", x=1140, y=640, s=3)], sfx=["thud@92:finished"])
S("93", "#050509", [], [], [], [D("check", items=[dict(t="NO KING", at="93:king", ok=False, mark=.12), dict(t="NO BETHLEHEM", at="93:Bethlehem", ok=False, mark=.12), dict(t="NO CHRISTMAS", at="93:Christmas", ok=False, mark=.12)], x=620, y=300, s=100, gap=230)], cam=dict(z=[1.0, 1.1]), sfx=["stamp@93:king", "stamp@93:Bethlehem", "boom_low@93:Christmas"])
S("94", "bedroom", [], [K("HE MISSED A DOOR", 960, 230, 124, "94:missed")], [GL(960, 760, 300)], cam=dict(z=[1.0, 1.35], y=[0, -40]), bgBlur=0, tr="fade", sfx=["door_creak", "riser"])
S("95", "bedroom", [F("jehosheba-hide", 960, 1050, 800, "fade", 0)], [Q("shhh...", 1400, 380, 100, "95:mouth")], [GL(960, 760, 420, op=.7)], [D("spot", 0, x=960, y=640, r=520, dur=.6)], sfx=["heartbeat@95:holding", "heartbeat@95:mouth"])
S("96", "bedroom", [F("jehosheba-hide", 620, 1060, 860)], [B("JEHOSHEBA", 1330, 330, 110, "96:Jehosheba"), Q("the baby: one year old", 1330, 480, 58, "96:one")], [GL(620, 700, 460, op=.6)], sfx=["stamp@96:Jehosheba"])
S("97", "palace-dark", [F("jehosheba-run", 420, 1040, 640, go=[230, 0], idle="run"), F("foe-hand", 1700, 900, 520, "right", "97:bodies", shadow=False)], [RD("SHE STOLE HIM", 960, 160, 130, "97:stole")], [], cam=dict(z=[1.15, 1.15], x=[110, -110], e="lin"), sfx=["whip@97:stole", "swoosh_up", "riser@97:out"])
S("98", NIGHT, [F("athaliah-throne", 960, 560, 520, "drop", "98:right-.35"), F("joash-play", 960, 1060, 400, "pop", "98:hid")], [], [], [D("count", "98:six-.2", **{"from": 0, "to": 6, "dur": 1.0, "x": 330, "y": 480, "s": 300}), dict(k="line", at="98:right", d="M620,585 L1300,585", w=14, c="#ff4a33", dur=.4)], panels=[dict(x0=0, x1=1920, bg=bgf("temple"))], sfx=["tick@98:six", "tick@98:six+.3", "whip@98:right-.35"])
S("99", "temple", [F("joash-play", 960, 1040, 640)], [K("ALL OF CHRISTMAS", 960, 150, 116, "99:Christmas"), Q("one quiet boy", 960, 280, 70, "99:quiet")], [GL(960, 740, 420)], [D("spot", 0, x=960, y=720, r=460, dur=.5)], cam=dict(z=[1.0, 1.25], y=[0, -50]), sfx=["magic@99:Christmas"])
S("100", "temple", [F("joash-play", 640, 1040, 560, idle="shiver"), F("foe-peek", 1450, 1110, 640, "up", "100:wrong")], [BU("WAAAH!", 800, 300, 84, "100:cried", end="100:gone"), RD("GONE", 1400, 260, 150, "100:gone")], [DK(.55)], [], sfx=["riser", "hit@100:gone"])
S("101", "temple", [F("joash-play", 960, 1050, 760)], [B("JOASH", 960, 150, 130, "101:Joash")], [RAY(960, 420, .35)], sfx=["stamp@101:Joash"])
S("102", "temple", [F("joash-play", 960, 1040, 560, out="102:crown"), F("joash-crown", 960, 1010, 640, "pop", "102:crown", idle="cheer"), F("crowd-back", 960, 1110, 330, "up", "102:put", shadow=False, blur=2)], [K("7 YEARS OLD", 960, 130, 110, "102:seven", end="102:crown"), K("KING!", 960, 130, 180, "102:crown")], [RAY(960, 420, .6), MO(50)], shake=["102:crown"], tr="flash", sfx=["choir_swell", "crowd_shout@102:crown", "hit@102:crown"])
S("103", PAPER, [F("host-explain", 420, 1100, 860, "left", 0)], [K("JEHOSHEBA?", 1240, 230, 110, "103:Jehosheba")], [], [D("comment", "103:comments", x=1240, y=640, text="I never heard of her!")], sfx=["pop@103:comments", "typing@103:Had"])
S("104", "temple", [F("jehosheba-hide", 480, 1050, 640), F("joash-crown", 1440, 1040, 600, "pop", "104:king")], [K("ONE BRAVE WOMAN", 960, 140, 104, 0)], [GL(960, 640, 800)], [D("arrow", "104:family", p=[740, 640, 1230, 660], c="#ffb02e")], sfx=["whoosh_soft@104:family", "ding@104:king"])
S("105", "temple", [F("david-harp", 480, 1050, 700)], [K("A LAMP", 1330, 200, 130, "105:lamp"), TAG("2 Chronicles 21:7", "105:lamp")], [DK(.45)], [D("flame", "105:lamp", x=1330, y=800, s=3.4)], sfx=["flame_whoosh@105:lamp"])
S("106", "#050509", [], [K("ONE SPARK", 960, 850, 130, "106:one")], [], [D("flame", 0, x=960, y=600, s=.7)], cam=dict(z=[1.0, 1.5], y=[0, -20]), tr="fade", sfx=["magic@106:spark"])

# ================================================================= ACT 6
CAL("107", open_=5, oat="107:five", done=4, cross=1, zoom=5, zat=0, k=4.2, zd=.7, sfx=["whip", "door_creak@107:five"], glow=5)
S("108", "persia", [F("people", 960, 1070, 560, "up", 0)], [B("PERSIA", 960, 180, 120, "108:Persia")], tr="flash", sfx=["whip", "hit@108:Persia"])
S("109", "persia", [F("haman-letter", 640, 1070, 900, "left", 0)], [RD("HAMAN", 1330, 260, 160, "109:Haman")], sfx=["whip", "stamp@109:Haman"])
S("109:gets", "persia", [F("persian-king", 1180, 1070, 860, "right", 0), F("haman-letter", 460, 1070, 760)], [B("SIGNED", 1180, 170, 120, "109:sign")], shake=["109:sign"], sfx=["stamp@109:sign"])
S("110", "map", [F("courier", 260, 760, 330, "left", 0, go=[420, 0], idle="run", shadow=False)], [K("EVERY CORNER", 960, 960, 116, "110:every")], [], [D("map", "110:out", pts=[[960, 520], [430, 300]], dur=.7, pins=[]), D("map", "110:out", pts=[[960, 520], [1500, 270]], dur=.8, pins=[]), D("map", "110:every", pts=[[960, 520], [360, 780]], dur=.7, pins=[]), D("map", "110:every", pts=[[960, 520], [1560, 800]], dur=.7, pins=[dict(x=960, y=520, at=0), dict(x=430, y=300, at="110:corner"), dict(x=1500, y=270, at="110:corner+.1"), dict(x=360, y=780, at="110:corner+.2"), dict(x=1560, y=800, at="110:corner+.3")])], bgBlur=0, sfx=["whip", "pop@110:corner", "pop@110:corner+.2"])
V("110:with", "ESTHER 3:13", "...to destroy, to kill, and to cause to perish, all Jews, both young and old, little children and women, in one day...", [9, 10], None, [F("haman-letter", 1660, 1160, 620, "right", 0)], cols=44, s=54, y=370, skip=3)
S("111", NIGHT, [F("people", 960, 1090, 760, "up", 0, idle="shiver")], [RD("EVERYONE", 960, 180, 190, "111:everyone")], [GL(960, 500, 900, c="rgba(210,20,20,.8)")], shake=["111:everyone"], sfx=["boom_low@111:everyone"])
S("112", "#7d1016", [], [B("ONE DATE", 960, 170, 96, "112:one"), RD("THE PROMISE DIES", 960, 930, 100, "112:dies")], [], [D("clock", 0, x=960, y=530, s=1.35, v=140)], sfx=["tick", "tick@112:date", "tick@112:calendar", "thud@112:dies"])
S("113", "persia", [F("esther", 960, 1080, 780, "fade", 0, sil=True, out="113:who"), F("esther", 960, 1080, 780, "fade", "113:who")], [K("WHO IS SHE?", 960, 130, 130, "113:nobody")], [RAY(960, 460, .4)], sfx=["magic", "ding@113:who"])
S("114", "persia", [F("esther", 1250, 1080, 780), F("persian-king", 480, 1070, 720, "left", "114:risks")], [B("ESTHER", 1250, 120, 100, "114:Esther"), BU("My king, please...", 900, 300, 54, "114:speak")], sfx=["stamp@114:Esther", "heartbeat@114:risks", "pop@114:speak"])
S("115", "persia", [F("haman-letter", 1000, 1070, 760, kf=[dict(t="115:dies", rot=80, y=1090, bright=.6)])], [K("THE LETTER FAILS", 960, 140, 100, "115:fails")], [], [D("x", "115:fails", x=1175, y=520, s=3.4, end="115:dies")], sfx=["glass@115:fails", "thud@115:dies"])
CAL("116", done=5, cross=1, X=[K("HE CAN STILL COME", 960, 990, 96, "116:still")], tr="slide", sfx=["stamp", "ding@116:still"])
S("117", "heaven", [], [Q("...", 960, 470, 150, "117:quiet")], [dict(k="dark", at="117:quiet", dur=1.4, op=.88)], cam=dict(z=[1.12, 1.0]), tr="fade", sfx=["wind_gust"])
S("118", NIGHT, [], [Q("years of silence", 960, 760, 74, "118:no")], [STAR], [D("count", 0, **{"from": 0, "to": 400, "dur": 1.8, "x": 960, "y": 480, "s": 330})], sfx=["tick", "tick@118:hundred", "tick@118:years"])
S("119", "herod", [F("foe-laugh", 960, 1090, 820, "up", 0)], [Q("he can relax", 960, 150, 84, "119:relax")], [DK(.4)], sfx=["swoosh_up"])
S("120", NIGHT, [], [K("FORGOTTEN?", 960, 520, 170, "120:forgotten")], [STAR], [D("dawn", "120:forgotten+.6", x=960, y=230, dur=2.0, op=.5, z="back")], cam=dict(z=[1.0, 1.14]), sfx=["riser@120:forgotten"])

# ================================================================= ACT 7
S("121", "sheepfield", [F("shepherds", 960, 1070, 520)], [], [RAY(960, 330, .7, at="121:exploded")], cam=dict(z=[1.0, 1.15]), bgBlur=0, bgBright=[.42, 1.1, "121:exploded"], shake=["121:exploded"], tr="black", sfx=["riser", "thunder@121:exploded", "choir_swell@121:exploded"])
S("122", "sheepfield", [F("gabriel", 480, 1010, 860, "drop", 0, idle="float", shadow=False)], [BU("Born to you today,", 1330, 260, 58, "122:born"), BU("in David's city,", 1330, 420, 58, "122:David"), BU("a Savior!", 1330, 580, 76, "122:Savior"), TAG("Luke 2:11")], [RAY(480, 420, .7), MO(50)], sfx=["choir_swell", "pop@122:born", "pop@122:David", "ding@122:Savior"])
S("123", "bethlehem", [], [], [DK(.35)], [D("check", items=[dict(t="PALACE", at="123:palace", ok=False, mark=.1), dict(t="ARMY", at="123:army", ok=False, mark=.1), dict(t="GUARDS", at="123:guards", ok=False, mark=.1)], x=720, y=320, s=100, gap=215)], sfx=["stamp@123:palace", "stamp@123:army", "stamp@123:guards"])
S("124", "stable", [F("mary-sit", 540, 1000, 540, "left", "124:mother"), F("joseph-staff", 1420, 1010, 720, "right", "124:carpenter"), F("baby-trough", 970, 1010, 350, "pop", "124:feeding", idle="none")], [], [GL(960, 800, 640), MO(36)], bgBlur=2, sfx=["whoosh_soft@124:mother", "whoosh_soft@124:carpenter", "sparkle@124:feeding"])
S("125", NIGHT, [F("eve-stand", 480, 1040, 680), F("baby-trough", 1440, 1010, 380, "pop", "125:child", idle="none")], [K("THE CHILD", 960, 150, 130, "125:child")], panels=[dict(x0=0, x1=960, bg=bgf("garden")), dict(x0=960, x1=1920, bg=bgf("stable"), at="125:child", up=1)], dev=[D("arrow", "125:garden", p=[700, 560, 1220, 700], c="#ffb02e")], sfx=["whip@125:child", "whoosh_soft@125:garden"])
S("126", "stable", [F("baby-trough", 1300, 980, 260, idle="none"), F("foe-back", 430, 1130, 920, depth=1.5)], [B("HUNTED SINCE PAGE 3", 1230, 220, 70, "126:page")], [GL(1300, 850, 420)], cam=dict(z=[1.0, 1.2], x=[0, -110]), bgBlur=4, bgBright=[.5, .5, 0], sfx=["heartbeat", "heartbeat@126:page"])
S("127", "stable", [F("baby-trough", 960, 940, 170, idle="none")], [Q("so small", 960, 520, 84, "127:small")], [GL(960, 870, 330)], cam=dict(z=[1.9, 1.0], y=[-280, 0]), bgBright=[.7, .5, 0], sfx=["magic"])
S("128", "#7d1016", [F("foe-rage", 960, 1090, 1040, "up", 0, cloth=1.7)], [RD("NOW", 960, 930, 220, "128:wait")], [RAY(960, 500, .3, c="#ff8a6a")], shake=["128:wait"], tr="flash", sfx=["thunder", "hit@128:wait"])
S("129", "herod", [F("foe-loom", 960, 1000, 960, "fade", "129:king"), F("herod-smile", 960, 1060, 620, "up", 0)], [B("HEROD", 1520, 260, 110, "129:king")], [], [dict(k="strings", at="129:easy", dur=.3, to=[[770, 830, 890, 640], [1150, 830, 1030, 640]])][:0], sfx=["swoosh_up", "whip@129:easy"])
S("130", "#4a2c1d", [F("herod-rage", 420, 1090, 860)], [RD("HIS OWN SONS", 1260, 930, 110, "130:sons")], [], [D("photo", "130:killed", x=1010, y=430, w=430, hh=430, rot=-5, bg=bgf("herod"), figs=[fig("joash-crown", 50, 84)], x_at="130:sons"), D("photo", "130:own", x=1520, y=450, w=430, hh=430, rot=6, bg=bgf("herod"), figs=[fig("joash-play", 50, 74)], x_at="130:sons+.15")], sfx=["paper_snap@130:killed", "paper_snap@130:own", "hit@130:sons"])
S("131", "herod", [F("wise-men", 620, 1040, 560, "left", 0), F("herod-smile", 1520, 1050, 760)], [BU("Where is the new king?", 700, 250, 58, "131:where")], sfx=["whoosh_soft", "pop@131:where"])
S("131:Herod", "herod", [F("herod-smile", 960, 1650, 1700)], [Q("he smiles", 330, 260, 84, "131:smiles")], [DK(.35)], cam=dict(z=[1.0, 1.15], y=[0, 20]), sfx=["riser"])
S("132", "herod", [F("foe-loom", 1330, 1040, 960, "fade", "132:worship", op=.9), F("herod-smile", 1280, 1060, 700)], [BU("Find the child...", 560, 260, 60, "132:find"), BU("so I can worship him too.", 560, 430, 54, "132:worship"), RD("LIE", 560, 660, 190, "132:too")], sfx=["pop@132:find", "pop@132:worship", "stamp@132:too"])
S("133", "map", [F("wise-camels", 1480, 760, 330, go=[-170, -30], idle="walk", shadow=False)], [K("ANOTHER ROAD", 960, 950, 120, "133:another")], [], [D("map", 0, pts=[[1500, 700], [1150, 560], [820, 640], [420, 380]], dur=1.8, pins=[dict(x=1500, y=700, at=0), dict(x=420, y=380, at="133:road")])], bgBlur=0, sfx=["whoosh_soft", "pop@133:road"])
S("134", "herod", [F("herod-rage", 960, 1100, 1040, "up", 0, idle="shiver")], [RD("RAGE", 960, 940, 210, "134:control")], [DK(.2, c="#7d1016"), RAY(960, 460, .3, c="#ff8a6a")], shake=["134:loses", "134:control"], tr="flash", sfx=["thunder@134:loses", "hit@134:control"])
S("135", "bethlehem", [F("soldiers-march", 620, 1050, 560, go=[130, 0], idle="march")], [], [DK(.45, c="#2a0710")], cam=dict(z=[1.1, 1.1], x=[60, -60], e="lin"), sfx=["thud", "thud@135:out", "thud@135:and"], short=1.4)
V("135:killed-.35", "MATTHEW 2:16", "...killed all the male children who were in Bethlehem and in all the surrounding countryside, from two years old and under...", [0, 4], None, [], cols=42, s=54, y=420, skip=4, tr="fade", sfx=[])
S("136", "bethlehem", [F("soldier-torch", 1500, 1050, 640, sil=True)], [Q("we never sing about that part", 860, 330, 64, "136:never")], [DK(.6)], tr="fade", cam=dict(z=[1.0, 1.1]))
S("137", "bethlehem", [F("mothers-cry", 960, 1040, 560, "fade", 0, idle="sob")], [], [DK(.55)], [D("spot", 0, x=960, y=820, r=620, dur=.8)], cam=dict(z=[1.0, 1.18], y=[0, -40]), sfx=["heartbeat@137:never"])
S("138", NIGHT, [F("mothers-cry", 480, 1010, 380, idle="sob"), F("mothers-cry", 1440, 1010, 380, "up", "138:again", flip=True, idle="sob")], [B("EGYPT", 480, 160, 80, "138:Egypt"), B("BETHLEHEM", 1440, 160, 80, "138:again")], panels=[dict(x0=0, x1=960, bg=bgf("nile"), f="brightness(.55)"), dict(x0=960, x1=1920, bg=bgf("bethlehem"), f="brightness(.55)", at="138:again", up=1)], sfx=["thud@138:Egypt", "thud@138:again"])
S("139", "bethlehem", [F("foe-search", 560, 1070, 860, go=[105, 0], idle="walk")], [Q("looking for one body", 1250, 250, 66, "139:one")], [DK(.6)], [D("spot", 0, x=1050, y=850, r=420, dur=.4)], cam=dict(z=[1.08, 1.08], x=[50, -70], e="lin"), sfx=["wind_gust"])
S("140", "bethlehem", [F("foe-search", 960, 1080, 860, idle="shiver")], [K("NOT THERE", 960, 180, 160, "140:didn't")], [DK(.4)], [D("qs", "140:find", x=960, y=420, w=1500, hh=300, n=8)], sfx=["boing@140:didn't"])
S("141", "bedroom", [F("joseph-sleep", 960, 1000, 380), F("gabriel", 1330, 760, 620, "fade", "141:angel", idle="float", shadow=False, op=.95)], [B("BEFORE THE SOLDIERS", 560, 170, 70, "141:before")], [RAY(1330, 420, .6, at="141:angel"), GL(1330, 460, 520, at="141:angel", c="rgba(255,250,220,.9)")], tr="fade", sfx=["choir_swell@141:angel"])
S("142", "bedroom", [F("joseph-sleep", 480, 1030, 330), F("gabriel", 480, 700, 560, idle="float", shadow=False)], [BU("Arise! Take the child", 1310, 260, 62, "142:arise"), BU("and his mother,", 1310, 420, 62, "142:mother"), BU("and flee into Egypt!", 1310, 580, 62, "142:flee"), TAG("Matthew 2:13")], [RAY(480, 400, .6)], sfx=["pop@142:arise", "pop@142:mother", "pop@142:flee"])
S("143", "desert-road", [F("family-donkey", 520, 1010, 600, go=[110, 0], idle="walk")], [K("EGYPT!", 960, 230, 210, "143")], [MO(20, "#fff")], cam=dict(z=[1.12, 1.12], x=[70, -40], e="lin"), bgBlur=0, tr="flash", sfx=["hit", "swoosh_up"])
S("144", "nile", [F("foe-loom", 960, 1130, 900, "up", 0, op=.95), F("basket-baby", 960, 1010, 260, idle="float", shadow=False)], [RD("THE SAME RIVER", 960, 140, 116, "144:once")], [DK(.35)], sfx=["riser", "thud@144:drown"])
S("145", "nile", [F("family-donkey", 960, 1040, 640, idle="walk"), F("foe-small", 1760, 660, 170, "fade", "145:hid")], [K("HIDDEN IN PLAIN SIGHT", 960, 150, 100, "145:hid")], [RAY(960, 300, .5), MO(40)], tr="slide", sfx=["ding@145:hid", "choir_swell"])
CAL("146", done=6, cross=1, crossAt="146", X=[K("MISSED. EVERY TIME.", 960, 990, 100, "146:missed")], tr="slide", sfx=[f"stamp@146+{.14 * i + .1:.2f}" for i in range(6)])
CAL("147", done=6, cross=1, zoom=7, zat="147:door-.4", k=2.9, zd=1.2, leak=1, rattle="147:seven", X=[RD("DOOR SEVEN?", 960, 970, 130, "147:seven")], sfx=["riser", "click@147:seven", "click@147:seven+.3", "boom_low@147:seven"])

# ================================================================= ACT 8
S("148", "street", [F("baby-trough", 480, 1010, 300, idle="none", out="148:grew"), F("jesus-walk", 960, 1060, 770, "fade", "148:grew", idle="walk")], [K("HE GREW UP", 960, 130, 130, "148:grew")], [RAY(960, 400, .35)], tr="flash", sfx=["magic@148:grew"])
S("149", "#160508", [F("foe-think", 960, 1090, 980)], [RD("HIS MISTAKE", 960, 930, 140, "149:mistake")], cam=dict(z=[1.0, 1.25]), sfx=["riser", "hit@149:mistake"])
S("150", "#4a2c1d", [], [K("STOP THE CHILD FROM COMING", 960, 960, 78, "150:stop")], [], [D("photo", .0, x=420, y=430, w=500, rot=-6, bg=bgf("field"), figs=[fig("cain-abel", 50, 88)], x_at="150:trying"), D("photo", .12, x=960, y=410, w=500, rot=2, bg=bgf("nile"), figs=[fig("basket-baby", 50, 50)], x_at="150:stop"), D("photo", .24, x=1500, y=430, w=500, rot=6, bg=bgf("palace-dark"), figs=[fig("jehosheba-hide", 50, 88)], x_at="150:child")], sfx=["paper_snap", "stamp@150:trying", "stamp@150:stop", "stamp@150:child"])
S("151", "street", [F("jesus-walk", 640, 1060, 720, go=[80, 0], idle="walk"), F("foe-peek", 1570, 1110, 560, "up", "151:grown"), F("crowd-back", 960, 1130, 260, blur=3, shadow=False, depth=1.4)], [K("NO GUARDS", 960, 160, 140, "151:no")], cam=dict(z=[1.08, 1.08], x=[50, -50], e="lin"), sfx=["whoosh_soft", "pop@151:no"])
S("152", "herod", [F("foe-loom", 960, 740, 760), F("pharaoh-point", 430, 1020, 390, kf=[dict(t="152:kings", y=1700, rot=-60)]), F("athaliah-throne", 960, 1020, 390, kf=[dict(t="152:kings+.12", y=1700, rot=40)]), F("herod-rage", 1480, 1020, 390, kf=[dict(t="152:kings+.24", y=1700, rot=70)])], [B("NO MORE KINGS", 960, 930, 96, "152:far")], [dict(k="strings", at=0, dur=.1, end="152:kings", to=[[735, 560, 430, 650], [960, 600, 960, 655], [1175, 560, 1480, 650]], front="in")], bgBright=[.6, .6, 0], sfx=["whip@152:kings", "thud@152:kings+.4"])
S("153", "upper-room", [F("disciples-table", 960, 1060, 560), F("foe-peek", 960, 560, 420, "up", "153:inside", depth=.9)], [K("INSIDE THE CIRCLE", 960, 110, 100, "153:inside")], [GL(960, 760, 800)], sfx=["riser", "heartbeat@153:circle"])
V("154", "JOHN 13:27", "...Satan entered into him.", [0, 1], None, [F("judas-bag", 960, 1130, 680, "up", "154:into")], y=290, s=74, skip=0, sfx=["page_turn", "boom_low@154:entered"])
S("155", "upper-room", [F("foe-loom", 960, 1140, 1080, "fade", "155:Judas"), F("judas-bag", 960, 1070, 760)], [B("JUDAS", 960, 110, 120, "155:Judas"), Q("one of the twelve", 1470, 420, 58, "155:one")], [DK(.45)], sfx=["stamp@155:Judas", "coin@155:one"])
S("156", NIGHT, [F("foe-laugh", 1430, 1080, 960)], [], [STAR, GL(1430, 560, 700, c="rgba(210,20,20,.7)")], [D("check", items=[dict(t="THE ARREST", at="157:arrest", ok=True, mark=.2), dict(t="THE LIES", at="157:lies", ok=True, mark=.2), dict(t="THE CROWD", at="157:crowd", ok=True, mark=.2)], x=380, y=350, s=88, gap=200)], sfx=["hit@156:everything", "ding@157:arrest", "ding@157:lies", "ding@157:crowd"])
S("158", "herod", [F("jesus-bound", 1330, 1060, 840), F("crowd-shout", 620, 1130, 480, "up", 0, idle="cheer")], [BU("This is your hour,", 640, 210, 56, "158:this"), BU("and the power of darkness.", 640, 370, 54, "158:power"), TAG("Luke 22:53", "158:this")], [dict(k="dark", at="158:darkness", dur=.8, op=.7)], sfx=["crowd_shout", "pop@158:this", "pop@158:power"])
S("159", "golgotha", [F("jesus-cross", 960, 1060, 920, "fade", 0, idle="none", shadow=False)], [], [GL(960, 900, 700, c="rgba(255,120,60,.4)")], shake=["159:nailed", "159:cross"], bgBlur=1, bgBright=[1.5, 1.3, 0], tr="black", sfx=["hammer_clang@159:nailed", "hammer_clang@159:cross"])
S("160", "golgotha", [F("jesus-cross", 960, 1060, 760, idle="none", shadow=False), F("crowd-back", 960, 1120, 260, blur=2, shadow=False)], [Q("the middle of the day", 960, 160, 66, "160:middle")], [dict(k="dark", at="160:black", dur=.7, op=.7, c="#020208")], cam=dict(z=[1.0, 1.08]), bgBright=[2.0, 1.0, "160:black"], sfx=["thunder@160:black"])
S("161", "#020208", [F("jesus-cross", 960, 1040, 820, idle="none", shadow=False, kf=[dict(t="161:breathing", bright=.35)])], [], [], [D("flame", 0, x=300, y=900, s=1.4, out="161:stopped")], cam=dict(z=[1.0, 1.1], e="lin"), tr="fade", sfx=["whoosh_soft@161:stopped"])
CAL("162", open_=7, oat="162:seven", done=6, zoom=7, zat=0, k=2.9, zd=.1, leak=1, X=[RD("HE DID IT", 960, 970, 160, "162:done")], tr="black", sfx=["door_creak@162:seven", "boom_low@162:done"])
S("163", "#7d1016", [F("foe-laugh", 960, 1090, 830, "up", 0)], [RD("FINALLY", 960, 125, 160, "163:finally")], [RAY(960, 500, .3, c="#ff8a6a")], cam=dict(z=[1.0, 1.2]), sfx=["thunder"])
S("164", "garden", [F("host-stop", 960, 1090, 760, "up", 0)], [K("GO BACK", 960, 140, 160, "164:back")], [MO(20, "#fff")], cam=dict(z=[1.5, 1.0]), tr="slide", sfx=["whip", "swoosh_up@164:back"])
S("165", PAPER, [F("heel-serpent", 960, 1100, 840, "drop", 0, idle="none", shadow=False)], [K("THAT ONE SENTENCE", 960, 200, 110, "165:one"), Q("", 0, 0, 1)], sfx=["page_turn"])
V("166", "GENESIS 3:15", "You will bruise his heel.", [2, 4], None, [F("jesus-cross", 1590, 1110, 700, "fade", "166:heel", idle="none", shadow=False)], y=380, s=84, tr="fade", sfx=["thud@166:heel"])
S("167", NIGHT, [F("god-hand", 520, 640, 620, "drop", "167:God", shadow=False, idle="float"), F("foe-small", 1330, 1050, 460, idle="shiver")], [K("GOD TOLD HIM", 1200, 230, 124, "167:told")], [STAR, RAY(520, 100, .5)], sfx=["choir_swell", "hit@167:told"])
S("168", "garden", [F("adam-eve-hide", 1440, 1040, 480), F("foe-small", 620, 1050, 420, idle="shiver")], [B("ON DAY ONE", 960, 180, 110, "168:very")], [RAY(960, 0, .5)], sfx=["ding@168:very"])
S("169", PAPER, [], [Q("", 0, 0, 1), RD("HEEL", 620, 470, 210, "169:heel"), K("...", 960, 470, 170, "169:end"), B("NOT THE END", 960, 760, 96, "169:never")], sfx=["pop@169:heel", "stamp@169:never"])
S("170", "#7d1016", [F("heel-serpent", 960, 1100, 980, "drop", "170:bruise-.2", shadow=False, idle="none")], [K("YOUR HEAD!", 960, 140, 180, "170:head")], [RAY(960, 600, .4, c="#ffb8a0")], shake=["170:bruise", "170:head"], tr="flash", sfx=["thud@170:bruise", "boom_low@170:head", "glass@170:head"])
S("171", "golgotha", [F("foe-small", 960, 1060, 330, idle="shiver"), F("jesus-cross", 960, 900, 800, idle="none", shadow=False)], [K("NOT HIS VICTORY", 960, 120, 104, "171:victory")], [dict(k="rays", x=960, y=480, op=.75, at="171:place")], bgBright=[.7, 1.8, "171:place"], cam=dict(z=[1.14, 1.0]), sfx=["choir_swell@171:place"])
V("172:through-.4", "HEBREWS 2:14", "...that through death he might bring to nothing him who had the power of death, that is, the devil.", [1, 2], None, [F("foe-small", 1610, 1060, 380, "right", "172:devil", idle="shiver")], cols=40, s=58, y=370, skip=1)
S("173", "#020208", [F("jesus-cross", 960, 1050, 860, idle="none", shadow=False)], [K("THROUGH DEATH", 960, 940, 140, 0)], [], [D("dawn", 0, x=960, y=480, dur=2.0, z="back")], tr="fade", sfx=["choir_swell"])
S("174", NIGHT, [F("foe-small", 560, 1050, 620, idle="shiver")], [K("WHAT HE WANTED MOST", 1200, 260, 76, "174:wanted"), RD("BEAT HIM", 1300, 480, 170, "174:beat")], [STAR], [D("crack", "174:beat", z="front")], shake=["174:beat"], sfx=["riser", "glass@174:beat"])
V("175:they", "1 CORINTHIANS 2:8", "...they wouldn't have crucified the Lord of glory.", [1, 3], None, [F("foe-think", 330, 1150, 640, "left", 0)], y=320, s=66, skip=0)
S("176", "#7d1016", [F("foe-small", 960, 1070, 700, idle="shiver")], [K("THEY DIDN'T KNOW", 960, 150, 124, "176:didn't")], [], [D("qs", "176:know", x=960, y=420, w=1600, hh=300, n=9)], sfx=["boing@176:didn't"])
S("177", "tomb", [F("jesus-risen", 960, 1070, 760, "fade", "177:moved", shadow=True)], [K("DAY THREE", 960, 130, 150, "177:third")], [RAY(960, 560, .8, at="177:moved"), MO(60)], [D("dawn", "177:stone", x=960, y=620, dur=1.4, z="back")], cam=dict(z=[1.0, 1.18]), bgBright=[.35, 1.15, "177:stone"], shake=["177:stone"], tr="black", sfx=["stone_roll@177:stone", "choir_swell@177:moved", "crowd_shout@177:moved"])

# ================================================================= ACT 9
S("178", "stable", [F("baby-trough", 960, 780, 340, idle="none"), F("foe-peek", 960, 1100, 440, "up", 0, idle="shiver")], [K("SO WHY?", 960, 190, 170, "178:why")], [GL(960, 640, 560)], tr="fade", sfx=["pop@178:why"])
S("179", "#4a2c1d", [F("host-explain", 330, 1100, 800)], [K("ALL THIS TO STOP ONE BIRTH", 1200, 980, 60, "179:stop")], [], [D("photo", "179:look", x=880, y=260, w=400, rot=-5, bg=bgf("field"), figs=[fig("cain-abel", 50, 88)]), D("photo", "179:look+.2", x=1420, y=250, w=400, rot=4, bg=bgf("nile"), figs=[fig("pharaoh-point", 50, 88)]), D("photo", "179:everything", x=880, y=680, w=400, rot=5, bg=bgf("palace-dark"), figs=[fig("athaliah-point", 50, 92)]), D("photo", "179:everything+.2", x=1420, y=680, w=400, rot=-4, bg=bgf("herod"), figs=[fig("herod-rage", 50, 92)])], sfx=["paper_snap@179:look", "paper_snap@179:look+.2", "paper_snap@179:everything", "paper_snap@179:everything+.2"])
S("180", "stable", [F("mary-baby", 960, 1070, 900)], [Q("", 0, 0, 1)], [GL(1010, 560, 480), MO(40)], cam=dict(z=[1.0, 1.35], y=[0, 110]), sfx=["magic"])
S("182", "street", [F("jesus-teach", 960, 1070, 880, "fade", 0)], [K("WHAT HE CAME TO DO", 960, 120, 100, "182:came")], [RAY(960, 420, .5), MO(40)], tr="fade", sfx=["choir_swell"])
S("183", "garden", [F("adam-eve-hide", 1330, 1040, 600), F("jesus-teach", 540, 1070, 760, "left", "183:back")], [K("TO TAKE THEM BACK", 960, 130, 104, "183:back")], [RAY(540, 400, .5)], sfx=["whoosh_soft@183:back"])
S("184", "heaven", [F("cain-alone", 400, 1040, 620, "pop", "184:brother"), F("mother-basket", 960, 1040, 560, "pop", "184:mother"), F("joash-play", 1500, 1040, 480, "pop", "184:boy")], [], [RAY(960, 300, .5)], sfx=["pop@184:brother", "pop@184:mother", "pop@184:boy"])
S("185", "heaven", [F("viewer", 960, 1090, 800, "up", 0)], [K("AND YOU", 960, 130, 180, "185:you")], [RAY(960, 420, .8), MO(60)], shake=[], tr="flash", sfx=["hit@185:you", "choir_swell"])
S("186", "living-room", [F("viewer", 420, 1080, 760, "left", 0), F("mary-sit", 1010, 880, 190, "pop", "186:scene", shadow=False), F("joseph-staff", 1290, 880, 250, "pop", "186:animals", shadow=False), F("baby-trough", 1150, 880, 130, "pop", "186:straw", shadow=False, idle="none")], [], [GL(1150, 800, 330), MO(40, "#fff")], cam=dict(z=[1.0, 1.3], x=[0, -130], y=[0, -90]), bgBlur=1, tr="fade", sfx=["sparkle@186:scene", "pop@186:animals", "pop@186:straw"])
S("187", "stable", [F("mary-sit", 560, 985, 500), F("joseph-staff", 1400, 1000, 690), F("baby-trough", 965, 1005, 330, idle="none")], [K("NOT A QUIET PICTURE", 960, 170, 110, "187:quiet")], [GL(960, 800, 620), MO(30)], bgBlur=2, sfx=["heartbeat@187:isn't"])
S("188", NIGHT, [F("foe-rage", 480, 1090, 900), F("baby-trough", 1440, 1000, 420, "pop", "188:front", idle="none")], [K("THE FRONT LINE", 960, 130, 130, "188:front")], panels=[dict(x0=0, x1=960, color="#7d1016"), dict(x0=960, x1=1920, bg=bgf("stable"), at="188:front", up=1)], shake=["188:war"], sfx=["whip@188:front", "thunder@188:war"])
S("189", "stable", [F("foe-loom", 960, 1180, 1120, cloth=1.4), F("baby-trough", 960, 1010, 300, idle="none")], [], [GL(960, 870, 480)], cam=dict(z=[1.0, 1.1]), bgBright=[.4, .4, 0], sfx=["boom_low", "heartbeat@189:cradle"])
S("190", "stable", [F("foe-small", 960, 1040, 900, kf=[dict(t="190:baby", h=120, y=1040, x=1640), dict(t="190:won", op=0)]), F("baby-trough", 960, 1010, 380, idle="none")], [K("THE BABY WON", 960, 220, 190, "190:won")], [RAY(960, 820, .8, at="190:baby"), GL(960, 820, 800), MO(80)], [D("dawn", "190:baby", x=960, y=850, dur=1.6, z="back")], cam=dict(z=[1.12, 1.0]), bgBright=[.4, 1.2, "190:baby"], shake=["190:won"], tr="flash", sfx=["choir_swell@190:baby", "crowd_shout@190:won", "hit@190:won"])
S("191", "bethlehem", [F("viewer", 420, 1080, 820, "left", 0)], [K("WOULD YOU HAVE KNOWN?", 1200, 240, 78, "191:known")], [MO(30, "#fff")], [D("comment", "191:known", x=1240, y=640, text="Honestly... I think I would...")], sfx=["pop@191:known", "typing@191:known+.5"])
S("192", NIGHT, [F("host-explain", 420, 1100, 820, "left", 0)], [K("WHY DID SATAN FALL?", 1240, 180, 82, "192:why"), Q("watch this next", 1240, 960, 56, "192:waiting")], [STAR], [D("photo", "192:know", x=1240, y=580, w=780, hh=560, rot=0, bg=bgf("heaven"), figs=[fig("foe-back", 50, 96)]), D("line", "192:why", d="M860,270 L1640,270 L1640,890 L860,890 L860,250", w=14, c="#ffb02e", dur=1.0)], sfx=["whoosh_soft", "ding@192:waiting"])

# ================================================================= times
def main():
    TOT = W["total"]; st = [max(0, T(s["at"]) - (0 if i == 0 else .07)) for i, s in enumerate(SH)]; st[0] = 0; out = []; sfx = []
    for i in range(len(st) - 1): assert st[i + 1] > st[i] + .45, (SH[i]["at"], SH[i + 1]["at"], st[i + 1] - st[i])
    def R(v, t0, key=None):
        if isinstance(v, str) and key in ("at", "end", "out", "x_at", "mark", "t", "rattle", "crossAt", "bw") and re.match(r"^\d+(:[\w']+)?([+-][\d.]+)?$", v): return round(max(0, T(v) - t0), 3)
        if isinstance(v, dict): return {k: R(q, t0, k) for k, q in v.items()}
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
