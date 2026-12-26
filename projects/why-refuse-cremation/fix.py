L=open("shots.py",encoding="utf8").read().split("\n"); miss=[]
N={}
def new(n,l,b=None): N[(n,"A")]=l; N[(n,"B")]=b if b is not None else 0
def nb(n,l): N[(n,"B")]=l
new(7,'A(7, "chess", "tense", "which box do you tick: a hard move on the board", "dining", t="WHICH ONE?", go=":box", blur=5, sfx=["thud@:box"])')
new(19,'A(19, "leaflight", "warm", "my deal with you: soft light through leaves", "garden", "host-explain 36 62 4, viewer 66 54 4", X=[GI("MY DEAL", 960, 190, 170, ":deal", c="y", st=1)], tr="black", sfx=["coin@:deal"])')
new(24,'A(24, "disc", "serious", "four hundred pieces of silver for one cave: a table full of coins", "cave-tomb", imgs=[art("coins"), art("coins")], num=[400, 1.2], ng=":four", y=800, w=1300, ns=200, ny=110, sfx=["coin@:four", "coin@:silver"])')
new(30,'A(30, "rainbow", "warm", "take them with you, don\'t leave me here: he believes in the way home", "egypt-hall", z="back", y=900, s=1.05, t="TAKE ME HOME", go=":with", L=[F("joseph-egypt", 960, 1078, 420)], blur=2, sfx=["choir_swell@:with"])')
new(41,'A(41, "ladder", "warm", "she wants to follow him into the ground and out again: down and up", "tomb", a="INTO THE GROUND", b="OUT AGAIN", fs=90, x=520, go=":out", blur=4, sfx=["thud@:Into", "choir_swell@:out"])')
new(44,'A(44, "altarfire", "warm", "didn\'t she pray with those hands, didn\'t she hold her children with those arms", "church-old", "hands-light 50 36 26", sfx=["sparkle@:pray"])','B(44, ":hold", "oilpaint", "living-day", "father-child 50 66 4", sfx=["sparkle@:children"])')
new(49,'A(49, "dove", "warm", "it\'s love, their goodbye should look like their hope: a bird over the graves", "graveyard", t="IT\'S LOVE", fs=130, L=[F("coffin", 960, 1040, 330, idle="none")], blur=3, sfx=["amb_wings", "choir_swell@:love"])')
new(54,'A(54, "depth", "wonder", "long dark halls under the streets, miles and miles: deeper and deeper", levels=[dict(t="ROME", at=0, c="w"), dict(t="DARK HALLS", at=":dark", c="y"), dict(t="THE ROCK", at=":rock", c="o")], sfx=["amb_stone", "thud@:dark"])','B(54, ":Miles", "deepcamera", "catacomb", "", sfx=["wind_gust"])')
new(55,'A(55, "three", "warm", "rich next to poor, the slave next to his master: three resting places in one hall", "catacomb", panels=[dict(sc("catacomb", fig("roman-party", 50, 66)), t="RICH", at=":rich"), dict(sc("catacomb", fig("shepherds", 50, 60)), t="POOR", at=":poor"), dict(sc("catacomb", fig("slave-carry", 50, 70)), t="SLAVE", at=":slave")], blur=4, sfx=["pop@:rich", "pop@:poor", "pop@:slave"])','')
new(58,'A(58, "dial", "curious", "that\'s the word they took and we still use it today: the wheel stops at today", "catacomb", labels=["100", "500", "1000", "1500", "TODAY"], to=4, go=":still", blur=6, sfx=["tick@:took", "ding@:today"])')
new(60,'A(60, "moonroom", "calm", "it means a place to sleep: a quiet bedroom", "bedroom", "joseph-sleep 50 26 4", X=[TYP("a place to sleep", 600, 200, 110, ":place", c="w", v=14)], sfx=["crickets_night"])')
new(61,'A(61, "wall2", "wonder", "they changed the name of death: the old name falls", t="DEATH", fs=250, go=":changed", sh=[":changed"], **sc("graveyard", fig("gravestone", 50, 44)), sfx=["stone_roll@:changed"])')
new(63,'A(63, "windowbeam", "warm", "Jesus had said it first about a little girl, she\'s asleep: light on her bed", "bedroom", "", X=[ST(960, 330, ("SHE ISN\'T DEAD", 120, "w", ":isn\'t"), ("SHE\'S ASLEEP", 140, "y", ":asleep", dict(f="a")))], sfx=["choir_swell@:asleep"])')
new(64,'A(64, "goldshine", "joy", "everybody laughed at him until she stood up", "bedroom", "child-run 50 46 4", X=[SL(("SHE STOOD UP", ":stood", dict(s=170, c="y")), x=960, y=190, st=1)], sfx=["crowd_shout@:laughed", "choir_swell@:stood"])')
new(66,'A(66, "arrows", "fear", "the Christians there are hunted: everything points at them", "river-lyon", x=960, y=700, spread=360, N=9, gap=330, dat=":hunted-.4", c="#ff4a3a", L=[F("family-hide", 960, 1060, 480)], blur=3, sfx=["why_shadow@:hunted"])')
new(67,'A(67, "firetext", "serious", "the men who killed them know what Christians believe: that the dead will rise", "", "", t="THE DEAD\\nWILL RISE", fs=230, ty=540, sfx=["amb_fire_soft"])')
new(68,'A(68, "fuse", "fear", "so they have an idea: something begins to burn", "river-lyon", "", sfx=["flame_whoosh@:idea"])')
new(79,'A(79, "torchlight", "calm", "a Christian writer answered, almost quietly: light on a page", "library", "scribe 34 66 3", lx=.72, ly=.42, sfx=["amb_pencil"])')
new(80,'A(80, "smokebody", "wonder", "dust, ashes, smoke: taken from us but kept for God", "night-count", "viewer 50 54 4", go=":dust", X=[BA("TAKEN FROM US", "KEPT FOR GOD", ":taken", ":kept", y=140)], sfx=["wind_gust@:dust", "choir_swell@:kept"])')
new(81,'A(81, "peek", "curious", "he says something that surprises many: somebody leans in to hear it", "library", img=art("host-think"), side="right", dat=":surprises-.4", X=[HA("and also ...", 700, 420, 150, ":surprises", c="w")], sfx=["paper_snap@:surprises"])')
new(83,'A(83, "stitch", "awe", "both halves: we choose the earth, but we don\'t fear the fire: sewn together", "", "", z="back", a=sc("graveyard", fig("gravestone", 50, 50, 10)), b=sc("field", fig("viewer", 50, 60, 4)), go=":both", dur=1.6, pull=":But", X=[SL(("WE DON\'T FEAR", ":fear", dict(s=150, c="y")), x=960, y=180, st=1)], sfx=["paper_snap@:both", "stone_roll@:earth", "flame_whoosh@:fire"])')
new(91,'A(91, "cinema", "warm", "long before, a young Saul came running and saved them: we watch it like a film", z="back", **sc("old-village", fig("saul-king", 50, 74, 4)), X=[TH("LONG BEFORE", "1 Samuel 11", ":long")], sfx=["amb_film", "sword_ring@:saved"])')
new(98,'A(98, "towercloud", "curious", "why? the Bible doesn\'t tell us: a big cloud over the village", "old-village", "", X=[HO("WHY?", 960, 330, 240, ":Why", fill=":tell", c="y", c2="w")], sfx=["why_note3@:tell"])','B(98, ":afraid", "dunewind", "desert-road", "soldiers-march 60 36 5", sfx=["amb_wind"])')
new(101,'A(101, "reveal", "curious", "one man heard about it, what he says I keep for the end: only his shape", "jerusalem-day", img=art("messenger-david"), x=960, y=1070, h=800, show=99, qy=50, blur=4, sfx=["why_note3@:end"])')
new(106,'A(106, "tidalwave", "serious", "do you know what a funeral costs: it comes like a wave", "", "brother 50 40 4", X=[SL(("THE COST", ":costs", dict(s=180, c="y")), x=960, y=190, st=1)], sfx=["amb_sea", "coin@:costs"])')
nb(108,'B(108, ":thousand", "arrowshot", "night-count", a="YOU", b="THE GRAVE", N=1000, u="miles", go=":miles-.3", dur=1.0, blur=5, sfx=["whip@:miles"])')
new(110,'A(110, "oldfilm", "sad", "in the hospital she held my hand and asked me: his memory", "hospital-night", "mother-bed 50 60 4", sfx=["amb_film", "heartbeat@:hand"])')
new(115,'A(115, "prisonbars", "serious", "for a long time almost all said no: closed", "church-old", "", X=[GI("NO", 960, 480, 400, ":no", c="r", st=1)], sfx=["thud@:no"])')
new(117,'A(117, "doorlight", "hope", "1963 it opened the door: light comes in", "church-old", "augustine 32 50 4", go=":opened", X=[HA("1963", 1330, 200, 170, ":nineteen", c="w")], sfx=["door_creak@:opened"])','B(117, ":burial", "goldleaf", lx=.5, ly=.72, figs=[fig("gravestone", 50, 56, 0)], sfx=["stamp@:preferred"])')
nb(116,'B(116, ":mock", "whirlwind", "church-old", "crowd-shout 50 52 3", sfx=["crowd_shout@:mock"])')
new(118,'A(118, "dunewind", "calm", "ashes shouldn\'t be scattered, they should rest in a holy place", "field", "", sfx=["wind_gust"])','B(118, ":rest", "leaflight", "church-old", "urn 50 40 14", sfx=["choir_swell@:holy"])')
new(122,'A(122, "galaxy", "awe", "not one of them says that God can\'t raise a burned body: God is big", figs=[fig("people", 50, 36, 6)], X=[SL(("NOT ONE", ":Not", dict(s=190, c="y")), x=960, y=230, st=1)], sfx=["choir_swell@:God"])')
new(124,'A(124, "hailstorm", "sad", "maybe the choice was made for you: a hard storm", "street", "mothers-cry 50 38 5", tr="black", sfx=["amb_rain"])')
new(128,'A(128, "lighthouse", "hope", "one line from the last pages of the Bible: a light over the sea", figs=[fig("viewer", 16, 42, 3)], X=[HA("one line", 620, 200, 150, ":line", c="w")], sfx=["amb_sea", "page_turn@:line"])')
new(130,'A(130, "fishschool", "sad", "no gravestones, no names, no address: only blue", X=[ST(960, 380, ("NO GRAVESTONES", 110, "w", ":gravestones"), ("NO NAMES", 110, "w", ":names"), ("NO ADDRESS", 130, "y", ":address", dict(f="a")))], sfx=["amb_deep"])')
new(132,'A(132, "lightrain", "warm", "John Wycliffe gave the English the Bible in their own language", "england-street", "wycliffe 50 66 3", X=[TH("JOHN WYCLIFFE", "England, died 1384", ":Wycliffe")], sfx=["page_turn@:Bible"])')
nb(140,'B(140, ":there\'s", "thorncreep", "catacomb", "", sfx=["amb_stone"])')
new(144,'A(144, "stage", "calm", "Peter\'s body became dust, Paul\'s, Mary Magdalene\'s: three after each other", "library", hops=[0, ":Paul\'s", ":Mary"], items=[dict(img=art("peter")), dict(img=art("paul-write")), dict(img=art("mary-sit"))], blur=4, sfx=["thud", "thud@:Paul\'s", "thud@:Mary"])')
new(151,'A(151, "oilpaint", "curious", "somebody asked Paul exactly this, two thousand years ago: an old painting", "library", "paul-write 50 66 0", tr="black", sfx=["amb_pencil"])')
new(154,'A(154, "crashzoom", "calm", "small, dry, it looks dead: we look close", "field", "fruit-hand 56 50 10", lx=.56, ly=.6, go=":small", X=[ST(420, 230, ("SMALL", 110, "w", ":small"), ("DRY", 110, "w", ":dry"), ("DEAD?", 140, "y", ":dead", dict(f="a")))], sfx=["whip@:small"])')
new(162,'A(162, "portal", "curious", "how do we know, because it happened once already: a window into that room", "night-count", dat=0, z="back", x=960, y=560, keys=[[":Because", 260], [":once", 2200]], **sc("upper-room", fig("jesus-scar", 50, 80, 2)), blur=2, sfx=["riser", "why_note4@:once"])')
new(163,'A(163, "prisonbars", "tense", "Sunday evening, the door is locked, the friends are afraid", "upper-room", "disciples-table 50 46 3", X=[SG("SUNDAY EVENING", 960, 150, 95, ":Sunday", 0)], tr="black", sfx=["thud@:locked"])')
new(165,'A(165, "breadbreak", "warm", "not a ghost, he eats with them", "upper-room", "", X=[HA("he eats with them", 960, 170, 130, ":eats", c="w")], sfx=["choir_swell@:eats"])')
new(171,'A(171, "cloudshape", "hope", "not a soul on a cloud: a cloud", figs=[fig("viewer", 50, 80, 0)], X=[WH("not this", 90, ":Not", y=950)], sfx=["wind_gust"])','B(171, ":hand", "goldenhour", "garden", "father-wrist 50 62 4", sfx=["choir_swell@:hold"])')
new(177,'A(177, "frostover", "sad", "maybe your Tuesday was last week: everything is still frozen", "street", "viewer-sad 50 46 4", tr="black", sfx=["amb_ice"])')
new(179,'A(179, "stormfront", "serious", "his friend Lazarus is dead and he\'ll raise him in a few minutes", "tomb", "jesus-walk 50 62 3", X=[TH("LAZARUS", "John 11", ":Lazarus")], sfx=["heartbeat"])')
new(191,'A(191, "fogbank", "sad", "a word for somebody who ticked the box years ago: quiet fog", "field", "woman-urn 50 58 3", tr="black", sfx=["wind_gust"])')
new(202,'A(202, "maze", "calm", "how do you hold that pen, four questions: a way through", "night-count", go=.3, dur=2.2, t="4 QUESTIONS", blur=5, tr="black", sfx=["tick@:four"])')
new(211,'A(211, "timer", "serious", "ten uncomfortable minutes can save years of silence", "garden", **{"from": 600}, L=[F("family-hug", 430, 1070, 560)], blur=5, sfx=["tick@:ten", "tick@:years"])')
new(213,'A(213, "tv", "serious", "I owe you the end of the other story: we turn it on again", "living-room", x=1240, y=560, w=1000, **sc("gilboa", fig("saul-king", 50, 84)), L=[F("viewer", 380, 1070, 620)], blur=4, sfx=["click", "why_note2@:story"])')
new(214,'A(214, "timeline", "curious", "Saul burned by the men of Jabesh, David heard about it, the new king: along a line", "gilboa", y=760, h=190, ih=430, go=[[0, 0], [":Jabesh", 1], [":new", 2]], parts=[dict(t="KING SAUL", c="#e2574c", w=1, img=art("saul-king")), dict(t="JABESH", c="#3f8fd6", w=1, img=art("three-men")), dict(t="KING DAVID", c="#4fae5a", w=1.2, img=art("messenger-david"))], blur=5, sfx=["whoosh_soft@:Jabesh", "ding@:new"])')
new(215,'A(215, "boltstrike", "tense", "what would you expect, you burned the king of Israel: a flash of anger", "city-wall", "messenger-david 34 56 3", go=":burned", sfx=["thunder@:burned"])')
new(219,'A(219, "moonwater", "awe", "he looked at the hands that carried a dead man home through the night", "", "jabesh-carry 50 50 6", sfx=["choir_swell@:hands"])')
new(222,'A(222, "sunface", "hope", "bury me or burn me, I won\'t be there anyway, I\'ll be with him", "heaven", "old-woman 50 54 3", X=[HA("I\'ll be with him", 960, 160, 140, ":with", c="k")], sfx=["choir_swell@:with"])')
new(227,'A(227, "calmsea", "calm", "how is your hand now, is it calmer: still water", "", "viewer-hands 50 46 4", go=.1, X=[HO("CALMER?", 960, 190, 190, ":calmer", fill=":calmer", c="y", c2="w")], sfx=["amb_sea", "why_note2@:calmer"])')
new(230,'A(230, "wallshadow", "curious", "one question is still open, she wrote I\'ll be with him: the letter throws a big shadow", "kitchen-night", "letter-open 50 34 14", sfx=["why_note3@:open"])')
O=[]
for l in L:
    k=None
    for (n,t),v in N.items():
        if l.startswith(f"{t}({n},"): k=(n,t)
    if k is None: O.append(l); continue
    v=N[k]
    if k[1]=="A":
        O.append(v); b=N.get((k[0],"B"))
        if b: O.append(b)
    elif v==0: O.append(l)       # keep the old second shot
