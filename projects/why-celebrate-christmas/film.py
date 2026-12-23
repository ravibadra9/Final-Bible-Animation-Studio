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
    S(at, PAPER, L, tr=k.pop("tr", "slide"), sfx=sfx, cam=dict(z=[1.0, 1.05]), verse=dict(ref=ref.upper(), text=text, hl=hl, line=int(re.match(r"\d+", at)[0]), **k))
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
# ================================================================= ACT 1
S("0", "colonial-room", [F("family-hide", 960, 1060, 700)], [RD("HIDE THE DINNER!", 900, 150, 120, 0)], [GL(960, 640, 420)], cam=dict(z=[1.0, 1.14], y=[0, -10]), bgBlur=1, bgBright=[.75, .75, 0], sfx=["heartbeat", "door_creak"])
S("1", "colonial-room", [F("family-hide", 1180, 1060, 520)], [B("CURTAINS CLOSED", 560, 260, 76, "1:closed"), B("DOOR LOCKED", 560, 430, 76, "1:locked", rot=2)], [GL(1180, 780, 330)], [D("spot", 0, x=1180, y=800, r=520)], bgBlur=1, sfx=["curtain_whoosh@1:closed", "hammer_clang@1:locked"])
S("2", "boston-snow", [F("puritan-knock", 1250, 1070, 860, "right", 0)], [RD("CAUGHT?", 560, 250, 130, "2:catches"), K("YOU PAY", 560, 470, 130, "2:pay")], [MO(60, "#fff")], [], sfx=["thud@2:anyone", "thud@2:anyone+.3", "coin@2:pay"])
S("3", "boston-snow", [], [K("DECEMBER 25, 1659", 900, 300, 130, "3:December"), B("BOSTON", 900, 500, 110, "3:Boston")], [MO(80, "#fff")], cam=dict(z=[1.0, 1.2]), bgBlur=0, tr="fade", sfx=["wind_gust", "stamp@3:Boston"])
S("4", "#3a2a1c", [F("notice", 960, 990, 860, "drop", 0, idle="none")], [B("CHRISTMAS", 960, 470, 92, 0, rot=-3), RD("ILLEGAL", 960, 650, 170, "4:against", rot=-8)], shake=["4:against"], sfx=["paper_snap", "stamp@4:against"])
S("5", NIGHT, [F("puritan-law", 960, 1080, 860, sil=True)], [K("WHO BANNED IT?", 900, 130, 120, "5:guess")], [STAR, GL(960, 560, 520, c="rgba(255,90,60,.5)")], [D("qs", "5:who", x=960, y=520, w=1500, hh=500, n=8)], sfx=["riser"])
S("6", NIGHT, [F("puritan-law", 1450, 1080, 860, sil=True)], [], [STAR], [D("check", items=[dict(t="ATHEISTS", at="6:atheists", ok=False, mark=.2), dict(t="ANOTHER RELIGION", at="6:another", ok=False, mark=.3)], x=350, y=430, s=80, gap=210)], sfx=["stamp@6:atheists+.2", "stamp@6:another+.3"])
S("7", RED, [F("puritan-law", 960, 1120, 900)], [K("CHRISTIANS", 900, 120, 170, 0)], [RAY(960, 420, .5)], shake=[0.05], tr="flash", sfx=["boom_low"])
S("8", "england-street", [F("puritan-law", 1330, 1500, 1400)], [B("ONE REASON", 520, 420, 110, "8:one")], cam=dict(z=[1.0, 1.1]), sfx=["stamp@8:one"])
S("9", PAPER, [F("bible-open", 960, 1010, 640, "up", 0, idle="none")], [RD("NOT IN THE BIBLE", 960, 230, 150, "9:not")], shake=["9:Bible"], sfx=["page_turn", "stamp@9:not"])
S("10", "dining", [F("host-stop", 1380, 1080, 860)], [B("THE UNCOMFORTABLE PART", 640, 400, 74, "10:uncomfortable")], sfx=["whoosh_soft"])
S("11", RED, [F("puritan-law", 960, 1150, 860)], [K("THEY WERE RIGHT", 880, 140, 140, "11:right")], [RAY(960, 420, .4)], shake=["11:right"], sfx=["hit@11:right"])
S("12", PAPER, [F("bible-open", 960, 1090, 760, idle="none")], [], [], [D("check", items=[dict(t="DECEMBER 25", at="12:December", ok=False, mark=.5)], x=560, y=300, s=110)], cam=dict(z=[1.0, 1.25], y=[0, -60]), sfx=["page_turn", "page_turn@12:every", "stamp@12:December+.5"])
S("13", PAPER, [F("bible-open", 960, 1090, 760, idle="none")], [BU("Celebrate this day.", 960, 270, 88, "13:Celebrate")], [], [D("x", "13:day", z="top", x=960, y=270, s=4.2)], cam=dict(z=[1.2, 1.05]), sfx=["page_turn", "stamp@13:day"])
S("14", NIGHT, [F("host-think", 480, 1090, 860, "left", 0)], [K("WHO PICKED IT?", 1230, 300, 118, "14:who"), B("DEC 25", 1230, 560, 150, 0)], [STAR], [D("qs", "14:picked", x=1230, y=780, w=900, hh=260, n=5)], sfx=["pop"])
S("15", "library", [F("roman-book", 960, 1030, 640, "up", 0, idle="none")], [Q("almost 1,700 years old", 880, 170, 72, "15:seventeen"), K("2 BIRTHDAYS, 1 DAY", 900, 300, 104, "15:two")], [GL(960, 700, 560)], cam=dict(z=[1.0, 1.2]), tr="fade", sfx=["page_turn", "sparkle@15:two"])
S("16", NIGHT, [F("baby-trough", 480, 960, 420, "pop", 0, idle="none"), F("sun-statue", 1440, 1050, 760, "up", "17:other", sil=True)], [B("JESUS", 480, 240, 110, "16:Jesus"), RD("?", 1440, 330, 190, "17:doesn't")], panels=[dict(x0=0, x1=960, bg=bgf("stable")), dict(x0=960, x1=1920, bg=bgf("rome-sun"), at="17", up=1)], sfx=["choir_swell", "whip@17", "thud@17:doesn't"])
S("18", RED, [F("baby-trough", 560, 900, 330, idle="none"), F("sun-statue", 1430, 1060, 800)], [RD("STOLEN?", 900, 150, 170, "18:steal")], [RAY(960, 500, .3)], [D("arrow", "18:steal", p=[1230, 520, 760, 600], c="#ff5a45")], shake=["18:steal"], sfx=["riser", "hit@18:steal"])
S("19", "dining", [F("mark-happy", 720, 1085, 900, "left", 0)], [B("MARK", 1330, 330, 130, "19:Mark"), BU("No. Never!", 1330, 560, 96, "19:never")], tr="slide", sfx=["pop@19:Mark", "pop@19:never"])
S("20", "dining", [F("anna-arms", 1240, 1085, 900, "right", 0), F("tree", 480, 1060, 760, idle="none", pivot="50% 100%", kf=[dict(t="20:threw", rot=-82, x=420)])], [B("ANNA", 760, 300, 120, "20:Anna")], shake=["20:tree"], sfx=["pop@20:Anna", "whip@20:threw", "thud@20:tree"])
GF("21", 1, [], [F("mark-point", 330, 1085, 760, "left", 0), F("anna-arms", 1600, 1085, 760, "right", 0)], label="DEC 25", s=1.1, sfx=["thud@21:present"])
GF("21:wrapped", 1, [K("6 LAYERS", 900, 150, 150, "21:six")], label="DEC 25", s=1.08, y=1000, rattle="21:six", glow=1, sfx=["paper_snap@21:wrapped", "stamp@21:six"])
GF("22", 1, [Q("evidence", 480, 330, 90, "22:evidence")], s=1.35, y=1000, x=1240, label="DEC 25", rattle="22:evidence", sfx=["paper_snap"])
SCORE("22:keeping", [0, 0], [0, 0], "22:score", "none")
S("23", NIGHT, [F("mark-point", 480, 1085, 800), F("anna-arms", 1440, 1085, 800)], [K("PICK A SIDE", 900, 130, 150, "23:pick")], panels=[dict(x0=0, x1=960, color=RED), dict(x0=960, x1=1920, color=BLUE)], sfx=["whip", "stamp@23:Mark", "stamp@23:Anna"], shake=["23:Mark", "23:Anna"])
GF("24", 7, [B("REMEMBER YOUR CHOICE", 900, 170, 88, "24:Remember"), Q("I'll ask you again", 900, 330, 72, "24:ask")], bg=NIGHT, s=1.7, y=1010, fx=[STAR], sfx=["ding"])
GF("25", 7, [K("THEY BOTH MISSED IT", 900, 180, 108, "25:both")], bg=NIGHT, s=2.0, y=1040, glow=1, rattle="25:something", fx=[STAR], sfx=["riser", "heartbeat@25:missed"])
S("26", "heaven", [F("bible-open", 960, 1000, 640, idle="none")], [K("IT IS IN THE BIBLE", 900, 200, 130, "26:Bible")], [RAY(960, 620, .8), GL(960, 700, 700)], tr="flash", sfx=["choir_swell"])
# ================================================================= ACT 2
S("27", "dining", [F("anna-bible", 1330, 1085, 900, "right", 0)], [B("BE FAIR TO ANNA", 600, 380, 96, "27:fair")], tr="fade", sfx=["whoosh_soft"])
S("28", PAPER, [], [K("4 BOOKS", 900, 160, 150, "28:Four")], [], [D("lights", p=[[330, 620, 150, 999], [750, 620, 150, 999], [1170, 620, 150, 999], [1590, 620, 150, 999]], at=99), *[D("photo", f"28:{w}", x=310 + 400 * i, y=600, w=330, hh=460, rot=(-3, 2, -2, 3)[i], bg=bgf(b), figs=[fig("bible-open", 50, 46, 20)]) for i, (w, b) in enumerate([("books", "library"), ("Bible", "heaven"), ("tell", "bethlehem"), ("life", "sheepfield")])]], sfx=["paper_snap@28:books", "paper_snap@28:Bible", "paper_snap@28:tell", "paper_snap@28:life"])
S("29", PAPER, [F("bible-open", 560, 940, 480, idle="none"), F("bible-open", 1360, 940, 480, idle="none")], [RD("NO BIRTH STORY", 900, 190, 120, "29:skip")], [], [D("x", "29:two", x=560, y=700, s=4.5), D("x", "29:skip", x=1360, y=700, s=4.5)], sfx=["stamp@29:two", "stamp@29:skip"])
S("30", "bethlehem", [F("bible-open", 1120, 1000, 380, idle="none", out="30:king"), F("herod-smile", 1300, 1070, 700, "pop", "30:king"), F("manger-cloth", 620, 960, 260, "pop", "30:cloth", idle="none")], [], [MO(30, "#fff")], [D("check", items=[dict(t="THE TOWN", at="30:town", ok=True, mark=.15), dict(t="THE KING", at="30:king", ok=True, mark=.15), dict(t="THE CLOTH", at="30:cloth", ok=True, mark=.15)], x=330, y=250, s=74, gap=150)], cam=dict(z=[1.0, 1.08]), tr="fade", sfx=["pop@30:town", "pop@30:king", "pop@30:cloth"])
S("31", PAPER, [F("bible-open", 960, 1100, 800, idle="none")], [B("THE DATE?", 900, 170, 110, "31:date"), RD("NOTHING", 960, 430, 190, "31:Nothing")], shake=["31:Nothing"], cam=dict(z=[1.0, 1.2]), sfx=["page_turn", "boom_low@31:Nothing"])
S("32", "sheepfield", [F("sheep", 1180, 1010, 360, idle="none")], [K("ONE SMALL CLUE", 860, 240, 116, "32:one")], [MO(30, "#fff")], [D("spot", "32:clue", x=1180, y=850, r=420)], bgBright=[.45, .45, 0], sfx=["sparkle@32:clue"])
V("33", "Luke 2:8", "There were shepherds in the same country staying in the field, and keeping watch by night over their flock.", [9, 16], 0, [F("shepherds", 960, 1090, 400, "up", 0)], y=360)
S("34", "forest", [F("shepherds", 1300, 1040, 520, idle="shiver")], [B("TOO COLD?", 560, 330, 120, "34:cold")], [MO(120, "#fff")], sfx=["wind_gust", "stamp@34:cold"])
S("35", "bethlehem", [F("sheep", 1250, 1010, 420), F("host-think", 430, 1090, 760)], [K("ALL WINTER OUTSIDE", 960, 190, 92, "35:outside")], [MO(30, "#fff")], bgBlur=1, sfx=["whoosh_soft", "ding@35:outside"])
S("36", NIGHT, [F("host-stop", 1380, 1080, 860)], [Q("not settled", 600, 460, 120, "36:settle")], [STAR], [D("qs", 0, x=600, y=720, w=800, hh=260, n=5)], sfx=["pop"])
S("37", "upper-room", [F("disciples-table", 960, 1130, 560)], [K("WHAT HE ASKED FOR", 900, 150, 100, "37:ask")], [GL(960, 560, 520)], tr="fade", sfx=["magic"])
S("38", NIGHT, [F("baby-trough", 480, 960, 380, idle="none"), F("cross", 1440, 1040, 800, "up", "38:death", idle="none")], [B("BIRTH", 480, 260, 100, 0), K("DEATH", 1400, 190, 120, "38:death")], panels=[dict(x0=0, x1=960, bg=bgf("stable")), dict(x0=960, x1=1920, bg=bgf("golgotha"), at="38:death", up=1)], dev=[D("x", "38:birth", x=480, y=780, s=4.5)], sfx=["stamp@38:birth", "thud@38:death"])
S("39", "dining", [F("anna-bible", 1400, 1085, 880)], [], [], [D("check", items=[dict(t="THE DATE", at="39:date", ok=False, mark=.3), dict(t="THE COMMAND", at="39:command", ok=False, mark=.3)], x=360, y=400, s=92, gap=220)], sfx=["stamp@39:date+.3", "stamp@39:command+.3"])
SCORE("40", [0, 0], [0, 1], "40:point", "anna")
S("41", NIGHT, [F("mark-think", 480, 1085, 860)], [K("THEN WHERE FROM?", 1210, 380, 92, "41:where")], [STAR], [D("qs", "41:come", x=1210, y=680, w=900, hh=320, n=6)], sfx=["pop"])
GF("42", 1, [], label="DEC 25", tear="42:first", y=1000, sfx=["paper_snap@42:first", "whip@42:first+.1"])
S("42:There", "#050509", [F("abel-down", 560, 900, 230, "fade", 0, sil=False), F("abel-down", 1360, 900, 230, "fade", "42:dead", flip=True)], [RD("2 DEAD MEN", 900, 280, 150, "42:dead")], sfx=["thud@42:dead"], tr="black")
# ================================================================= ACT 3
S("43", "library", [F("host-explain", 420, 1090, 840, "left", 0)], [K("STRANGE...", 1230, 360, 130, "43:strange")], tr="fade", sfx=["whoosh_soft"])
S("44", "#5a2440", [F("cake", 960, 980, 620, idle="none")], [B("BIRTHDAYS", 900, 170, 110, "44:birthdays")], [], [D("x", "44:didn't", x=960, y=640, s=7)], sfx=["pop", "stamp@44:didn't"])
S("45", "library", [F("origen", 1340, 1085, 880, "right", 0)], [K("AROUND 240", 620, 300, 110, "45:two"), B("ORIGEN", 620, 520, 130, "45:Origen")], [GL(1300, 600, 420)], sfx=["stamp@45:Origen"])
S("45:looked", PAPER, [F("origen", 460, 1200, 940), F("bible-open", 1290, 960, 520, "up", 0, idle="none"), F("cake", 1290, 560, 260, "pop", "45:birthday", idle="none")], [], [], [D("qs", "45:parties", x=1290, y=260, w=800, hh=200, n=4)], sfx=["page_turn", "pop@45:birthday"])
S("46", PAPER, [F("cake", 640, 900, 430, "pop", 0, idle="none"), F("cake", 1280, 900, 430, "pop", "46:two", idle="none")], [K("HE FOUND 2", 900, 220, 150, "46:two")], sfx=["pop", "pop@46:two"])
S("47", "nile", [F("king-feast", 560, 980, 420, "left", 0), F("pharaoh-point", 1340, 1070, 860, "right", "47:Pharaoh")], [B("PHARAOH'S BIRTHDAY", 590, 230, 70, "47:Pharaoh")], sfx=["stamp@47:Pharaoh"])
S("47:That", "#050509", [F("baker", 960, 1080, 820)], [RD("HANGED", 900, 140, 150, "47:hanged")], [], [D("spot", 0, x=960, y=620, r=520)], shake=["47:hanged"], sfx=["thud@47:hanged"])
S("48", "herod", [F("king-feast", 960, 1010, 560)], [B("HEROD'S BIRTHDAY", 900, 230, 96, "48:Herod")], [GL(960, 600, 520)], sfx=["stamp@48:Herod"])
S("48:That", "palace-dark", [F("john-baptist", 960, 1085, 860, kf=[dict(t="48:head", op=0.15)])], [B("JOHN THE BAPTIST", 900, 150, 92, "48:John")], [], [D("spot", 0, x=960, y=600, r=520)], sfx=["sword_ring@48:lost", "thud@48:head"])
S("49", "#050509", [F("cake", 560, 860, 400, idle="none"), F("cake", 1320, 860, 400, idle="none")], [K("2 PARTIES", 900, 190, 120, 0), RD("2 DEAD MEN", 900, 980, 120, "49:dead")], [], [D("x", "49:dead", x=560, y=670, s=5), D("x", "49:dead+.2", x=1320, y=670, s=5)], sfx=["stamp@49:dead", "stamp@49:dead+.2"])
S("50", "library", [F("origen", 480, 1085, 880)], [BU("Only sinners do that.", 1240, 380, 76, "50:sinners")], [], [D("photo", "50:feast", x=1240, y=720, w=560, rot=3, bg=bgf("herod"), figs=[fig("king-feast", 50, 60)])], sfx=["pop@50:sinners", "paper_snap@50:feast"])
S("51", "dining", [F("origen", 480, 1085, 880, "left", 0, idle="shiver"), F("tree", 1330, 1060, 800, "pop", "51:Christmas", idle="none")], [], [MO(40)], sfx=["boing@51:Christmas"])
SCORE("52", [0, 1], [0, 2], "52:points", "anna")
S("53", NIGHT, [], [Q("no clear record", 960, 800, 84, "53:clear")], [STAR], [D("count", 0, x=930, y=470, s=230, dur=2.2, **{"from": 0, "to": 300}, post=" YEARS")], sfx=["tick", "tick@53:hundred", "tick@53:years"])
S("54", "rome-sun", [F("roman-book", 960, 1000, 620, "drop", "54", idle="none")], [K("SUDDENLY...", 880, 200, 130, "54:suddenly")], [RAY(960, 600, .5)], tr="flash", shake=["54:there"], sfx=["hit@54:suddenly"])
GF("55", 2, [RD("THE BIG FIGHT", 880, 150, 120, "55:fight")], [F("mark-point", 330, 1085, 700), F("anna-happy", 1610, 1085, 700)], s=1.02, y=1010, rattle="55:fight", sfx=["thud"])
# ================================================================= ACT 4
GF("56", 2, [], tear="56:heard", y=1000, s=1.45, sfx=["paper_snap@56:heard", "whip@56:heard+.1"])
S("57", "rome-feast", [F("roman-party", 960, 1060, 640, "up", 0, idle="cheer")], [K("SATURNALIA", 880, 180, 140, "57:Saturnalia")], [MO(50)], sfx=["crowd_shout", "stamp@57:Saturnalia"])
S("58", "rome-sun", [F("sun-statue", 960, 1080, 860, "up", 0)], [B("SUN GOD", 420, 300, 110, "58:sun"), B("DEC 25", 1440, 420, 120, "58:December", rot=3)], [RAY(960, 420, .7)], sfx=["riser", "stamp@58:December"])
S("59", "rome-feast", [F("roman-party", 480, 1050, 440), F("tree", 1420, 1060, 760, "pop", "59:Christmas", idle="none")], [RD("NEW NAME", 900, 190, 110, "59:name"), K("CHRISTMAS", 900, 360, 110, "59:Christmas")], [], [D("arrow", "59:changed", p=[760, 720, 1160, 720], c="#ffd23e")], sfx=["whip@59:changed", "ding@59:Christmas"])
S("60", NIGHT, [F("host-explain", 430, 1090, 860, "left", 0)], [K("SOUNDS PERFECT", 1220, 330, 104, "60:perfect"), B("LET'S CHECK IT", 1220, 560, 104, "60:check")], [STAR], sfx=["stamp@60:check"])
S("61", "rome-feast", [F("roman-party", 960, 1080, 430)], [B("SATURNALIA", 900, 150, 84, 0), K("DEC 17", 480, 400, 130, "61:seventeenth"), K("DEC 23", 1380, 400, 130, "61:twenty")], [DK(.45)], [D("line", "61:longest", d="M720,410 L1130,410", w=18, c="#ffb02e", dur=1.0)], sfx=["stamp@61:seventeenth", "whoosh_soft@61:longest", "stamp@61:twenty"])
S("62", RED, [], [K("23", 560, 480, 300, 0), K("25", 1340, 480, 300, 0), B("2 DAYS TOO EARLY", 940, 800, 100, "62:early")], [], [D("x", "62:early", x=950, y=480, s=4.5)], sfx=["stamp@62:early"])
S("63", "rome-sun", [F("sun-statue", 1300, 1420, 1300)], [RD("HARDER", 560, 420, 160, "63:harder")], [RAY(1300, 420, .6)], sfx=["thunder@63:harder"])
S("64", "library", [F("scribe", 1240, 1080, 780)], [K("THE YEAR 354", 620, 260, 108, "64:three"), B("ROME", 620, 440, 110, "64:Rome")], [GL(1240, 620, 460)], tr="fade", sfx=["page_turn", "stamp@64:Rome"])
S("64:made", "library", [F("roman-book", 960, 1040, 700, "up", 0, idle="none")], [K("A CALENDAR BOOK", 900, 170, 110, "64:calendar")], [GL(960, 700, 620)], sfx=["sparkle@64:calendar"])
S("65", "library", [F("roman-book", 960, 1200, 960, idle="none")], [B("DECEMBER 25", 940, 180, 120, "65:December")], [], [D("spot", "65:Look", x=960, y=640, r=560)], cam=dict(z=[1.0, 1.25]), sfx=["riser"])
S("66", "library", [F("roman-book", 960, 1200, 960, idle="none"), F("sun-statue", 1330, 960, 520, "pop", "67:sun")], [B("DEC 25", 640, 420, 70, 0, rot=0), BU("Birthday of the Unconquered", 900, 190, 70, "66:Birthday")], cam=dict(z=[1.05, 1.1]), sfx=["page_turn", "pop@66:Birthday", "sparkle@67:sun"])
S("68", "library", [F("roman-book", 960, 1200, 960, idle="none"), F("baby-trough", 1330, 900, 300, "pop", "69:Christ", idle="none")], [K("SAME BOOK", 900, 170, 110, "68:same", end="69:Christ"), B("DEC 25", 640, 420, 70, "69:Same", rot=0), BU("Christ was born in Bethlehem of Judea", 900, 190, 62, "69:Christ")], cam=dict(z=[1.05, 1.12]), tr="slide", sfx=["page_turn", "choir_swell@69:Christ"])
S("70", NIGHT, [F("sun-statue", 480, 1060, 760), F("baby-trough", 1440, 960, 380, "pop", "70:Christmas", idle="none")], [K("OLDEST RECORD", 480, 170, 74, "70:oldest"), K("OLDEST RECORD", 1340, 220, 74, "70:Christmas")], panels=[dict(x0=0, x1=960, bg=bgf("rome-sun")), dict(x0=960, x1=1920, bg=bgf("stable"), at="70:and", up=1)], sfx=["stamp@70:oldest", "whip@70:and", "stamp@70:Christmas"])
S("70:sit", "library", [F("roman-book", 960, 1030, 720, idle="none"), F("sun-statue", 700, 860, 380), F("baby-trough", 1230, 820, 230, idle="none")], [K("ONE BOOK", 900, 170, 150, "70:one")], [GL(960, 700, 640)], tr="flash", shake=["70:one"], sfx=["boom_low@70:one"])
S("71", NIGHT, [F("mark-point", 420, 1085, 780), F("anna-happy", 1500, 1085, 780)], [K("WHO COPIED WHOM?", 900, 150, 110, "71:copied")], [STAR], [D("qs", "71:whom", x=960, y=560, w=700, hh=420, n=6)], sfx=["pop@71:whom"])
S("72", "library", [F("host-stop", 1380, 1080, 860)], [B("HONESTLY?", 600, 330, 110, 0), RD("NOBODY CAN PROVE IT", 610, 560, 68, "72:nobody")], sfx=["thud@72:nobody"])
S("73", "library", [F("tertullian", 1330, 1080, 760), F("augustine", 380, 1090, 760)], [BU("We took this from the sun.", 900, 200, 72, "73:took")], [], [D("x", "73:sun", z="top", x=900, y=200, s=4.5)], sfx=["pop@73:took", "stamp@73:sun"])
S("74", NIGHT, [F("scribe", 1420, 1080, 700, "right", 0)], [Q("first note that says so", 700, 800, 70, "74:written")], [STAR], [D("count", "74:eight", x=700, y=480, s=130, dur=1.3, pre="+", **{"from": 0, "to": 800}, post=" YEARS")], sfx=["tick@74:eight", "thud@74:later"])
S("75", "rome-sun", [F("sun-statue", 480, 1080, 760), F("host-explain", 1420, 1090, 780, flip=True)], [Q("did it help the date spread?", 900, 170, 68, "75:helped"), K("YES, IT COULD", 1010, 310, 76, "75:Yes")], [RAY(480, 420, .4)], sfx=["ding@75:Yes"])
S("76", "library", [F("roman-book", 960, 1030, 560, idle="none")], [BU("Christians stole it", 900, 190, 84, "76:Christians")], [], [D("check", items=[dict(t="A GUESS", at="76:guess", ok=True, mark=.1), dict(t="A FACT", at="76:fact", ok=False, mark=.1)], x=700, y=420, s=100, gap=190)], sfx=["stamp@76:guess", "stamp@76:fact"])
SCORE("76:So", [0, 2], [0, 2], "76:nobody", "none", [B("NO POINT", 960, 560, 90, "76:nobody")])
S("77", "dining", [F("host-explain", 430, 1090, 860, "left", 0)], [], [], [D("check", items=[dict(t="WE KNOW: WE SHOW", at="77:know", ok=True, mark=.4), dict(t="NOBODY KNOWS: WE SAY SO", at="77:nobody", ok=True, mark=.6)], x=800, y=430, s=50, gap=190)], tr="fade", sfx=["ding@77:show", "ding@77:say"])
S("78", "dining", [F("host-explain", 430, 1090, 860)], [], [RAY(1230, 520, .5)], [D("btn", "78:how", kind="sub", x=1230, y=520, s=1.25, hit="78:subscribe")], sfx=["pop@78:how", "click@78:subscribe", "ding@78:subscribe+.1"])
S("78:while", "dining", [F("mark-think", 520, 1085, 760, "left", 0)], [Q("where is it...", 520, 180, 72, 0), K("HE NEEDS IT", 1250, 180, 96, "79:needs")], [], [D("gift", lvl=3, x=1330, y=1000, s=1.2)], sfx=["boing@79:needs"])
S("80", NIGHT, [F("viewer", 460, 1085, 820)], [K("ANOTHER ANSWER", 1220, 330, 96, "80:another"), Q("most people never heard it", 1220, 500, 60, "80:never")], [STAR], sfx=["riser"])
S("81", NIGHT, [F("baby-trough", 480, 960, 380, idle="none"), F("cross", 1440, 1040, 820, "up", "81:cross", idle="none")], [K("THE CROSS", 1380, 180, 110, "81:cross")], panels=[dict(x0=0, x1=960, bg=bgf("stable")), dict(x0=960, x1=1920, bg=bgf("golgotha"), at="81:starts", up=1)], dev=[D("x", "81:manger", x=480, y=780, s=4.5)], sfx=["stamp@81:manger", "boom_low@81:cross"])
# ================================================================= ACT 5
GF("82", 3, [Q("a page of counting", 900, 160, 80, "82:counting")], bg="night-count", tear="82:Tear", y=1000, tr="fade", sfx=["paper_snap@82:Tear", "whip@82:Tear+.1"])
S("83", "golgotha", [F("cross", 960, 1060, 860, idle="none")], [K("THE DAY HE DIED", 880, 140, 110, "83:died")], [GL(960, 460, 500)], tr="fade", sfx=["wind_gust"])
S("84", "library", [F("tertullian", 1300, 1085, 820)], [B("TERTULLIAN", 560, 260, 96, "84:Tertullian"), K("MARCH 25", 560, 520, 140, "84:March")], [GL(1300, 600, 420)], sfx=["stamp@84:Tertullian", "stamp@84:March"])
S("85", "night-count", [F("augustine", 960, 1085, 820)], [K("A BEAUTIFUL IDEA", 880, 140, 110, "85:beautiful")], [RAY(960, 400, .4)], sfx=["magic@85:beautiful"])
S("86", "night-count", [F("mary-sit", 480, 1010, 480), F("cross", 1440, 1030, 760, "pop", "86:left", idle="none")], [B("CAME", 480, 330, 90, "86:came"), B("LEFT", 1440, 190, 90, "86:left"), K("SAME DAY", 950, 620, 120, "86:same")], [STAR], [D("line", "86:same", d="M700,760 C860,860 1040,860 1220,760", w=16, c="#ffd23e", dur=.7)], sfx=["pop@86:came", "pop@86:left", "ding@86:same"])
S("87", "night-count", [F("mary-sit", 960, 1040, 760)], [B("BORN", 480, 330, 90, "87:born"), K("HIS LIFE BEGINS", 900, 150, 104, "87:life")], [GL(1000, 720, 420, at="87:began")], [D("x", "87:born+.3", z="top", x=480, y=330, s=2.6)], tr="fade", sfx=["stamp@87:born+.3", "heartbeat@87:life"])
S("88", "night-count", [F("host-explain", 400, 1090, 820, "left", 0)], [K("MARCH 25", 1200, 300, 140, "88:March"), RD("+ 9 MONTHS", 1200, 540, 130, "88:nine")], [STAR], sfx=["stamp@88:March", "stamp@88:nine"])
S("89", "night-count", [], [B(m.upper(), 400 + 370 * (i % 4), 330 + 280 * (i // 4), 46, f"89:{m}", rot=(-3, 2, -2, 3)[i % 4]) for i, m in enumerate("April May June July August September October November".split())], [STAR], [], cam=dict(z=[1.0, 1.05]), sfx=[f"pop@89:{m}" for m in "April May June July August September October November".split()])
S("90", RED, [F("baby-trough", 960, 1020, 420, "pop", 0, idle="none")], [K("DECEMBER 25", 900, 280, 190, "90:December")], [RAY(960, 560, .7), GL(960, 800, 560)], tr="flash", shake=["90:December"], sfx=["hit@90:December", "sparkle"])
S("91", "library", [F("augustine", 1330, 1085, 860, "right", 0)], [B("AUGUSTINE", 560, 240, 96, "91:Augustine"), K("MARCH 25", 560, 470, 100, "91:both"), K("DECEMBER 25", 560, 640, 100, "91:dates")], sfx=["page_turn", "stamp@91:both", "stamp@91:dates"])
S("92", "map", [], [B("THE EAST", 1300, 260, 100, "92:East"), K("APRIL 6", 900, 560, 170, "92:April")], [], [D("map", "92:East", pts=[[560, 700], [900, 760], [1380, 480]], pins=[], dur=1.2)], bgBlur=0, tr="fade", sfx=["whoosh_soft@92:East", "stamp@92:April"])
S("93", "night-count", [], [K("APRIL 6", 400, 460, 100, 0), RD("+ 9", 860, 460, 140, "93:nine"), K("JANUARY 6", 1400, 460, 100, "93:January")], [STAR], [], sfx=["stamp@93:nine", "hit@93:January"])
S("94", "old-village", [F("armenian", 960, 1085, 860, "up", 0)], [B("JANUARY 6, TODAY", 900, 150, 90, "94:still")], [GL(960, 700, 420), MO(60, "#fff")], tr="fade", sfx=["choir_swell"])
S("95", PAPER, [F("notice", 1380, 1000, 760, "drop", "95:birth", idle="none"), F("host-stop", 460, 1085, 820)], [RD("PROOF? NO.", 860, 170, 110, "95:No"), B("BIRTH CERTIFICATE", 1380, 520, 48, "95:certificate")], [], [D("x", "95:certificate+.3", z="top", x=1380, y=620, s=5)], sfx=["thud@95:No", "paper_snap@95:birth", "stamp@95:certificate+.3"])
S("96", NIGHT, [F("cross", 480, 1040, 800, idle="none"), F("sun-statue", 1440, 1050, 780, kf=[dict(t="96:not", bright=.35)])], [K("FROM THE CROSS?", 900, 150, 100, "96:cross")], panels=[dict(x0=0, x1=960, bg=bgf("golgotha")), dict(x0=960, x1=1920, bg=bgf("rome-sun"))], dev=[D("x", "96:sun", x=1440, y=640, s=5)], sfx=["stamp@96:sun"])
SCORE("97", [0, 2], [1, 2], "97:board", "mark")
S("98", "dining", [F("mark-happy", 520, 1085, 780, kf=[dict(t="98:But", x=380)]), F("anna-bible", 1420, 1085, 860, "right", "98:Anna")], [RD("ABOUT HIS TREE", 900, 130, 96, "98:tree")], sfx=["whip@98:Anna", "thud@98:tree"])
# ================================================================= ACT 6
GF("99", 4, [K("SMELLS LIKE A FOREST", 900, 150, 86, "99:smells")], bg="forest", tear="99:green", y=1000, tr="fade", fx=[MO(70, "#fff")], sfx=["paper_snap@99:green", "wind_gust"])
S("100", "living-tree", [F("anna-bible", 1330, 1085, 900, "right", 0)], [B("JEREMIAH 10", 600, 380, 110, "100:Jeremiah")], sfx=["page_turn@100:opens", "stamp@100:Jeremiah"])
V("101", "Jeremiah 10:3-4", "For the customs of the peoples are vanity; for one cuts a tree out of the forest, the work of the hands of the workman with the ax. They deck it with silver and with gold.", [8, 15], 0, [F("axe-tree", 1650, 1080, 360, "up", "101:cuts", idle="none"), F("idol-carver", 250, 1090, 400, "up", "101:work")], y=400, s=48)
S("102", "living-tree", [F("tree", 1330, 1060, 860, "pop", 0, idle="none")], [], [MO(40)], [D("check", items=[dict(t="A TREE", at="102:tree", ok=True, mark=.1), dict(t="SILVER", at="102:Silver", ok=True, mark=.1), dict(t="GOLD", at="102:Gold", ok=True, mark=.1)], x=370, y=330, s=96, gap=190)], sfx=["pop@102:tree", "pop@102:Silver", "pop@102:Gold", "ding@102:living"])
S("103", PAPER, [F("host-stop", 960, 1085, 800)], [B("KEEP READING", 900, 150, 120, "103:keep")], sfx=["stamp@103:keep"])
V("104", "Jeremiah 10:5", "They must be carried, because they can't move. Don't be afraid of them.", [8, 12], 0, [F("idol", 960, 1090, 430, "up", "104:carried", idle="none")], y=360)
S("105", "living-tree", [F("tree", 1330, 1060, 860, idle="none"), F("viewer", 560, 1085, 760)], [K("AFRAID? OF THIS?", 860, 150, 100, "105:afraid")], sfx=["boing@105:Christmas"])
S("106", "idol-temple", [F("jeremiah", 480, 1085, 840, "left", 0), F("idol", 1380, 1060, 780, "up", "106:statue", idle="none")], [RD("A STATUE", 900, 160, 140, "106:statue")], [GL(1380, 600, 420, c="rgba(255,110,60,.55)")], tr="fade", sfx=["thud@106:statue"])
S("106:Someone", "idol-temple", [F("idol-carver", 520, 1070, 640, "left", 0), F("idol", 1000, 1050, 640, idle="none"), F("idol-worship", 1450, 1070, 300, "right", "106:prays", flip=True)], [B("CARVE", 420, 230, 76, "106:carves"), B("COVER", 900, 230, 76, "106:covers"), B("PRAY TO IT", 1370, 330, 76, "106:prays")], sfx=["hammer_clang@106:carves", "coin@106:covers", "thud@106:prays"])
S("107", "field", [F("jeremiah", 1340, 1085, 860)], [K("600 YEARS", 600, 330, 140, "107:six"), B("BEFORE JESUS", 600, 520, 90, "107:before")], sfx=["stamp@107:six"])
S("108", "old-village", [F("german-tree", 960, 1060, 620, "left", 0, idle="walk")], [K("THE 1500s", 900, 170, 140, "108:fifteen"), Q("northern Europe", 900, 310, 70, "108:northern")], [MO(80, "#fff")], tr="fade", sfx=["whoosh_soft", "stamp@108:fifteen"])
S("109", NIGHT, [F("idol", 300, 1000, 480, idle="none"), F("tree", 1620, 1000, 520, idle="none")], [K("2,000 YEARS", 950, 380, 150, "109:two")], [STAR], [D("line", "109:about", d="M480,760 L1440,760", w=20, c="#ffd23e", dur=1.2)], sfx=["whoosh_soft@109:about", "stamp@109:two"])
S("110", "living-tree", [F("tree", 960, 1060, 860, idle="none")], [K("NOT YOUR TREE", 860, 150, 130, "110:isn't")], [RAY(960, 500, .4)], sfx=["ding@110:isn't"])
SCORE("110:Two", [1, 2], [2, 2], "110:to", "mark")
S("111", "field", [F("jeremiah", 480, 1085, 860)], [B("A GOOD WARNING", 1250, 400, 88, "111:warning")], sfx=["whoosh_soft"])
S("112", "living-tree", [F("tree", 560, 1060, 820, idle="none"), F("coins", 1330, 760, 105, "pop", "112:anything", idle="none"), F("crown", 1330, 1000, 230, "pop", "112:matters", idle="none")], [Q("more than God?", 1290, 420, 84, "112:more")], sfx=["coin@112:anything", "pop@112:matters"])
S("112:then", "living-tree", [F("idol", 960, 1060, 800, "up", 0, idle="none", sil=True)], [RD("AN IDOL AT HOME", 860, 150, 110, "112:idol")], [DK(.45), GL(960, 560, 520, c="rgba(255,90,60,.5)")], sfx=["boom_low@112:idol"])
S("113", "living-tree", [F("tree", 1330, 1060, 820, idle="none"), F("mark-think", 500, 1085, 820)], [K("NOT THE TREE", 860, 150, 110, "113:tree")], sfx=["ding@113:tree"])
S("114", "england-street", [F("puritan-law", 480, 1085, 860, "left", 0), F("tree", 1380, 1060, 700, idle="none", kf=[dict(t="114:threw", rot=80, x=1700)])], [RD("THE WHOLE DAY", 1080, 190, 104, "114:whole")], shake=["114:whole"], sfx=["whip@114:threw", "stamp@114:whole"])
# ================================================================= ACT 7
S("115", "colonial-room", [F("family-hide", 960, 1060, 640)], [B("REMEMBER?", 880, 170, 110, "115:Remember")], [GL(960, 660, 400)], [D("spot", 0, x=960, y=780, r=560)], bgBlur=1, tr="fade", sfx=["heartbeat"])
GF("116", 5, [], bg="england-street", tear="116:this", y=1000, sfx=["paper_snap@116:this", "thud@116:police"])
S("117", "england-street", [F("shopkeeper", 1350, 1085, 780)], [K("1647", 560, 330, 230, "117:sixteen"), B("ENGLAND", 560, 580, 110, "117:England")], tr="fade", sfx=["stamp@117:sixteen", "stamp@117:England"])
S("118", "#3a3d45", [F("notice", 960, 1010, 880, "drop", 0, idle="none")], [B("CHRISTMAS", 960, 470, 88, 0), RD("ENDED", 960, 650, 180, "118:ended", rot=-8)], shake=["118:ended"], sfx=["paper_snap", "stamp@118:ended"])
S("119", "england-street", [F("shopkeeper", 960, 1085, 820), F("puritan-law", 1540, 1085, 760, "right", "119:ordered")], [B("DEC 25: OPEN", 460, 260, 80, "119:open")], [MO(50, "#fff")], sfx=["door_creak@119:shops", "stamp@119:open"])
S("120", "map", [], [K("ACROSS THE OCEAN", 880, 180, 100, "120:ocean")], [], [D("map", 0, pts=[[1450, 470], [1000, 640], [470, 560]], pins=[], dur=1.4)], bgBlur=0, sfx=["whoosh_soft"])
S("121", "boston-snow", [F("puritan-law", 1330, 1085, 880, "right", 0)], [K("1659", 560, 320, 220, "121:sixteen"), B("MASSACHUSETTS", 580, 560, 80, "121:Massachusetts")], [MO(60, "#fff")], tr="fade", sfx=["stamp@121:sixteen", "stamp@121:Massachusetts"])
S("122", "#3a2a1c", [F("coins", 960, 860, 240, "pop", "122:five", idle="none"), F("puritan-law", 1560, 1085, 640, out="122:five")], [RD("CAUGHT?", 480, 230, 110, "122:caught"), K("5 SHILLINGS", 960, 420, 140, "122:five")], sfx=["thud@122:caught", "coin@122:five", "coin@122:five+.2", "coin@122:five+.4"])
S("123", "colonial-room", [F("family-hide", 1000, 1060, 560), F("baby-trough", 380, 900, 220, "fade", "123:Jesus", idle="none")], [K("A LAW AGAINST JOY", 880, 170, 100, "123:against")], [GL(380, 800, 280, at="123:Jesus"), GL(1000, 700, 360)], cam=dict(z=[1.0, 1.15]), bgBlur=1, tr="fade", sfx=["wind_gust", "magic@123:Jesus"])
S("124", "stable", [F("coins", 560, 860, 130, idle="none"), F("baby-trough", 1330, 1000, 420, idle="none")], [K("FOR HIM?", 860, 200, 140, "124:him")], [GL(1330, 760, 560)], tr="fade", sfx=["coin@124:five", "sparkle@124:him"])
S("124:Then", "stable", [F("baby-trough", 480, 1000, 380, idle="none")], [B("YOUR 5 SHILLINGS", 1230, 830, 78, "124:yours")], [GL(480, 780, 460), RAY(1230, 480, .4)], [D("btn", 0, kind="like", x=1230, y=470, s=1.3, hit="124:like")], sfx=["pop", "click@124:like", "ding@124:like+.1"])
S("125", "england-street", [F("puritan-law", 480, 1085, 860), F("bible-open", 1330, 900, 460, "up", "125:Bibles", idle="none")], [B("PURITANS", 1260, 230, 110, "125:Puritans"), Q("they knew their Bibles", 1260, 390, 66, "125:knew")], sfx=["stamp@125:Puritans", "page_turn@125:Bibles"])
S("126", PAPER, [F("bible-open", 960, 1050, 640, idle="none")], [RD("NOT IN THE BIBLE", 920, 220, 130, "126:first")], sfx=["stamp@126:first"])
S("127", "england-street", [F("puritan-law", 960, 1085, 820)], [K("REASON 2", 860, 140, 130, "127:second")], sfx=["stamp@127:second"])
S("127:In", "england-street", [F("drunk-men", 960, 1070, 680, "up", 0, idle="cheer")], [RD("A WEEK OF DRINKING", 880, 170, 104, "127:week")], sfx=["crowd_shout", "glass@127:heavy", "glass@127:trouble"])
S("128", "boston-snow", [F("notice", 1400, 1010, 760, idle="none")], [], [MO(60, "#fff")], [D("count", "128:lasted", x=620, y=430, s=190, dur=1.4, **{"from": 0, "to": 22}, post=" YEARS")], sfx=["tick@128:lasted", "stamp@128:years"])
S("129", "dining", [F("anna-arms", 960, 1085, 860)], [B("NOT STRANGE", 420, 300, 76, "129:strange"), B("NOT ALONE", 1420, 380, 80, "129:alone", rot=3)], tr="fade", sfx=["pop@129:strange", "pop@129:alone"])
S("129:Serious", "dining", [F("anna-arms", 960, 1085, 800), F("puritan-law", 420, 1085, 740, "left", 0), F("origen", 1500, 1085, 740, "right", "129:stood")], [K("HUNDREDS OF YEARS", 880, 150, 96, "129:hundreds")], sfx=["whoosh_soft", "whoosh_soft@129:stood"])
SCORE("130", [2, 2], [2, 3], "130:two", "anna")
S("131", NIGHT, [F("mark-sad", 480, 1085, 840)], [Q("the end of it?", 1230, 280, 90, "131:end"), RD("IS IT WRONG?", 1230, 520, 110, "131:wrong")], [STAR], sfx=["thud@131:wrong"])
GF("132", 6, [K("ONE LAYER LEFT", 880, 150, 120, "132:one")], [F("anna-quiet", 1560, 1085, 760, "right", "132:Anna")], bg=NIGHT, x=780, y=1010, glow=1, rattle="132:layer", fx=[STAR], sfx=["riser", "heartbeat@132:quiet"])
# ================================================================= ACT 8
GF("133", 6, [], bg="temple-winter", tear="133:one", y=1000, tr="fade", sfx=["paper_snap@133:one", "choir_swell@133:Jesus"])
S("134", "temple-winter", [F("people", 960, 1080, 460)], [B("JERUSALEM, WINTER", 880, 200, 92, "134:Jerusalem")], [GL(500, 520, 300, at="134:lights"), GL(1400, 520, 300, at="134:lights"), MO(80)], cam=dict(z=[1.0, 1.15]), bgBlur=0, sfx=["flame_whoosh@134:lights"])
V("135", "John 10:22-23", "It was the Feast of the Dedication at Jerusalem. It was winter, and Jesus was walking in the temple, in Solomon's porch.", [12, 17], 0, [F("jesus-walk", 960, 1090, 430, "left", "135:Jesus", idle="walk")], y=350)
S("136", "temple-winter", [F("priest-lamp", 960, 1080, 780, "up", 0)], [K("HANUKKAH", 880, 150, 160, "136:Hanukkah")], [GL(1150, 520, 480), MO(50)], sfx=["flame_whoosh", "stamp@136:Hanukkah"])
S("137", "temple-winter", [F("idol", 480, 1060, 700, idle="none", kf=[dict(t="137:clean", rot=-80, x=100, op=0)]), F("priest-lamp", 1330, 1080, 720, "right", "137:clean")], [B("MADE CLEAN", 880, 200, 104, "137:clean")], [], tr="fade", sfx=["thud@137:clean", "flame_whoosh@137:again"])
S("137:about", NIGHT, [F("priest-lamp", 340, 1010, 520), F("baby-trough", 1560, 960, 300, idle="none")], [K("160 YEARS", 940, 380, 140, "137:hundred")], [STAR], [D("line", 0, d="M620,740 L1340,740", w=20, c="#ffd23e", dur=1.2)], sfx=["whoosh_soft", "stamp@137:hundred"])
S("138", PAPER, [F("anna-bible", 1420, 1085, 840), F("bible-open", 620, 960, 520, "up", 0, idle="none")], [B("THE LAW OF MOSES", 640, 250, 84, "138:law")], sfx=["page_turn", "page_turn@138:Moses"])
S("139", PAPER, [F("anna-quiet", 1420, 1085, 840), F("bible-open", 620, 960, 520, idle="none")], [RD("NOT THERE", 660, 250, 150, "139:find")], [], [D("x", "139:find", x=620, y=700, s=4.5)], shake=["139:find"], sfx=["stamp@139:find"])
S("140", "temple-winter", [F("people", 960, 1070, 560, idle="cheer")], [K("PEOPLE STARTED IT", 880, 150, 104, "140:People"), Q("to say thank you", 880, 280, 80, "140:thank")], [MO(60), RAY(960, 300, .4)], sfx=["crowd_shout@140:thank"])
S("141", "temple-winter", [F("jesus-walk", 960, 1085, 760, "left", 0, idle="walk")], [K("JESUS IS THERE", 860, 130, 116, "141:Jesus")], [RAY(960, 420, .5), GL(960, 560, 560)], tr="flash", sfx=["choir_swell"])
S("142", "temple-winter", [F("jesus-walk", 480, 1085, 800), F("priest-lamp", 1380, 1080, 640)], [Q("did he light a lamp?", 860, 180, 76, "142:lit")], [], [D("qs", "142:lamp", x=960, y=420, w=500, hh=220, n=4)], sfx=["pop@142:lamp"])
S("143", "temple-winter", [F("jesus-walk", 480, 1085, 800)], [BU("Stop this. It isn't written.", 1200, 360, 66, "143:Stop")], [], [D("x", "143:written", z="top", x=1200, y=360, s=4.5)], sfx=["pop@143:Stop", "stamp@143:written"])
S("144", NIGHT, [F("host-explain", 400, 1090, 820)], [], [STAR], [D("check", items=[dict(t="NOT COMMANDED", at="144:missing", ok=False, mark=.2), dict(t="NOT AGAINST GOD", at="144:against", ok=True, mark=.2)], x=680, y=420, s=80, gap=200)], sfx=["stamp@144:missing", "ding@144:against"])
S("145", "library", [F("paul-write", 1280, 1080, 760, "right", 0)], [B("PAUL", 560, 260, 120, "145:Paul"), Q("they fight about days", 600, 430, 66, "145:fighting")], [GL(1280, 620, 420)], tr="fade", sfx=["stamp@145:Paul"])
V("146", "Romans 14:5", "One man esteems one day as more important. Another esteems every day alike. Let each man be fully assured in his own mind.", [13, 22], 0, [F("mark-happy", 300, 1090, 460, "up", "146:One"), F("anna-arms", 1620, 1090, 460, "up", "146:Another")], y=360)
S("147", NIGHT, [F("mark-happy", 480, 1085, 760), F("anna-arms", 1440, 1085, 760)], [K("KEEPS IT", 480, 160, 100, "147:keeps"), K("DOESN'T", 1360, 160, 100, "147:doesn't")], panels=[dict(x0=0, x1=960, color=RED), dict(x0=960, x1=1920, color=BLUE)], sfx=["stamp@147:keeps", "stamp@147:doesn't"])
S("148", "dining", [F("friends-table", 960, 1070, 700)], [B("NOBODY HAS TO LEAVE", 880, 170, 90, "148:leave")], tr="fade", sfx=["magic"])
S("149", "stable", [F("mark-open", 520, 1060, 600), F("baby-trough", 1300, 1000, 380, idle="none")], [K("FOR THE LORD", 860, 180, 130, "149:Lord")], [GL(1300, 760, 520)], sfx=["sparkle@149:Lord"])
SCORE("150", [2, 3], [3, 3], "150:Three", "mark")
GF("150:And", 7, [K("ONE BOX LEFT", 880, 170, 130, "150:one")], bg=NIGHT, s=1.9, y=1030, glow=1, rattle="150:box", fx=[STAR], sfx=["riser"])
# ================================================================= ACT 9
S("151", "dining", [F("friends-table", 960, 1070, 640)], [Q("all the paper is off", 880, 200, 80, "151:paper")], [MO(50, "#c22a2f", seed="p"), MO(50, "#f0b73a", seed="q"), MO(40, "#263c7c", seed="r")], [], tr="fade", sfx=["paper_snap", "paper_snap@151:floor"])
S("152", PAPER, [F("bible-open", 1420, 960, 480, idle="none")], [], [], [D("check", items=[dict(t="THE DATE", at="152:date", ok=False, mark=.4), dict(t="THE TREE", at="152:tree", ok=False, mark=.4), dict(t="THE COMMAND", at="152:command", ok=False, mark=.4)], x=350, y=300, s=84, gap=220)], sfx=["stamp@152:date+.4", "stamp@152:tree+.4", "stamp@152:command+.4"])
GF("153", 7, [], bg=NIGHT, s=1.1, y=860, fx=[STAR], sfx=["wind_gust"], cam=dict(z=[1.0, 1.2]))
GF("154", 7, [], [F("mark-open", 440, 1070, 640)], bg=NIGHT, x=1080, y=1000, s=1.7, open="154:opens", fx=[STAR], sfx=["riser", "choir_swell@154:opens+.4"])
S("155", "sheepfield", [], [B("NO DATE", 880, 250, 120, "155:date")], [], [D("dawn", 0, x=960, y=420, dur=1.4, op=.8, z="back")], bgBright=[1.4, .7, 0], tr="flash", bgBlur=0, sfx=["magic"])
S("156", "sheepfield", [F("shepherds", 480, 1070, 520, idle="shiver"), F("gabriel", 1330, 960, 700, "drop", "156:angel", idle="float", shadow=False)], [], [RAY(1330, 380, .6, at="156:angel"), MO(50, "#fff")], bgBlur=1, bgBright=[.5, 1.0, "156:angel"], sfx=["heartbeat@156:terrified", "choir_swell@156:angel"])
V("157", "Luke 2:10", "Don't be afraid, for behold, I bring you good news of great joy which will be to all the people.", [8, 12], 0, [F("gabriel", 960, 1100, 440, "up", 0, idle="float", shadow=False)], y=340)
S("158", "sheepfield", [F("angels-choir", 960, 1010, 720, "drop", "158:whole", idle="float", shadow=False)], [K("THE WHOLE SKY", 860, 130, 110, "158:sky")], [RAY(960, 420, .9), MO(90)], cam=dict(z=[1.2, 1.0]), tr="flash", sfx=["choir_swell", "crowd_shout@158:praise"])
V("159", "Luke 2:14", "Glory to God in the highest, on earth peace, good will toward men.", [0, 5], 0, [F("angels-choir", 960, 1090, 430, "up", 0, idle="float", shadow=False)], y=340)
S("160", "sheepfield", [F("angels-choir", 960, 640, 460, idle="float", shadow=False), F("shepherds", 480, 1070, 420), F("host-explain", 1500, 1090, 640, "right", "160:Look", flip=True)], [], [RAY(960, 300, .7)], sfx=["whoosh_soft"])
S("161", "sheepfield", [F("angels-choir", 960, 760, 500, idle="float", shadow=False), F("baby-trough", 960, 1050, 260, "pop", "161:Jesus", idle="none")], [K("CELEBRATING HIS BIRTH", 860, 130, 92, "161:celebrating")], [RAY(960, 420, .8), GL(960, 900, 400)], sfx=["sparkle@161:Jesus"])
S("162", "heaven", [F("bible-open", 960, 1010, 640, idle="none")], [K("IT IS IN THE BIBLE!", 880, 220, 130, "162:Bible")], [RAY(960, 620, .9), GL(960, 700, 700)], shake=["162:Bible"], tr="flash", sfx=["hit@162:Bible"])
S("163", "bethlehem", [F("shepherds-run", 960, 1050, 580, "left", 0, idle="run")], [B("NOBODY ORDERED IT", 860, 190, 88, "163:ordered")], [MO(40)], bgBlur=1, sfx=["whoosh_soft", "crowd_shout@163:praising"])
S("164", "stable", [F("wise-kneel", 620, 1040, 440, "left", 0), F("baby-trough", 1430, 1010, 330, idle="none")], [B("NO RULE ABOUT PRESENTS", 860, 190, 78, "164:rule")], [GL(1430, 800, 460), GL(700, 840, 300, at="164:treasures")], sfx=["whoosh_soft", "coin@164:treasures"])
S("165", "dining", [F("host-explain", 430, 1090, 860, "left", 0), F("tree", 1420, 1060, 760, idle="none")], [K("SO WHY?", 900, 200, 150, "165:why")], tr="fade", sfx=["pop"])
S("166", "heaven", [F("angels-choir", 960, 1060, 560, "up", "166:joy", idle="float", shadow=False)], [Q("the day isn't there", 880, 190, 80, "166:day"), K("THE JOY IS", 880, 360, 170, "166:joy")], [RAY(960, 420, .9), MO(90)], shake=["166:joy"], sfx=["choir_swell@166:joy", "hit@166:joy"])
S("167", "stable", [F("mary-sit", 1130, 1000, 420), F("joseph-staff", 1660, 1010, 560), F("baby-trough", 1390, 1010, 270, idle="none")], [], [GL(1390, 820, 420)], [D("check", items=[dict(t="DATE", at="167:date", ok=False, mark=.1), dict(t="TREE", at="167:tree", ok=False, mark=.1), dict(t="LAW", at="167:law", ok=False, mark=.1)], x=350, y=330, s=96, gap=190)], tr="fade", sfx=["stamp@167:date", "stamp@167:tree", "stamp@167:law"])
S("168", "stable", [F("mary-baby", 960, 1070, 880)], [K("A REASON", 480, 260, 120, "168:reason")], [GL(1010, 560, 520), MO(40)], cam=dict(z=[1.0, 1.25], y=[0, 60]), sfx=["magic@168:reason"])
S("169", "dining", [F("mark-happy", 720, 1085, 780), F("tree", 1420, 1060, 760, idle="none")], [B("FREE TO KEEP IT", 760, 140, 84, "169:keep")], sfx=["pop@169:keep"])
S("170", "dining", [F("anna-arms", 960, 1085, 780)], [B("FREE TO LEAVE IT", 860, 140, 84, "170:leave")], sfx=["pop@170:leave"])
S("171", "stable", [F("mark-open", 430, 1070, 560), F("anna-quiet", 1530, 1085, 720), F("baby-trough", 960, 1020, 330, idle="none")], [K("DON'T MISS HIM", 860, 160, 124, "171:miss")], [GL(960, 820, 560)], tr="fade", sfx=["heartbeat", "sparkle@171:party"])
S("172", "dining", [F("table-feast", 960, 1060, 520, idle="none")], [], [MO(60)], cam=dict(z=[1.0, 1.15]), tr="fade", sfx=["glass@172:food", "sparkle@172:lights", "paper_snap@172:presents"])
S("173", "dining", [F("chair", 960, 1040, 620, idle="none")], [Q("one empty chair", 860, 200, 96, "173:empty")], [DK(.62), GL(960, 700, 460)], [D("spot", 0, x=960, y=720, r=480)], cam=dict(z=[1.0, 1.3], y=[0, -40]), tr="black", sfx=["thud@173:chair"])
S("174", NIGHT, [F("mark-point", 480, 1085, 800), F("anna-arms", 1440, 1085, 800)], [K("MARK OR ANNA?", 860, 130, 130, "174:Mark")], panels=[dict(x0=0, x1=960, color=RED), dict(x0=960, x1=1920, color=BLUE)], sfx=["whip", "stamp@174:Mark"])
S("174:Are", "dining", [F("viewer", 460, 1085, 820, "left", 0)], [K("STILL THE SAME SIDE?", 1180, 240, 80, "174:side")], [], [D("qs", "174:picked", x=1200, y=620, w=900, hh=400, n=6)], sfx=["pop@174:side"])
S("175", "sheepfield", [F("viewer", 420, 1085, 820)], [Q("tell me below", 1200, 230, 80, "175:Tell")], [RAY(1200, 300, .4), MO(50)], [D("comment", "175:write", x=1240, y=560, text="Glory to God.")], tr="fade", sfx=["pop@175:write", "typing@175:write+.5", "choir_swell@175:Glory"])
S("176", "dining", [F("friends-table", 960, 1070, 720)], [K("STILL FRIENDS", 860, 160, 124, "176:friends")], [GL(960, 640, 560), MO(40)], tr="fade", sfx=["magic@176:friends"])
S("177", "bethlehem", [F("foe-search", 420, 1080, 760, "left", 0), F("baby-trough", 1420, 960, 240, "fade", "177:child", idle="none")], [RD("NEVER BORN", 880, 200, 124, "177:never")], [DK(.35), GL(1420, 860, 300, at="177:child")], tr="black", sfx=["boom_low", "heartbeat@177:never"])
S("178", NIGHT, [F("host-explain", 420, 1100, 820, "left", 0)], [K("WHY SATAN TRIED TO", 1220, 75, 58, 0), K("STOP CHRISTMAS", 1220, 155, 76, 0), Q("watch this next", 1240, 985, 56, "178:waiting")], [STAR], [D("photo", 0, x=1220, y=600, w=740, hh=520, rot=0, bg=bgf("stable"), figs=[fig("foe-loom", 50, 100), fig("baby-trough", 50, 32)])], sfx=["whoosh_soft", "ding@178:waiting"])

# ================================================================= times
def main():
    TOT = W["total"]; st = [max(0, T(s["at"]) - (0 if i == 0 else .07)) for i, s in enumerate(SH)]; st[0] = 0; out = []; sfx = []
    for i in range(len(st) - 1): assert st[i + 1] > st[i] + .45, (SH[i]["at"], SH[i + 1]["at"], st[i + 1] - st[i])
    def R(v, t0, key=None):
        if isinstance(v, str) and key in ("at", "end", "out", "x_at", "mark", "t", "rattle", "crossAt", "bw", "tear", "open", "hit") and re.match(r"^\d+(:[\w']+)?([+-][\d.]+)?$", v): return round(max(0, T(v) - t0), 3)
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
