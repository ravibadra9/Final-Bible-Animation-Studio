"""Short 9:16: Who closed the door on Mary? Plan = CHECKLIST.md. x 0..1080, y 0..1920; words between y 150 and 1500."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts")); from filmlib import *
def O(at, dev, bg="#000000", **k): S(at, bg, k.pop("L", []), k.pop("X", []), k.pop("fx", []), dev if isinstance(dev, list) else [dev], cam=k.pop("cam", dict(z=[1, 1])), bgBlur=k.pop("blur", 2), **k)
fam = lambda x=50, h=62, b=13: fig("mary-joseph", x, h, b)
# ===== ACT 1
O("0", D("dissolvedust", 0, z="back", **sc("house-night", fig("innkeeper", 74, 62, 13)), go="0:not-.1"), L=[F("mary-joseph", 300, 1672, 760, "cut", 0)], cam=dict(k=[dict(t=0, z=1.0), dict(t=.05, x=540, y=1060, z=1.14, d=2.3), dict(t="0:not", z=1.0, d=.5)]),
  X=[ST(540, 250, ("THE INNKEEPER", 128, "w", 0, dict(f="a", strike="0:not")), ("IS NOT IN THE BIBLE", 100, "y", "0:not", dict(f="a")))],
  sfx=["thud", "wind_gust@0:not"])
O("1", D("searchbeam", 0, **sc("library", fig("bible-open", 50, 50, 16))), X=[SL(("NOT", "1:Not", dict(s=330)), ("ONE", "1:one", dict(s=350)), ("WORD", "1:word", dict(c="r", s=370)), x=540, y=500, st=1)],
  shake=["1:Not", "1:one", "1:word"], sfx=["stamp", "stamp@1:one", "hit@1:word"])
O("2", D("doorlight", 0, **sc("palace-dark", fam(50, 40, 12)), go=99), X=[HO("WHO CLOSED", 540, 330, 170, 0, fill="2:closed", c="y", c2="w"), HO("THE DOOR?", 540, 520, 200, 0, fill="2:door", c="y", c2="w")], tr="black", sfx=["boom_low", "door_creak@2:closed"])
V("3", "Luke 2:7", "there was no room for them in the inn.", [7, 8], 0, [F("scribe", 540, 1640, 640, "up", 0)], y=600, cols=14, s=104, col="#efe0c0", sfx=["page_turn", "sparkle@3:inn"])
O("4", D("stonecarve", 0, t="KATALUMA", fs=260, ty=540), tr="through", sfx=["stone_roll", "hammer_clang@4:Kataluma"])
O("5", D("strikeout", 0, a="A HOTEL?", b="NOT HERE", go="5:not"), "street", L=[F("viewer-doubt", 540, 1700, 600, "up", 0)], cam=dict(k=[dict(t=0, z=1.15), dict(t=.1, z=1.0, d=1.6), dict(t="5:not", y=820, z=1.12, d=.3)]), blur=4, shake=["5:hotel"], sfx=["page_turn", "whip@5:not", "stamp@5:hotel"])
O("6", D("candleglow", 0, go=99, lx=.5, ly=.56, **sc("upper-room", fig("jesus-table", 50, 62, 14))), X=[dict(k="sign", text="GUEST ROOM", x=540, y=400, s=110, at="6:guest", leg=1)], tr="fade", sfx=["flame_whoosh", "choir_swell@6:Jesus"])
O("7", D("duel", 0, stamp="OTHER WORD", a=dict(sc("upper-room"), figs2=[dict(img=art("jesus-table"), h=470)], t="GUEST ROOM", at=0, tint="#f0b45a"), b=dict(sc("house-night"), figs2=[dict(img=art("innkeeper"), h=600)], t="REAL INN", at=.12, no="7:different", tint="#7f9fe0")), cam=dict(k=[dict(t=0, y=880, z=1.12), dict(t="7:inn", x=590, y=1060, z=1.17, d=.7), dict(t="7:he", z=1.0, d=.5)]), shake=["7:different"], tr="whip", sfx=["pop@7:innkeeper", "stamp@7:different"])
O("8", D("wipefog", 0, **sc("house-night", fam(50, 64, 13))), X=[HA("maybe nobody did", 540, 400, 104, "8:nobody", c="w")], tr="blur", sfx=["wind_gust", "sparkle@8:nobody"])
O("9", D("strips", 0, scenes=[dict(sc("upper-room", fig("people", 50, 62, 6)), t="GUEST ROOM: FULL", at=0), dict(sc("stable", fig("mary-joseph", 36, 74, 4), fig("sheep", 76, 30, 4)), t="WITH THE ANIMALS", at="9:Mary-.2")]), "house-night", cam=dict(k=[dict(t=0, y=560, z=1.45), dict(t="9:Mary-.2", z=1.0, d=.6), dict(t="9:down", y=1360, z=1.3, d=.9)]), tr="tear", sfx=["crowd_shout", "whoosh_soft@9:Mary", "choir_swell@9:animals"])
O("10", D("rackfocus", 0, **sc("living-room", fig("anna-arms", 28, 62, 13), fig("mark-point", 72, 62, 13, True)), go="10:debate-.1"), sfx=["pop", "whoosh_soft@10:debate"])
O("11", D("godrays", 0, z="back", lx=.5, ly=.9, **sc("stable", fig("baby-trough", 50, 56, 14))), X=[GI("THE KING", 540, 480, 270, "11:King", c="y", st=1)], tr="iris", sfx=["riser", "choir_swell@11:King"])
O("12", D("cloudbreak", 0, **sc("bethlehem", fig("mary-baby", 50, 66, 13)), go="12:came-.2"), X=[HA("he came anyway", 540, 420, 112, "12:came", c="k")], tr="flash", sfx=["wind_gust", "choir_swell@12:came"])
O("13", [D("cometpass", 0, z="back", **sc("sheepfield", fig("wise-camels", 50, 44, 14))), D("btn", "13:picture", kind="sub", x=540, y=880, s=1.25, hit="13:subscribe+.05")], X=[ST(540, 300, ("NEXT:", 90, "w", "13:wise"), ("THE WISE MEN", 140, "y", "13:wise", dict(f="a")))], sfx=["sparkle", "pop@13:picture", "click@13:subscribe+.05", "ding@13:subscribe+.1"])
O("14", D("shadowtheatre", 0, figs=[fig("mary-joseph", 27, 52, 30), fig("innkeeper", 74, 52, 30)]), tr="black", sfx=["curtain_whoosh"])
O("14:ask", D("doorlight", 0, **sc("palace-dark", fam(50, 40, 12)), go="14:ask+.35"), X=[TYP("who closed", 285, 560, 84, "14:who", c="k"), TYP("the door?", 315, 680, 84, "14:the", c="k")], sfx=["boom_low", "door_creak@14:ask+.3", "why_chord@14:door"])
main()
