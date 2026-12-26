"""SHARED FILM TOOLS (one place for all films). In projects/<slug>/film.py: see projects/_template/film.py"""
import json, re, sys
from pathlib import Path
H = Path(sys.argv[0]).resolve().parent; AR = json.loads((H / "build/art.json").read_text()); W = json.loads((H / "build/words.json").read_text(encoding="utf8")); LN = W["lines"]
N = {}
for k in sorted(AR): N[k[3:-3]] = k
SHORT = __import__("os").environ.get("FORMAT", "") == "tall" or ((H / "script.md").exists() and bool(re.search(r"(?im)^\W*format:\s*9:16", (H / "script.md").read_text(encoding="utf8"))))   # a Short: x 0..1080, y 0..1920, words between y 150 and 1500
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
NOTE = None   # disclaimer strip: filmlib.NOTE = dict(lines=[...], from_=...) is written as {lines, from, to}
SH = []; AC = 0
CAMS = [dict(z=[1.02, 1.17]), dict(z=[1.18, 1.03]), dict(z=[1.11, 1.11], x=[70, -70], e="lin"), dict(z=[1.03, 1.17], y=[28, -34]), dict(z=[1.11, 1.11], x=[-70, 70], e="lin")]
def S(at, bg=None, L=(), X=(), fx=(), dev=(), cam=None, tr="cut", sfx=(), **k):
    d = dict(at=at, layers=[l for l in L if l], texts=list(X), fx=list(fx), dev=list(dev), cam=cam or CAMS[len(SH) % 5], trans=tr, sfx=list(sfx), **k)
    if bg: (d.update(bg=bgf(bg)) if not bg.startswith("#") else d.update(color=bg))
    SH.append(d)
SKY, LILAC, ROSE, MINT, PEACH = "#a9d3ee", "#cfc0ee", "#f3bcae", "#b9deb2", "#f7d2a4"
def V(at, ref, text, hl, end, L=(), sfx=("page_turn",), **k):
    """Bible page: every word lights up exactly when it is spoken. Every page has its own colour and its own picture (no two alike)."""
    S(at, k.pop("col", PAPER), L, tr=k.pop("tr", "slide"), sfx=sfx, cam=k.pop("cam", dict(z=[1.0, 1.05]) if SHORT else dict(z=[1.0, 1.12], x=[30, -58])), verse=dict(ref=ref.upper(), text=text, hl=hl, line=int(re.match(r"\d+", at)[0]), **k))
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
def PI(t, x, y, s, at=0, **k): return dict(k="pixel", text=t, x=x, y=y, s=s, at=at, **k)
def BA(a, b, at, bt, x=960, y=640): return dict(k="banner", text=" ", x=x, y=y, at=at, lines=[dict(t=a, at=at, c="k", s=100), dict(t=b, at=bt, c="o", s=140)])
def TH(t, sub, at=.2): return dict(k="third", text=t, sub=sub, at=at)
def CTX(quote, vref, items, **k): return D("context", 0, quote=quote, vref=vref, items=items, **k)
VIOLET, HID, IN = "#6a58c4", "adam-eve-hide", -9
GRID = dict(k="grid", dur=.01)

# ================================================================= times
def main():
    import subprocess; sys.path.insert(0, str(Path(__file__).parent)); from edit_checklist import OLDFILMS
    if H.name not in OLDFILMS and subprocess.run([sys.executable, "-X", "utf8", str(Path(__file__).parent / "edit_checklist.py"), str(H), "--check"]).returncode: sys.exit("STOP: first the editor's checklist, then the shots (locked, owner 2026-12-24)")
    TOT = W["total"]; st = [max(0, T(s["at"]) - (0 if i == 0 else .07)) for i, s in enumerate(SH)]; st[0] = 0; out = []; sfx = []
    for i in range(len(st) - 1): assert st[i + 1] > st[i] + .45, (SH[i]["at"], SH[i + 1]["at"], st[i + 1] - st[i])
    TIMEKEY = {"at", "end", "out", "x_at", "mark", "rattle", "crossAt", "bw", "tear", "open", "hit", "fill", "strike", "hud", "cross", "tick", "mean", "clear", "join", "show", "pull", "flip", "close", "pick", "starsAt", "crack", "go", "grow", "brk", "lit", "times", "shapes", "keys", "fly", "paid", "drop", "t"}
    def R(v, t0, key=None):  # "12:word+.3" anywhere = a time; "12" alone only in time fields
        if isinstance(v, str) and (re.match(r"^\d+:[A-Za-z][\w']*([+-][\d.]+)?$", v) or (key in TIMEKEY and key != "t" and re.match(r"^\d+([+-][\d.]+)?$", v))): return round((T(v) - t0) if key == "lit" else max(0, T(v) - t0), 3)
        if isinstance(v, dict): return {k: R(q, t0, k) for k, q in v.items()}
        if isinstance(v, list) and key in ("fly", "keys", "go", "shapes") and v and isinstance(v[0], list): return [[round(max(0, T(a[0]) - t0), 3) if isinstance(a[0], str) else a[0], *a[1:]] for a in v]
        if isinstance(v, list): return [R(q, t0, key if key in ("shake", "lit", "times") else None) for q in v]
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
    (H / "build/film.json").write_text(json.dumps(dict(video=dict(**({"format": "9:16"} if SHORT else {}), fps=30, scenes=sc, logo="logo.png", audio="film_mix.wav", **({"note": NOTE} if NOTE else {})))), encoding="utf8"); (H / "build/film_sfx.json").write_text(json.dumps(dict(sfx=sfx, starts=st)))
    d = [x["d"] for x in out]; print(len(out), "shots", round(sum(d) / 60, 2), "min, middle", sorted(d)[len(d) // 2], "longest", [(SH[i]["at"], round(x, 1)) for i, x in enumerate(d) if x > 7.5]); print("late starts", LATE); print("sounds", len(sfx), "missing art", sorted(MISS))
