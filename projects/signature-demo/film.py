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
# ================================================================= THE SIGNATURE DEMO
def PI(t, x, y, s, at=0, **k): return dict(k="pixel", text=t, x=x, y=y, s=s, at=at, **k)
def BA(a, b, at, bt, x=960, y=640): return dict(k="banner", text=" ", x=x, y=y, at=at, lines=[dict(t=a, at=at, c="k", s=100), dict(t=b, at=bt, c="o", s=140)])
def TH(t, sub, at=.2): return dict(k="third", text=t, sub=sub, at=at)
def CTX(quote, vref, items, **k): return D("context", 0, quote=quote, vref=vref, items=items, **k)
VIOLET = "#6a58c4"; HID = "adam-eve-hide"; IN = -9
S("0", VIOLET, [], [HA("he already knew", 1630, 880, 62, "0:knew", c="p")], [], [D("window", 0, x=960, y=590, s=.84, id="a", lit=[IN, IN, IN, IN], brk="0:answer+.35")], cam=dict(z=[1.0, 1.14]), shake=["0:answer+.35"], sfx=["why_chord", "why_break@0:answer+.35"])
S("1", "garden", [], [], [dict(k="dark", op=.25, c="#0a2a16", dur=.1)], [CTX('"Where are you?"', "Genesis 3:9", [dict(sc("heaven-gate", fig("hands-light", 50, 80, -4)), t="GOD", at="1:Where+.5"), dict(sc("garden", fig(HID, 50, 84)), t="TO ADAM", at="1:you+.35"), dict(sc("garden", fig("fruit-hand", 50, 50, 20)), t="AFTER THE FALL", at="1:you+.85")])], cam=dict(z=[1.0, 1.07]), tr="shatter", sfx=["boom_low", "pop@1:Where+.7", "pop@1:you+.55", "pop@1:you+1.05"])
S("2", "#c9d3e6", [], [HA("come closer", 300, 190, 92, "2:closer", c="k")], [], [D("step", 0, you=art("viewer-walk"), go="2:need-.1", grow="2:this", tx=760, **sc("garden", fig("eve-seth", 0, 0)))], cam=dict(z=[1.0, 1.05]), tr="fade", sfx=["whoosh_soft", "swoosh_up@2:need", "sparkle@2:this"])
S("3", "garden", [F(HID, 1240, 1060, 620)], [], [], [D("lamp", 0, img=art("lamp"), r=340, keys=[[0, 380, 560], ["3:hiding", 760, 760], ["3:trees", 1230, 700]], open="3:see")], cam=dict(z=[1.0, 1.1]), tr="iris", sfx=["flame_whoosh", "sparkle@3:see"])
S("4-.7", None, [], [], [], [D("depth", 0, levels=[dict(t="WHY?", at=0, c="w"), dict(t="WHY ASK?", at="4:why+.1", c="o"), dict(t="HE KNOWS!", at="4:ask+.3", c="r")])], color="#07060d", tr="through", sfx=["wind_gust", "boom_low@4:why+.1", "hit@4:ask+.3"])
S("5", "garden", [F("eve-stand", 520, 1070, 720)], [PI("SOMEONE ELSE", 1370, 330, 118, "5:someone", clear="5:first+.2")], [dict(k="grade", c="#7a6aa8", at="5:someone", dur=1.0, op=.7)], [], tr="fade", sfx=["wind_gust", "why_shadow@5:asked"])
S("6", "garden", [], [HA("nobody is standing there", 540, 250, 84, "6:nobody", c="w")], [dict(k="grade", c="#5a4a90", at=0, dur=.1, op=.85)], [D("shadow", 0, x=1220, y=990, h=800, skew=-10, shapes=[[0, art("eve-stand"), 0], ["6:nobody-.3", art("host-think"), 0], ["6:there-.25", art("lucifer-glory"), 0, -.72]])], cam=dict(z=[1.0, 1.16]), tr="black", sfx=["why_shadow", "why_shadow@6:nobody", "boom_low@6:there-.1"])
S("7", "garden", [F("eve-stand", 480, 1070, 700)], [BU("Has God really said?", 1180, 190, 96, "7:Has"), TAG("GENESIS 3:1")], [dict(k="grade", c="#5a4a90", at=0, dur=.1, op=.7)], [D("shadow", 0, x=1270, y=1010, h=700, skew=8, id=2, shapes=[[0, art("eve-stand"), 1]])], cam=dict(z=[1.03, 1.17]), sfx=["heartbeat", "pop@7:Has"])
S("8", "garden", [F(HID, 760, 1060, 560, kf=[dict(t="8:pulled", x=760), dict(t="8:away", x=1560)])], [ST(560, 220, ("PULLED", 150, "w", "8:pulled", dict(f="a")), ("AWAY", 230, "r", "8:away", dict(f="a", rot=-4)))], [GL(140, 500, 520), dict(k="grade", c="#5a4a90", at=0, dur=.1, op=.75)], [D("shadow", 0, z="back", x=1440, y=1090, h=1000, skew=-6, id=3, shapes=[[0, art("lucifer-glory"), 0, -.72]])], tr="whip", shake=["8:away"], sfx=["whip@8:pulled", "why_shadow@8:away"])
S("9", VIOLET, [], [ST(1400, 330, ("CLUE 1", 92, "w", "9:one"), ("calls them", 104, "p", "9:calls", dict(it=1)), ("BACK", 250, "o", "9:back", dict(f="a", rot=-3)))], [], [D("window", 0, x=600, y=600, s=.84, id="b", lit=["9:one"])], cam=dict(z=[1.0, 1.1]), tr="shatter", shake=["9:one+.5"], sfx=["whoosh_soft", "why_note1@9:one+.45"])
S("10", "#6b4fa8", [], [], [], [D("geode", 0, x=960, y=540, s=1.18, word="WHERE ARE YOU?", fs=158, old="\u05d0\u05b7\u05d9\u05b6\u05bc\u05db\u05b8\u05bc\u05d4", say="AYEKAH", crack="11:Ayekah")], cam=dict(z=[1.0, 1.14]), tr="fade", shake=["11:Ayekah"], sfx=["stone_roll", "stone_roll@10:only", "hit@11:Ayekah", "sparkle@11:Ayekah+.2"])
S("12", VIOLET, [], [ST(470, 300, ("CLUE 2", 92, "w", "12:two"), ("A TRAP", 170, "w", "12:trap-.3", dict(f="a", strike="12:trap+.25")), ("A CALL", 230, "o", "12:call-.1", dict(f="a", rot=-3)))], [], [D("window", 0, x=1290, y=600, s=.84, id="c", lit=[IN, "12:two"])], cam=dict(z=[1.0, 1.1]), tr="slide", shake=["12:two+.5"], sfx=["page_turn", "why_note2@12:two+.45", "stamp@12:trap+.25", "ding@12:call"])
S("13", "library", [F("host-stop", 1430, 1100, 880)], [HA("careful...", 640, 170, 110, 0, c="k")], [], [D("truth", "13:says", kind="says", x=640, y=440, s=104), D("truth", "13:doesn't", kind="unknown", x=660, y=720, s=92, rot=4)], sfx=["paper_snap", "stamp@13:says+.15", "stamp@13:doesn't+.15"])
S("14", None, [], [], [], [D("bloom", 0, z="back", x=700, y=720, go="14:father", **sc("garden", fig("hands-light", 74, 52, -4), fig(HID, 34, 50, 4))), D("truth", "14:many", z="front", kind="believe", x=900, y=170, s=92, rot=-3)], color="#777777", cam=dict(z=[1.0, 1.12]), tr="fade", sfx=["wind_gust", "stamp@14:many+.15", "choir_swell@14:father"])
S("15", "#5b2f1c", [], [BU("Where is Abel?", 960, 180, 84, "15:Where", end="16-.05"), BU("What are you doing here?", 960, 180, 84, "16:What")], [], [D("scroll", 0, scenes=[dict(sc("field", fig("cain-alone", 34, 82), fig("abel-down", 74, 22, 4)), t="CAIN  Genesis 4:9", at=0), dict(sc("desert-road", fig("prophet", 50, 88)), t="ELIJAH  1 Kings 19:9", at="16-.35")])], cam=dict(z=[1.0, 1.07]), tr="tear", sfx=["page_turn", "stone_roll", "pop@15:Where", "whip@16-.3", "pop@16:What"])
S("17", "heaven-gate", [F("hands-light", 960, 1120, 560, "up", 0, idle="float", shadow=False)], [HO("HE KNEW", 960, 300, 380, 0, fill="17:knew", c="o"), HA("every single time", 960, 560, 104, "17:Every", c="k")], [RAY(960, 420, .5)], tr="iris", sfx=["heartbeat", "ding@17:Every"])
S("18", "bethlehem", [F("jesus-walk", 420, 1090, 820, "fade", "18:one-.2", kf=[dict(t="18:one", x=420), dict(t="18:walked+.6", x=1120)])], [GI("?", 960, 500, 980, 0, c="o")], [GL(960, 480, 720)], cam=dict(z=[1.0, 1.16]), tr="black", sfx=["riser", "choir_swell@18:got", "thud@18:walked"])
S("19", None, [], [TH("LUKE 19:10", "the Son of Man came", 0), dict(k="banner", text=" ", x=1010, y=700, at="19:seek", lines=[dict(t="TO SEEK", at="19:seek", c="k", s=104), dict(t="AND TO SAVE", at="19:save-.2", c="o", s=126)])], [], [D("stitch", 0, z="back", a=sc("garden", fig(HID, 46, 46, 26)), b=sc("sheepfield", fig("jesus-hug", 48, 74, 6)), go="19:Son", dur=2.0, pull="19:save-.15")], cam=dict(z=[1.0, 1.08]), color="#2a1c14", tr="shatter", shake=["19:save"], sfx=["paper_snap", "swoosh_up@19:Son", "swoosh_up@19:came", "why_note2@19:save", "stamp@19:lost"])
S("20", VIOLET, [], [HA("clue 3", 1440, 300, 130, "20:three", c="p")], [], [D("window", 0, x=700, y=600, s=.84, id="d", lit=[IN, IN, "20:three"])], cam=dict(z=[1.0, 1.1]), tr="slide", shake=["20:three+.5"], sfx=["page_turn", "why_note3@20:three+.45"])
S("20:God", None, [], [ST(1400, 160, ("INFORMATION", 120, "w", "20:information", dict(f="a", strike="20:He")), ("ADAM", 280, "o", "20:Adam", dict(f="a", rot=-3)))], [], [D("bloom", 0, z="back", x=560, y=720, go="20:He", **sc("garden", fig(HID, 32, 56, 2)))], color="#777777", cam=dict(z=[1.0, 1.15]), sfx=["wind_gust", "stamp@20:He", "choir_swell@20:Adam"])
S("21", "#3f3390", [], [HA("one piece left", 1500, 700, 100, "21:one", c="y")], [], [D("window", 0, x=960, y=590, s=.84, id="e", lit=[IN, IN, IN]), D("ring", "21:piece", x=960, y=810, rx=120, ry=100, c="y")], cam=dict(z=[1.02, 1.14]), tr="fade", sfx=["wind_gust", "heartbeat@21:piece"])
S("22", "#3f3390", [], [], [], [D("window", 0, x=960, y=590, s=.84, id="f", lit=[IN, IN, IN, "22:you"], pic=bgf("garden"), you=art("viewer"))], cam=dict(z=[1.1, 1.02]), shake=["22:you+.5"], sfx=["whoosh_soft", "why_note4@22:you+.45", "why_chord@22:you+.7"])
S("23", "street", [F("viewer-sad", 1180, 1060, 620)], [HA("still asking", 520, 330, 120, "23:still", c="w")], [dict(k="grade", c="#2c376e", at=0, dur=.1, op=.8)], [D("lamp", 0, img=art("lamp"), r=300, keys=[[0, 300, 640], ["23:tonight", 700, 700], ["23:asking-.1", 1170, 720]], open="23:asking+.5")], tr="fade", sfx=["flame_whoosh", "heartbeat@23:still"])
S("24", VIOLET, [F("viewer", 640, 1120, 560)], [ST(560, 90, ("WHERE", 200, "w", 0, dict(f="a")), ("ARE YOU?", 235, "o", "24:are", dict(f="a", rot=-3)))], [], [D("window", 0, z="back", x=1370, y=600, s=.86, id="g", lit=[IN, IN, IN, IN], pic=bgf("garden"), you=art("viewer"))], cam=dict(z=[1.0, 1.1]), tr="shatter", sfx=["why_chord"])
_n = len(SH)
for _i, _s in enumerate(SH):  # the candle burns down through the whole film
    if not any(g["k"] in ("window", "step", "scroll", "geode", "context") for g in _s["dev"]): _s["dev"].append(D("candle", 0, z="top", x=1836 if _s["at"] in ("13", "19") else 84, y=1040, p=[_i / _n, (_i + 1) / _n], d=4))

