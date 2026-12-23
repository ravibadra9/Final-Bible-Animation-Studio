# ONE WORKING CALL OF EVERY DEVICE AND TEXT
Copied from finished films. Times are words (`"24:bite"` = when the voice says "bite" in line 24, `+.3` later, `-.3` earlier) or seconds from the start of the shot.

## Text looks
- **ST**: `ST(420, 170, ("THE MOST", 92, "w", "0:most"), ("beautiful", 150, "o", "0:beautiful", dict(it=1)), ("creature in heaven", 62, "w", "0:creature", dict(box=1)))`
- **SL**: `SL(("STOP", "4:stop", dict(c="r")), ("IT ALL", "4:all", dict(c="w")), ("NOW", "4:now", dict(c="r")), x=560, y=500)`
- **GI**: `GI("PERFECT", 900, 200, 330, 0, c="w")`
- **HO**: `HO("THE END", 960, 900, 250, "1:how", fill="1:ends", c="r", c2="k")`
- **HA**: `HA("most people stop here", 520, 850, 62, "9:stop", c="r", rot=-5)`
- **TYP**: `TYP("just do nothing.", 200, 540, 92, "4:do", c="p", v=16)`
- **BA**: `BA("AND ANOTHER ONE", "KING OF TYRE", "20:another", "20:king", y=690)`
- **TH**: `TH("THE TREE", "Genesis chapters 2 and 3", "75:tree")`
- **PI**: `PI("UNTIL", 960, 560, 400, 0, clear="31")`
- **BU**: `BU("I love you!", 760, 190, 88, "71:I")`
- **WH**: `WH("think about this...", 0)`
- **CTX**: `CTX('"How you have fallen"', "Isaiah 14", [dict(sc("night-count", fig("prophet", 50, 96)), t="ISAIAH", at="19:line"), dict(sc("babylon", fig("king-babylon", 50, 96)), t="TO A KING", at="19:king"), dict(sc("babylon"), t="BABYLON", at="19:Babylon-.5")])`
- **V**: `V("17", "Isaiah 14:12", "How you have fallen from heaven, morning star, son of the dawn!", [1, 5], 0, [F("lucifer-fall", 1600, 1010, 620, "drop", "17:fallen")], col=LILAC, tr="tear", x=760, y=470, cols=26, s=64)`

## Devices
- **window** (opens the big question, gives a clue, or gives the final answer. Fixed in every film)
  `D("window", 0, x=960, y=590, s=.84, id="q", lit=[IN, IN, IN, IN], brk="6:why+.45")`
