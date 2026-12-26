"""Why Do Christians Wear a Cross (20 minutes, 16:9). The plan and the shots live in ONE place, shots.py: every sentence has a feeling, a reason (why), a device, a place, people, text, transition, camera and sound.
  python film.py --plan   -> analysis.json + checklist.json from shots.py (before the voice)
  python film.py          -> build/film.json (after align.py)
A(n, device, feeling, why, place, people, ...) = a new shot for sentence n | B = one more shot inside the same sentence | E = the shot goes on | VV = a Bible page. ":word" = the moment he says this word in this sentence."""
import sys, re, json; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts")); from filmlib import *; import filmlib
from device_brain import CINE
PLAN = {}; CAMN = ["push", "slide", "pull", "rise", "push", "pull", "slide"]; TRN = ["cut", "fade", "cut", "slide", "cut", "whip", "cut", "iris", "cut", "through", "cut", "blur"]; cnt = [0, 0]
CAMV = dict(push=dict(z=[1.0, 1.06]), pull=dict(z=[1.07, 1.0]), slide=dict(z=[1.05, 1.05], x=[26, -26], e="lin"), rise=dict(z=[1.05, 1.05], y=[18, -22]), shake=dict(z=[1.02, 1.05]), still=dict(z=[1.0, 1.0]))
def fx_(v, n):
    if isinstance(v, str) and re.match(r"^:[A-Za-z][\w']*([+-][\d.]+)?$", v): return f"{n}{v}"
    if isinstance(v, dict): return {k: fx_(q, n) for k, q in v.items()}
    if isinstance(v, (list, tuple)): return [fx_(q, n) for q in v]
    return v
def ppl(s): return [fig(q.split()[0], *map(float, q.split()[1:4]), flip=q.split()[-1] == "f") for q in s.split(",") if q.strip()] if s else []
LOOKS = {"stack", "giant", "hollow", "hand", "slam", "sign", "pixel", "type", "banner", "third", "rank", "whisper", "neon", "tiles", "define", "chapter", "dict"}
snd = lambda sfx, n: [(f"{s.split('@')[0]}@{n}{s.split('@')[1]}" if "@:" in s else s) for s in sfx]
def note(n, dev, feel, why, X, tr, cam, sfx, place, people, t):
    p = PLAN.setdefault(n, dict(device=[], feeling=feel, why=why, look="none", trans=tr, cam=cam, sound=[], shows=[])); p["device"] += [d for d in dev if d not in p["device"]]
    if p["look"] == "none": p["look"] = next((x["k"] for x in X if x["k"] in LOOKS), "inside" if t and dev and dev[0] in CINE else "none")
    p["sound"] += [s.split("@")[0] for s in sfx]; p["shows"].append(" ".join(x for x in (", ".join(q.split()[0].replace("-", " ") for q in people.split(",")) if people else "", "in " + place.replace("-", " ") if place and place[0] != "#" else "", f'the words "{t}"' if t else "") if x))
def A(n, dev, feel, why, place="", people="", tr=None, cam=None, sfx=(), X=(), L=(), fx=(), more=(), at="", blur=None, sh=(), dat=0, **q):
    if "N" in q: nn = q.pop("N")
    else: nn = None
    X, L, more, q = [fx_(x, n) for x in X], [l and fx_(l, n) for l in L], [fx_(m, n) for m in more], fx_(q, n); dat = fx_(dat, n)
    if tr is None: tr = TRN[cnt[0] % len(TRN)]; cnt[0] += 1
    if cam is None: cam = CAMN[cnt[1] % len(CAMN)]; cnt[1] += 1
    if nn is not None: q["n"] = nn
    cv = dict(k=[fx_(k, n) for k in cam]) if isinstance(cam, list) else CAMV[cam]; cn = "travel" if isinstance(cam, list) else cam; k, _, z = dev.partition("/"); t = q.get("t") if k in CINE else ""
    if k == "figure": ds, bg = [], place
    elif k in CINE: ds, bg = [D(k, 0, z=z or "back", **{**(sc(place, *ppl(people)) if place and place[0] != "#" else dict(color=place or "#101018", figs=ppl(people))), **q})], "#000000"
    else: ds, bg = [D(k, dat, **{**({"z": z} if z else {}), **q})], place
    S(f"{n}{at}", bg, L, X, list(fx), ds + more, cam=cv, tr=tr, sfx=snd(sfx, n), shake=[fx_(s, n) for s in sh], **({"bgBlur": 3 if blur is None else blur} if bg[:1] != "#" else {}))
    note(n, [k] + [m["k"] for m in more if m["k"] in ("btn", "poll", "progress", "peek")], feel, why, X, tr, cn, sfx, place, people, t)
