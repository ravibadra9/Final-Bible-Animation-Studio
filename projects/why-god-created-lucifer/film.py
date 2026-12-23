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
S("9", "#f3efe6", [F("people", 420, 1190, 330, "up", "9:most")], [ST(960, 60, ("3 CLUES", 150, "o", "9:three")), HA("most people stop here", 520, 850, 62, "9:stop", c="r", rot=-5)], [dict(k="grid", dur=.01)], [D("medal", 0, x=430, y=520, r=200, label="CLUE 1", **sc("heaven-gate", fig("lucifer-glory", 50, 88))), D("medal", "9:three-.1", x=960, y=520, r=200, label="CLUE 2", mark="?", c="#58b7ff", color="#263c7c", figs=[]), D("medal", "9:three+.25", x=1490, y=520, r=200, label="CLUE 3", mark="?", c="#f0301f", color="#8f1d24", figs=[]), D("ring", "9:people", x=430, y=520, rx=250, ry=240)], cam=dict(z=[1.0, 1.06]), tr="whip", sfx=["pop", "pop@9:three-.1", "pop@9:three+.25", "typing@9:stop", "swoosh_up@9:first"])
SH[-1]["layers"] = []
S("10", None, [], [dict(ST(960, 60, ("ABOUT SATAN", 110, "w", "10:isn't", dict(strike="10:Satan+.2"))))], [], [D("cinema", 0, z="back", **sc("war", fig("foe-rage", 50, 92)))], cam=dict(z=[1.0, 1.08]), color="#1a1016", sfx=["wind_gust", "stamp@10:Satan+.2"])
S("11", "heaven-gate", [F("viewer", 960, 1200, 1010, "up", 0)], [GI("YOU", 960, 480, 900, "11:you", c="o")], [RAY(960, 420, .7), MO(70)], [], cam=dict(z=[1.0, 1.22]), tr="through", shake=["11:you"], sfx=["choir_swell", "boom_low@11:you"])

# ================================================================= times
def main():
    TOT = W["total"]; st = [max(0, T(s["at"]) - (0 if i == 0 else .07)) for i, s in enumerate(SH)]; st[0] = 0; out = []; sfx = []
    for i in range(len(st) - 1): assert st[i + 1] > st[i] + .45, (SH[i]["at"], SH[i + 1]["at"], st[i + 1] - st[i])
    def R(v, t0, key=None):
        if isinstance(v, str) and key in ("at", "end", "out", "x_at", "mark", "t", "rattle", "crossAt", "bw", "tear", "open", "hit", "fill", "strike", "hud", "cross", "tick", "mean") and re.match(r"^\d+(:[\w']+)?([+-][\d.]+)?$", v): return round(max(0, T(v) - t0), 3)
        if isinstance(v, dict): return {k: R(q, t0, k) for k, q in v.items()}
        if isinstance(v, list) and key in ("fly", "keys") : return [[round(max(0, T(a[0]) - t0), 3) if isinstance(a[0], str) else a[0], *a[1:]] for a in v]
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