- **truth** (says how sure we are: Bible says, Christians believe, we don't know. Fixed in every film)
  `D("truth", "26:Not", kind="unknown", x=640, y=450, s=104)`
- **step** (invites the viewer into the scene. Fixed: once per film)
  `D("step", 0, you=art("viewer-walk"), go=.35, grow="122:table-.5", tx=330, **sc("upper-room", fig("jesus-table", 70, 58)))`
- **shadow** (has Satan, a lie or a temptation in it)
  `D("shadow", "25:someone-.9", z="back", x=960, y=1090, h=1060, id=5, shapes=[["25:someone-.9", art(LUC), 0, -.72]])`
- **bloom** (a truth is found and everything looks different)
  `D("bloom", 0, z="back", x=620, y=420, go="22:Eden", **sc("garden", fig("king-tyre", 76, 78, 0)))`
- **geode** (explains a Hebrew, Greek or Latin word)
  `D("geode", 0, x=960, y=540, s=1.12, word="LUCIFER", fs=210, old="lux", say="LIGHT-BRINGER", ss=78, crack="15:light")`
- **lamp** (looks for somebody or something in the dark)
  `D("lamp", 0, img=art("lamp"), r=300, keys=[[0, 420, 560], ["32:leave", 800, 700], ["32:clue", 1280, 820]], open="32:clue+.35")`
- **stitch** (links the Old and the New Testament)
  `D("stitch", 0, z="back", a=sc("garden", fig(HID, 46, 46, 26)), b=sc("sheepfield", fig("jesus-hug", 48, 74, 6)), go="19:Son", dur=2.0, pull="19:save-.15")`
- **scroll** (the same thing happened again and again)
  `D("scroll", 0, scenes=[dict(sc("night-count", fig("prophet", 50, 90)), t="ISAIAH, one line", at=0)])`
- **depth** (asks a deeper why)
  `D("depth", 0, levels=[dict(t="SEE IT?", at=0, c="w"), dict(t="THE SAME", at="126:same-.1", c="o"), dict(t="QUESTION", at="126:question", c="y")])`
- **context** (needs who speaks, to whom, when)
  `D("context", 0, quote=quote, vref=vref, items=items, **k)`
- **candle** (runs small through the whole film)
  `D("candle", 0, z="top", x=1836 if _s["at"] in ("13", "19") else 84, y=1040, p=[_i / _n, (_i + 1) / _n], d=4)`
- **magnify** (corrects what everybody thinks, or finds one small word)
  `D("magnify", 0, a="AN ORDINARY KING", b="REALLY?", fs=190, bs=124, go="24:ordinary-.3", tx=-60)`
- **maze** (somebody is lost or looks for the way)
  `D("maze", 0, go=.1, dur=1.5, t="?")`
- **keyhole** (shows something private or secret)
  `D("keyhole", 0, go="131:never-.2", **sc("bedroom", fig("viewer-sad", 50, 62)))`
- **puzzle** (several facts make one picture)
  `D("puzzle", 0, times=[0, "103:didn't", "103:know", 99], **sc("heaven", fig("door-open", 50, 86)))`
- **compass** (is about direction, what comes first, or running the wrong way)
  `D("compass", 0, labels=["LOVE", "FORCE", "ROBOTS", "FEAR"], to=0, go="83:world")`
- **steps** (somebody walks, follows, leaves)
  `D("steps", 0, pts=[[560, 960], [900, 860], [1250, 900], [1560, 640]], go=.1, dur=1.9, t="GONE")`
- **well** (something good comes out of the deep)
  `D("well", 0, x=780, t="A PRAYER", fs=140, go="8:bottom")`
- **peel** (the first reason is not the real reason)
  `D("peel", 0, a="THE DATE?", b="NOTHING", fs=220, go="31:Nothing-.4")`
- **sundial** (the hour has come, a day passes)
  `D("sundial", 0, t="THE HOUR", go=.1, dur=2.1)`
- **hourglass** (time runs out, days are counted)
  `D("hourglass", 0, x=720, t="HE WAITS", dur=1.6)`
- **rip** (days or years go by one after another)
  `D("rip", 0, items=[dict(t="JOSEPH", at=0), dict(t="SOLD", at="117:sold"), dict(t="YEARS", at="117:Years"), dict(t="LATER", at="117:later")])`
- **rings** (generations, layers of history)
  `D("rings", 0, x=640, fs=100, items=[dict(t="JEREMIAH", at=0), dict(t="JESUS", at="109:about"), dict(t="THE TREE", at="109:thousand")])`
- **rewind** (goes back in time to the cause)
  `D("rewind", 0, t="BACK", scenes=[dict(sc("street", fig("viewer", 50, 82)), at=0), dict(sc("golgotha", fig("jesus-cross", 50, 88)), at="105:very-.2"), dict(sc("garden", fig("adam-eve-hide", 50, 56)), at="105:Before-.3"), dict(sc("heaven-gate"), at="105:first")])`
- **arrowshot** (a prophecy hits its goal after many years)
  `D("arrowshot", 0, a="THE DATE", b="FIRST CLAIM", n=800, u="years later", go="74:written-.3", dur=1.2)`
- **tug** (two forces pull at one person)
  `D("tug", 0, a="ANNA", b="MARK", keys=[["23:Mark-.3", .8], ["23:Anna-.2", -.8]])`
- **fork** (a choice between two ways)
  `D("fork", 0, a="LIFE", b="DEATH", pick="a", go="78:choose", you=art("viewer"))`
- **domino** (one thing leads to the next)
  `D("domino", 0, items=["NO DATE", "NO TREE", "NO COMMAND"], go="152:command-.5")`
- **chain** (somebody is set free)
  `D("chain", 0, x=960, y=330, a="CAN'T LEAVE", fs=170, go=99)`
- **wall2** (something strong falls and shows what is behind it)
  `D("wall2", 0, t="THE ANSWER", fs=250, go="48:hole-.1", **sc("street", fig("viewer-doubt", 50, 80)))`
- **mask** (somebody is not what he seems, or shows another face)
  `D("mask", 0, y=480, a="MADE GOOD", b="MADE HIMSELF EVIL", fs=130, go="45:himself-.5")`
- **chess** (the enemy thought he won and lost)
  `D("chess", 0, t="CHECKMATE", go="116:break-.2")`
- **shield** (protection against attack)
  `D("shield", 0, t="PATIENCE", n=9)`
- **echo** (one word that keeps sounding)
  `D("echo", 0, t="LISTEN", fs=280)`
- **knock** (God or a question knocks at the door)
  `D("knock", 0, t="LOVE", tx=1520, times=["74:Love", "74:needs", "74:door"])`
- **redacted** (a secret that is opened word by word)
  `D("redacted", 0, t="WHY GOD MADE HIM", fs=70, lines=[dict(a="I made him because", h="........", b="", at=99)])`
- **xray** (what is really inside a person)
  `D("xray", 0, a=sc("wheat", fig("farmer", 76, 86)), b=dict(figs=[fig("wheat-weeds", 50, 96)]), go="90:roots-.25", dur=.9)`
- **evidence** (proofs are laid out)
  `D("evidence", 0, items=[dict(t="MATTHEW", img=art("bible-open"), at="28:Four-.1"), dict(t="MARK", img=art("bible-open"), at="28:books"), dict(t="LUKE", img=art("bible-open"), at="28:Bible"), dict(t="JOHN", img=art("bible-open"), at="28:life")])`
- **plumb** (God measures and something is crooked)
  `D("plumb", 0, a="EVIL", b="NOT GOOD", go="119:good-.1", fs=150)`
- **ledger** (debts and guilt, forgiven or counted)
  `D("ledger", 0, t="THE BILL", paid=99, items=[dict(t="every tear", at="107:tear"), dict(t="every coffin", at="107:coffin"), dict(t="every hurt child", at="107:child")])`
- **flap** (a name, a word or a number changes)
  `D("flap", 0, n=12, s=.86, words=[dict(t="LUCIFER", at=0), dict(t="MORNING STAR", at="14:usually-.2")])`
- **ladder** (heaven and earth meet)
  `D("ladder", 0, a="ME", b="MOST HIGH", fs=150, x=470, go="44:most-.1")`
- **veil** (the way to God opens)
  `D("veil", 0, go="156:field-.4", **sc("sheepfield", fig("shepherds", 28, 46), fig("gabriel", 70, 66, 20)))`
- **seal** (a letter, a decree, words that are opened)
  `D("seal", 0, t="THE LAST\nPAGE", fs=180, go="99:already-.2")`
- **tablet** (commandments, words that stay)
  `D("tablet", 0, lines=[dict(t="SABBATH", at="138:search"), dict(t="PASSOVER", at="138:law"), dict(t="WEEKS", at="138:Moses"), dict(t="BOOTHS", at="138:for")])`
- **dove** (peace, the Spirit, good news)
  `D("dove", 0, t="PEACE")`
- **rainbow** (God promises something)
  `D("rainbow", 0, z="back", y=900, s=1.05, t="", go="158:whole-.2")`
- **crown** (shame becomes glory)
  `D("crown", 0, a="THE WORST", b="SERVES LOVE", go="120:makes")`
- **multiply** (little becomes much, big numbers)
  `D("multiply", 0, n=5000, **{"from": 5}, t="people ate", go=.6)`
- **constel** (a sign in the stars, written in advance)
  `D("constel", 0, shape="cross", t="BEFORE THE WORLD", fs=130, go="112:world-.5")`
- **fireword** (God's name, holy fire)
  `D("fireword", 0, t="I AM")`
- **sea** (a way where there was no way)
  `D("sea", 0, t="A WAY", go=.5)`
- **seed** (something small grows)
  `D("seed", 0, x=1160, tx=430, go="39:started", dur=2.0, fs=140, evil=1, items=[dict(t="A THOUGHT", at="39:started"), dict(t="A WISH", at="39:quiet"), dict(t="A WAR", at="39:thought+.3")])`
- **storm** (trouble comes, or it becomes calm)
  `D("storm", 0, a="THE OCEAN", b="", go=99, tx=560)`
- **heart** (asks what is in the heart)
  `D("heart", 0, x=960, y=540, t="EMPTY", go="70:love-.1")`
- **mirror** (somebody has to see himself)
  `D("mirror", 0, a=art("lucifer-walk"), b=art("lucifer-mirror"), t="ONLY ME", fs=150, go="37:looked", c="#ffe08a")`
- **phone** (a short talk, told as if it were today)
  `D("phone", 0, x=1280, rot=3, t="ANGEL", msgs=[dict(t="I love you.", at="69:I"), dict(t="I love you.", at="69:because"), dict(t="I love you.", at="69:built"), dict(t="I love you.", at="69:say")])`
- **burden** (guilt or fear is carried and dropped)
  `D("burden", 0, img=art("job"), drop=99, items=[dict(t="HIS CHILDREN", at="61:lost"), dict(t="HIS HEALTH", at="61:almost+.25"), dict(t="HIS HOUSE", at="61:because")])`
- **mend** (something broken is made beautiful)
  `D("mend", 0, a="HE KNEW", b="ANYWAY", go="124:And-.2")`
- **spread** (a message spreads from one to many)
  `D("spread", 0, t="THE DATE SPREADS", fs=170, go="75:festival", dur=1.5)`
- **letter** (a personal message)
  `D("letter", 0, go=.35, lines=[dict(t="Peter writes", at="109:Peter"), dict(t="about Jesus:", at="109:about", c="#c8202a")])`
- **gift** (the wrapped present that gets smaller, layer by layer (master picture of the first Christmas question film))
  `D("gift", lvl=3, x=1330, y=1000, s=1.2)`
- **score** (a score between two people or two sides)
  `D("score", 0, x=960, y=290, s=1.15, a=a, b=b, hit=hit)`
- **medal** (small round pictures, where are we)
  `D("medal", 0, x=430, y=520, r=200, label="CLUE 1", **sc("heaven-gate", fig("lucifer-glory", 50, 88)))`
- **desk** (a case is looked at like a file on a desk)
  `D("desk", 0, x=690, y=560, w=1060, rot=-5, notes=[dict(at="7:say-.3", x=1190, y=120, w=660, rot=5, s=84, lines=[dict(t="1. a mistake?", at="7:mistake-.2")]), dict(at="7:Some-.0" if False else "7:didn't-.75", x=1130, y=540, w=700, rot=-4, s=84, lines=[dict(t="2. he didn't", at="7:didn't-.1"), dict(t=" know?", at="7:know", c="r")])], z="top", **sc("heaven-gate", fig("clay-angel", 50, 62, 4), fig("hands-light", 50, 40, -6)))`
- **cinema** (we watch it like a film)
  `D("cinema", 0, z="back", **sc("war", fig("foe-rage", 50, 92)))`
- **lids** (we open our eyes)
  `D("lids", 0, open=[[0.15, 0.9, 0, .55], [1.0, 1.15, .55, .08], [1.2, 1.9, .08, 1.5]], z="top")`
- **ring** (one thing must be marked)
  `D("ring", "9:people", x=430, y=520, rx=250, ry=240)`
- **journey** (several stops, the camera flies)
  `D("journey", 0, ground="#1c2148", stops=STOPS, fly=[["2:lie-.25", 0], ["2:first-.45", 1], ["3:every-.3", 2], ["3:coffin-.75", 3], ["3:and-.1", 4], ["3:on+.25", -1]])`
- **boxes** (things are ticked off)
  `D("boxes", 0, x=240, y=280, s=100, items=[dict(t="TEMPTED?", at="36:Nobody", tick="36:tempted", no=1), dict(t="A SNAKE?", at="36:There", tick="36:snake+.3", no=1)])`
- **crowd** (a mass of people)
  `D("crowd", 0, z="back", n=70, imgs=[art("people"), art("slaves"), art("shepherds")], y=470, h=230, dur=1.6)`
- **pile** (examples, one after another)
  `D("pile", 0, z="top", photos=[dict(sc("garden", fig("foe-point", 50, 82)), at=0, title="WHO WILL LIE"), dict(sc("field", fig("abel-down", 50, 30, 34)), at="56:die-.8", title="WHO WILL DIE", c="r"), dict(sc("street", fig("viewer-doubt", 50, 84)), at="56:But", title="NOT YOUR FAULT")])`
- **pen** (something is written down)
  `dict(k="pen", at=0, x=900, y=210, w=1150, s=100, img=a("pr-pen-hand-01"), hand=640, lines=[dict(t="1. God knew.", at=.6), dict(t="2. God could stop it.", at=1.6), dict(t="3. He didn't.", at=2.8, c="r")])`
- **scale** (two sides are weighed)
  `D("scale", 0, x=960, y=330, left=[dict(t="NO REBEL", at="80:rebel", w=1), dict(t="NO WAR", at="80:war", w=1), dict(t="NO TEARS", at="80:tears", w=1)], right=[])`
- **three** (exactly three things)
  `D("three", 0, panels=[dict(sc("palace-dark", fig("lucifer-mirror", 50, 84)), t="THE PRIDE", at="51:pride-.7"), dict(sc("war", fig("soldiers-march", 50, 50)), t="THE WAR", at="51:war-.6"), dict(sc("garden", fig("foe-point", 30, 74), fig("eve-stand", 74, 58)), t="THE LIE", at="51:first-.5")])`
- **heads** (people cheer or watch)
  `D("heads", 0, n=8, cheer=1, z="front")`
- **laser** (before a big moment)
  `D("laser", 0, z="back")`
- **slices** (several worlds at once)
  `dict(k="slices", at=0, z="back", scenes=[sc("heaven-gate", f(LU, 50, 86)), sc("war", f(FO, 50, 90)), sc("golgotha", f("ch-jesus-cross-01", 50, 92))])`
- **swap** (same person, other places)
  `dict(k="swap", at=0, z="back", places=[dict(bg=b(n), at=i * .85) for i, n in enumerate(["garden", "field", "nile", "bethlehem", "golgotha"])])`
- **tv** (shown on a screen)
  `D("tv", 0, x=960, y=600, w=960, **sc("war", fig("mothers-cry", 50, 60)))`
- **web** (who belongs to whom)
  `D("web", 0, nodes=[dict(t="YOU", img=art("viewer"), x=960, y=300, h=330, at=0, c="#b9791c"), dict(t="A FRIEND", img=art("mark-think"), x=440, y=760, h=300, at="143:someone", **{"from": 0}), dict(t="FAMILY", img=art("anna-quiet"), x=960, y=800, h=300, at="143:question", **{"from": 0}), dict(t="TONIGHT", img=art("viewer-sad"), x=1480, y=760, h=280, at="143:tonight", c="#c8202a", **{"from": 0})])`
- **armies** (two armies)
  `dict(k="armies", at=0, z="back", units=[dict(x=250, y=500, to=[720, 500], at=.5, c="#fff", t="ANGELS", cols=9, rows=6), dict(x=1750, y=560, to=[1200, 520], at=.5, c="#d0202a", t="REBELS", cols=7, rows=5)])`
- **wall** (many scenes at once)
  `dict(k="wall", at=0, z="back", dur=1.9, pick=2.6, scenes=[sc("heaven-gate", f(LU, 50, 88)), sc("garden", f("ch-eve-stand-01", 50, 70)), sc("field", f("ch-cain-alone-01", 50, 74)), sc("war", f(FO, 50, 90)), sc("nile", f("ch-mother-basket-01", 50, 66)), sc("bethlehem", f("ch-shepherds-01", 50, 60)), sc("golgotha", f("ch-jesus-cross-01", 50, 90)), sc("library", f("ch-paul-write-01", 50, 74))])`
- **meter** (a feeling grows)
  `D("meter", 0, x=330, y=560, w=210, h=760, bad=1, keys=[["38:heart", .3], ["38:lifted", .65], ["38:beauty-.3", 1.0]], **{"from": .08})`
- **timeline** (where are we in the story)
  `dict(k="timeline", at=0, y=760, h=190, ih=430, go=[[1.2, 0], [2.0, 2], [2.8, 4]], parts=[dict(t="HEAVEN", c="#e2574c", w=1.2, img=a(LU)), dict(t="FALL", c="#f08a2c", w=.8), dict(t="EDEN", c="#efc12f", w=1, img=a("ch-eve-stand-01")), dict(t="ISRAEL", c="#4fae5a", w=1.6), dict(t="CROSS", c="#3f8fd6", w=1, img=a("ch-jesus-cross-01")), dict(t="TODAY", c="#8d5ac9", w=1.1)])`
- **lock** (something closed opens)
  `D("lock", 0, x=960, y=620, s=1.35, rattle="59:something", open="59:tell")`
- **tangle** (a knot, a hard problem)
  `D("tangle", 0, x=1200, y=640, r=310, dur=1.4, pull="138:knew")`
- **ruler** (how far)
  `D("ruler", 0, a="DEC 17", b="DEC 25", img=art("host-think"), h=520, y=800, unit="days", total=8, keys=[["61:longest", .4], ["61:ended", .75]], **{"from": 0.02})`
- **chips** (several answers are possible)
  `D("chips", 0, items=[dict(t="1 UNTIL", at="142:Which", flip="142:One"), dict(t="2 THE DOOR", at="142:clue", flip="142:two"), dict(t="3 THE BILL", at="142:hit", flip="142:three", c="#d0201a")])`
- **venn** (two things belong together or not)
  `D("venn", 0, a=dict(t="KNOWING"), b=dict(t="CAUSING"), mid="", join=99)`
- **file** (facts about one person)
  `D("file", 0, name="LUCIFER", facts=[dict(t="Full of wisdom", at="27:full"), dict(t="Perfect in beauty", at="27:perfect"), dict(t="Covered in jewels", at="27:covered")], stamp=dict(t="HIS FILE", at="27:stones"), **sc("heaven-gate", fig(LUC, 50, 78)))`
- **portal** (a second world opens)
  `D("portal", "33:angel", z="back", x=1450, y=520, keys=[["33:And", 300], ["33:became", 2200]], **sc("war", fig("foe-loom", 66, 96, -4)))`
- **rain** (words fall, a secret)
  `dict(k="rain", at=0, z="back", words=["ISAIAH", "EZEKIEL", "PRIDE", "HELEL", "STAR"])`
- **arrows** (all are against one)
  `D("arrows", "84:throw", x=1180, y=560, spread=170, n=7, gap=430, c="#ff4a3a", **{"from": -90})`
- **curtain** (the stage opens, years later)
  `D("curtain", 0, open=.05, z="front")`
- **board** (the whole map of the film)
  `dict(k="board", at=0, mid="?", parts=[dict(sc("heaven-gate", f(LU, 50, 90)), t="THE ANGEL", open=1.2), dict(sc("war", f(FO, 50, 96)), t="THE WAR", open=1.8), dict(sc("garden", f("ch-eve-stand-01", 50, 80)), t="THE LIE", open=2.4), dict(sc("golgotha", f("ch-jesus-cross-01", 50, 94)), t="THE ANSWER", open=3.0)])`
- **reveal** (a dark figure is shown)
  `D("reveal", 0, img=art(LUC), x=1360, y=1080, h=800, show="13:Lucifer", qy=50)`