def B(n, at, dev, place="", people="", **k): p = PLAN[n]; A(n, dev, p["feeling"], p["why"], place, people, at=at, **k)
def E(n, feel, why, X=(), dev=(), sfx=(), sh=(), L=()):
    X = [fx_(x, n) for x in X]; s = filmlib.SH[-1]; s["texts"] += X; s["dev"] += [fx_(d, n) for d in dev]; s["layers"] += [fx_(l, n) for l in L]; s["shake"] = list(s.get("shake", [])) + [fx_(q, n) for q in sh]; s["sfx"] += [f"{q.split('@')[0]}@{n}{q.split('@')[1] if '@' in q else ''}" for q in sfx]; note(n, ["="], feel, why, X, "cut", "still", sfx, "", "", "")
def VV(n, ref, text, hl, feel, why, col, L=(), x=960, y=390, s=66, cols=34, tr="slide", sfx=("page_turn",)): L = [l and fx_(l, n) for l in L]; V(str(n), ref, text, hl, 0, list(L), col=col, x=x, y=y, s=s, cols=cols, tr=tr, sfx=snd(sfx, n)); PLAN[n] = dict(device=["verse"], feeling=feel, why=why, look="verse", trans=tr, cam="push", sound=list(sfx), shows=[f"the page {ref}, the words light up with the voice"])
_PI = PI; PIX = 1
def PI(t, x, y, s, at=0, **k): return _PI(t, x, y, s, at, **{"clear": at, **k})  # without clear= a pixel word stays unreadable for ever
def WH(t, s=70, at=0, y=930, **k): return dict(k="whisper", text=t, at=at, s=s, y=y, **k)
def SG(t, x, y, s, at=0, leg=900): return dict(k="sign", text=t, x=x, y=y, s=s, at=at, leg=max(1, leg))
def tk(t, x, y, z, d=.8): return dict(t=t, x=x, y=y, z=z, d=d)
exec(compile((Path(__file__).parent / "shots.py").read_text(encoding="utf8"), "shots.py", "exec"))
filmlib.NOTE = {"lines": ["For Bible study and education. Artistic illustrations. Pictures and voice were made with AI tools.", "This video is not against any church. Please check every verse in your own Bible."], "from": .4, "to": 8.4}  # disclaimer (owner, 2026-12-26)
last = None  # never the same special transition twice in a row
for s in filmlib.SH:
    if s["trans"] == "cut": continue
    if s["trans"] == last: s["trans"] = next(t for t in (("tear", "fade") if s.get("verse") else ("cut",)) if t != last)
    if s["trans"] != "cut": last = s["trans"]
for n in PLAN: PLAN[n]["trans"] = next((s["trans"] for s in filmlib.SH if re.match(rf"{n}(:|$)", s["at"])), "cut")
last = None
for n in sorted(PLAN):  # the same rule seen sentence by sentence (shots inside a sentence do not count there)
    t = PLAN[n]["trans"]
    if t != "cut" and t == last:
        q = next(s for s in filmlib.SH if re.match(rf"{n}(:|$)", s["at"])); t = q["trans"] = PLAN[n]["trans"] = "tear" if q.get("verse") else "cut"
    if t != "cut": last = t
if "--plan" in sys.argv:
    H = Path(__file__).parent; J = json.loads((H / "analysis.json").read_text(encoding="utf8")); C = json.loads((H / "checklist.json").read_text(encoding="utf8"))
    J["film"] = dict(one_line="A necklace goes on trial. The Bible never says wear a cross, but Jesus did say: carry one.", master_picture="One small golden cross on the table of a courtroom. It lies there in the first act, and at the end it is picked up in another way.", secret="Not around your neck, on your shoulder: Luke 9:23.", feeling_curve="uneasy, horror, tender, secret, wonder, quiet, accused, defended, awe, shock, deep, warm, serious, free", colours="wood and gold for the court, red dusk for Rome, bronze for the desert, blue night for Macrina and Nicodemus", speed="fast in the first minute, slow at Macrina, quick for the snakes, very quiet before 'on your shoulder'")
    print("sentences without a decision:", [q["n"] for q in J["lines"] if q["n"] not in PLAN])
    MOVE = dict(push="the camera goes closer", pull="the camera shows more and more", slide="the camera goes along", rise="the camera rises", shake="the picture is hit on the word", still="only the picture itself moves", travel="the camera walks from point to point")
    for q, c in zip(J["lines"], C["lines"]):
        p = PLAN.get(q["n"])
        if not p: continue
        q.update(device="+".join(p["device"]), feeling=p["feeling"], why=p["why"], meaning=p["why"].split(":")[0].split(",")[0], shows=(lambda t: t if len(t) > 9 or not t else t + ", " + "+".join(p["device"]))("; ".join(x for x in p["shows"] if x)) or "the picture stays and the words land", moves=MOVE[p["cam"]], sound=", ".join(p["sound"]) or "room tone"); c.update(device=q["device"], look=p["look"], trans=p["trans"], cam=p["cam"])
    (H / "analysis.json").write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf8"); (H / "checklist.json").write_text(json.dumps(C, ensure_ascii=False, indent=1), encoding="utf8")
else: main()