# ================================================================= times
def main():
    TOT = W["total"]; st = [max(0, T(s["at"]) - (0 if i == 0 else .07)) for i, s in enumerate(SH)]; st[0] = 0; out = []; sfx = []
    for i in range(len(st) - 1): assert st[i + 1] > st[i] + .45, (SH[i]["at"], SH[i + 1]["at"], st[i + 1] - st[i])
    def R(v, t0, key=None):
        if isinstance(v, str) and key in ("at", "end", "out", "x_at", "mark", "t", "rattle", "crossAt", "bw", "tear", "open", "hit", "fill", "strike", "hud", "cross", "tick", "mean", "clear", "join", "show", "pull", "flip", "close", "pick", "starsAt", "crack", "go", "grow", "brk", "lit", "shapes") and re.match(r"^\d+(:[\w']+)?([+-][\d.]+)?$", v): return round((T(v) - t0) if key == "lit" else max(0, T(v) - t0), 3)
        if isinstance(v, dict): return {k: R(q, t0, k) for k, q in v.items()}
        if isinstance(v, list) and key in ("fly", "keys", "go", "shapes") : return [[round(max(0, T(a[0]) - t0), 3) if isinstance(a[0], str) else a[0], *a[1:]] for a in v]
        if isinstance(v, list): return [R(q, t0, key if key in ("shake", "lit") else None) for q in v]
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
