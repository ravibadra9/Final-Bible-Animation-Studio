"""THE OLD COLLECTION, every device once (Kit7 + Kit8), wide and tall. python reel.py -> build/wide.json + build/tall.json ; sheet.py draws the pictures. Every line is also the example for docs/OLD_DEVICES.md"""
import json; from pathlib import Path
H = Path(__file__).parent; ART = H.parent / "mix-test/build/public/art"; ART = ART if ART.exists() else H.parent / "why-god-created-lucifer/build/public/art"; MISS = set()
def a(n):
    for p in ("ch", "pr"):
        q = sorted(ART.glob(f"{p}-{n}-0*.png"))
        if q: return "art/" + q[0].name
    MISS.add(n); return "logo.png"
def f(n, x=50, h=70, b=4, flip=False): return dict(img=a(n), x=x, h=h, b=b, flip=flip)
def sc(b, *g, **k): return dict(bg=f"art/bg-{b}-01.jpg", figs=list(g), **k)
X = {}
def S(k, place, d=2.4, **q): X[k] = (place, d, dict(k=k, at=0, **q))
I = lambda *w, s=.2, g=.4: [dict(t=x, at=round(s + g * i, 2)) for i, x in enumerate(w)]
DS = lambda s=.2, g=.45: [sc("forest", f("cal-december"), t="DECEMBER", at=s), sc("garden", f("cal-spring"), t="SPRING", at=s + g), sc("autumn", f("cal-september"), t="SEPTEMBER", at=s + 2 * g)]
# ---- part 1 (Kit7)
S("pause", "living-room", s=1.1); S("disc", "night-count", imgs=[a("people"), a("shepherds"), a("anna-happy"), a("mark-happy")], num=[2000000000, 1.2], w=1000)
S("pointers", "stable", items=[dict(t="JOSEPH", x=300, y=420, tx=420, ty=700, at=.2, c="r"), dict(t="MARY", x=780, y=400, tx=640, ty=700, at=.6)]); S("duel", "library", stamp="NO DATE", a=dict(sc("library"), figs2=[dict(img=a("scribe"), h=640, x=430)], t="MATTHEW", at=0, no=.7, tint="#5a86d8"), b=dict(sc("upper-room"), figs2=[dict(img=a("tertullian"), h=640, x=1450, flip=True)], t="LUKE", at=.6, no=1.2, tint="#f0a04a"))
S("pills", "upper-room", items=[dict(t="A DAY IN APRIL?", at=.1), dict(t="A DAY IN MAY?", at=.5), dict(t="DECEMBER 25", at=.9, rej=2.0)]); S("arches", "palace-dark", items=DS()); S("stage", "palace-dark", hops=[0, .7, 1.4], items=[dict(img=a("cal-december")), dict(img=a("cal-spring")), dict(img=a("cal-september"))])
S("timer", "courtyard", **{"from": 480}); S("page", "library", ref="LUKE 1", fs=52, lines=["There was in the days of Herod, the king of Judea,", "a certain priest named Zacharias,", "of the priestly division of Abijah."], hl=[2, .8]); S("crackword", "sheepfield", t="THE FAMOUS CLUE", go=1.6); S("quietline", "bedroom", t="Is that you?"); S("notes", "living-room", **{"from": [[300, 900], [760, 900]]})
# ---- part 2 (Kit8)
S("shelf", "library", items=[dict(t="LAW", img=a("moses-lead"), at=.1), dict(t="KINGS", img=a("david-harp"), at=.4), dict(t="PROPHETS", img=a("prophet"), at=.7), dict(t="GOSPEL", img=a("jesus-teach"), at=1.0)]); S("wordcloud", "garden", img=a("job"), words=I("BETRAYED", "ALONE", "SICK", "MOCKED", "POOR", "FAITHFUL", g=.25))
S("columns", "street", a="FEAR", b="FAITH", items=[dict(t="hide", to=0, at=.2), dict(t="pray", to=1, at=.7), dict(t="run", to=0, at=1.1), dict(t="stay", to=1, at=1.5)]); S("roadmap", "desert-road", you=a("viewer-walk"), items=I("EGYPT", "RED SEA", "SINAI", "HOME", s=.1, g=.7), d=2.8)
S("stairs", "temple", you=a("viewer"), items=I("PRAY", "WAIT", "TRUST", "WALK", g=.5)); S("hexes", "palace-dark", items=DS(.1, .3), pick=[2, 1.6]); S("orbit", "night-count", t="GRACE", items=I("free", "for all", "today", "undeserved", "costly", g=.3)); S("loop", "heaven", a=sc("garden", f("adam-eve-hide", 50, 60), t="THE GARDEN"), b=sc("jewelcity" if 0 else "heaven-gate", f("people", 50, 40), t="THE CITY"), go=.7)
S("chiasm", "library", items=[dict(t="GARDEN", at=.1), dict(t="PROMISE", at=.35), dict(t="THE CROSS", at=1.4), dict(t="PROMISE KEPT", at=.85), dict(t="GARDEN CITY", at=1.1)]); S("giants", "war", items=[dict(img=a("viewer"), t="YOU", at=.1), dict(img=a("herod-rage"), t="THE KING", at=.6), dict(img=a("foe-point"), t="THE ENEMY", at=1.2, sil=1)])
S("rec", "golgotha", **sc("golgotha", f("jesus-cross", 50, 78)), t="JERUSALEM, FRIDAY, 9 AM"); S("puppeteer", "herod", hand=a("foe-hand"), figs=[dict(img=a("princes")) if 0 else dict(img=a("persian-king")), dict(img=a("herod-smile"))]); S("cards", "bedroom", scenes=[sc("garden", f("adam-eve-hide", 50, 60), t="ADAM", at=.1), sc("nile", f("basket-baby", 50, 40), t="MOSES", at=.5), sc("stable", f("mary-baby", 50, 80), t="JESUS", at=.9)])
S("strips", "palace-dark", scenes=DS(0, .35)); S("gavel", "palace-dark", t="NOT GUILTY", go=.9); S("pulse", "palace-dark", t="THREE TIMES", times=[.6, 1.2, 1.8], dur=2.6, d=2.6); S("dial", "night-count", labels=["PRIDE", "MONEY", "FAME", "JESUS", "FEAR", "WORK"], to=3, go=1.6)
S("bookstacks", "library", left=I("ISAIAH 7", "MICAH 5", "PSALM 22", g=.4), right=I("MATTHEW 1", "LUKE 2", "JOHN 19", s=.4, g=.4)); S("bubblepic", "library", img=a("host-explain"), **sc("stable", f("mary-baby", 50, 84))); S("peek", "garden", img=a("foe-peek"), side="right"); S("cage", "palace-dark", img=a("viewer-sad"), words=["GUILT", "SHAME", "FEAR", "DEBT", "LIES"], go=1.5)
S("rails", "map", rails=[dict(t="ISRAEL", at=.1, marks=[dict(t="DAVID", p=.35, at=.6), dict(t="EXILE", p=.75, at=1.0)]), dict(t="BABYLON", at=.3, marks=[dict(t="FALLS", p=.85, at=1.2)]), dict(t="ROME", at=.5, marks=[dict(t="JESUS", p=.6, at=1.5)])]); S("strikeout", "street", a="GOOD LUCK", b="GOD'S PLAN", go=.9); S("summit", "nile", you=a("viewer-walk"), items=I("DOUBT", "FAILURE", "MERCY", s=.1, g=.8), d=2.8)
S("reasons", "autumn", head="WHY SEPTEMBER?", items=I("THE PRIEST", "THE SHEEP", "THE FEAST", s=.1, g=.75), d=2.6); S("circles", "heaven", a=sc("garden", f("adam-eve-hide", 50, 60), t="ADAM"), b=sc("tomb", f("jesus-risen", 50, 80), t="JESUS"), sign="≠", go=.9); S("poll", "lineup", q="WHICH DATE DO YOU PICK?", opts=[dict(t="December"), dict(t="Spring"), dict(t="September")], hit=1.1, pick=2)
S("progress", "palace-dark", t="THE ANSWER", keys=[[.3, .35], [1.0, .7], [1.6, 1]], open=1.9, d=2.8); S("stops", "desert-road", a=sc("garden", f("adam-eve-hide", 50, 60), t="LAST: EDEN"), b=sc("war", f("soldiers-march", 50, 40), t="NEXT: THE FLOOD"), you=a("viewer-walk"), go=.6); S("worlds", "garden", img=a("moses-lead"), scenes=[sc("nile", t="EGYPT", at=0), sc("desert-road", t="DESERT", at=.9), sc("heaven", t="GLORY", at=1.7)])
def film(fmt, only=None):
    V = [dict(d=d, bg=f"art/bg-{p}-01.jpg", bgBlur=4, cam=dict(z=[1, 1.02]), dev=[v], layers=[], texts=[], fx=[dict(k="dark", op=.25, dur=.01)]) for k, (p, d, v) in X.items() if not only or k in only]
    return dict(video=dict(fps=30, scenes=V, logo="logo.png", format=fmt))
if __name__ == "__main__":
    (H / "build").mkdir(exist_ok=True); [(H / f"build/{n}.json").write_text(json.dumps(film(fm)), encoding="utf8") for n, fm in (("wide", "16:9"), ("tall", "9:16"))]; print(len(X), "devices; missing pictures:", sorted(MISS))