L=O
def sub(n,a,b):
    for i,l in enumerate(L):
        if l.startswith(f"A({n},"):
            if a not in l: miss.append((n,a))
            L[i]=l.replace(a,b)
for n,p in {1:"dining",13:"library",17:"dining",18:"lineup",111:"living-room",112:"dining",113:"living-room",121:"living-room",205:"living-room",221:"dining",223:"dining",187:"kitchen-night",203:"living-room",209:"dining",102:"dining"}.items():
    for i,l in enumerate(L):
        if l.startswith(f"A({n},"): L[i]=l.replace('"kitchen-night"',f'"{p}"',1)
sub(18,'HA("write it down", 520, 900, 110, ":Write", c="w")','SG("WRITE IT DOWN", 560, 900, 95, ":Write", 0)')
sub(45,'dict(k="rank", label="NUMBER FOUR", text="FIRE", x=960, y=240, s=190, at=":four")','dict(k="chapter", text="FIRE", num="4", at=":four", x=960, y=240, c="o")')
sub(206,'dict(k="chapter", text="THE SAME TABLE?", num="4", at=":fourth", x=960, y=190, c="o")','SG("THE SAME TABLE?", 960, 190, 100, ":same", 0)')
open("shots.py","w",encoding="utf8",newline="\n").write("\n".join(L)); print("missed",miss)
