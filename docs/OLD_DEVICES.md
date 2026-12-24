# THE WHOLE OLD COLLECTION (owner, 2026-12-24: "put all of them into the checklist, for 16:9 and Shorts")
All 318 entries of `docs/reference/DEVICE_CATALOG.md` are in the checklist. `python scripts/edit_checklist.py --old` proves it. Many entries were the same idea seen in two videos, so they share one device.
Pictures of the 43 old devices: `docs/kit/old_wide.jpg`, `docs/kit/old_tall_1.jpg`, `docs/kit/old_tall_2.jpg`. Code: `Kit7.tsx`, `Kit8.tsx`. They EXPLAIN facts, the cinema devices give the FEELING: use both.

## The 43 old devices (all work wide and tall)
| Device | Use it when the sentence ... | Old numbers | Example (`S` = shot helper of `projects/old-kit/reel.py`; in a film: `D("name", 0, ...)`) |
|---|---|---|---|
| `pause` | everything stops at once: something we always do or believe is wrong | C2, K2 | `S("pause", "living-room", s=1.1)` |
| `disc` | speaks about everybody on earth, millions or billions of people | G3, J17, L55 | `S("disc", "night-count", imgs=[a("people"), a("shepherds"), a("anna-happy"), a("mark-happy")], num=[2000000000, 1.2], w=1000)` |
| `pointers` | names the witnesses and helpers in a picture, one arrow for each man or woman | I21, I22 | `S("pointers", "stable", items=[dict(t="JOSEPH", x=300, y=420, tx=420, ty=700, at=.2, c="r"), dict(t="MARY", x=780, y=400, tx=640, ty=700, at=.6)])` |
| `duel` | puts two men, two books or two worlds side by side: either this or that | E7, I23, J24, L31, L33, L49, L68, LK2 | `S("duel", "library", stamp="NO DATE", a=dict(sc("library"), figs2=[dict(img=a("scribe"), h=640, x=430)], t="MATTHEW", at=0, no=.7, tint="#5a86d8"), b=dict(sc("upper-room"), figs2=[dict(img=a("tertullian"), h=640, x=1450, flip=True)], t="LUKE", at=.6, no=1.2, tint="#f0a04a"))` |
| `pills` | makes a list, and one thing is thrown out of it | - | `S("pills", "upper-room", items=[dict(t="A DAY IN APRIL?", at=.1), dict(t="A DAY IN MAY?", at=.5), dict(t="DECEMBER 25", at=.9, rej=2.0)])` |
| `arches` | shows three possible answers, one door opens after the other | L15, L86 | `S("arches", "palace-dark", items=DS())` |
| `stage` | asks the viewer to pick one of several things | K6, L54, L112, LK4 | `S("stage", "palace-dark", hops=[0, .7, 1.4], items=[dict(img=a("cal-december")), dict(img=a("cal-spring")), dict(img=a("cal-september"))])` |
| `timer` | gives an exact short time, a deadline, minutes run down | I10 | `S("timer", "courtyard", **{"from": 480})` |
| `page` | points at one line inside a real Bible page | F3, L62 | `S("page", "library", ref="LUKE 1", fs=52, lines=["There was in the days of Herod, the king of Judea,", "a certain priest named Zacharias,", "of the priestly division of Abijah."], hl=[2, .8])` |
| `crackword` | a famous idea or a claim breaks to pieces | B10 | `S("crackword", "sheepfield", t="THE FAMOUS CLUE", go=1.6)` |
| `quietline` | one short quiet question, nothing else | B20, I33, J18 | `S("quietline", "bedroom", t="Is that you?")` |
| `notes` | people sing, music, a happy feast | - | `S("notes", "living-room", **{"from": [[300, 900], [760, 900]]})` |
| `shelf` | puts things in groups side by side, the parts of something | I15, J1, J3, J22, L36 | `S("shelf", "library", items=[dict(t="LAW", img=a("moses-lead"), at=.1), dict(t="KINGS", img=a("david-harp"), at=.4), dict(t="PROPHETS", img=a("prophet"), at=.7), dict(t="GOSPEL", img=a("jesus-teach"), at=1.0)])` |
| `wordcloud` | describes one person with many words: betrayed, alone, sick | B12, C14, I14, L73 | `S("wordcloud", "garden", img=a("job"), words=I("BETRAYED", "ALONE", "SICK", "MOCKED", "POOR", "FAITHFUL", g=.25))` |
| `columns` | sorts things into two groups: good or bad, true or false | F6, K14, K16, L111 | `S("columns", "street", a="FEAR", b="FAITH", items=[dict(t="hide", to=0, at=.2), dict(t="pray", to=1, at=.7), dict(t="run", to=0, at=1.1), dict(t="stay", to=1, at=1.5)])` |
| `roadmap` | a long way with many stations, one stop after the other | C12, G10, I26, J28, L28, L82, L107 | `S("roadmap", "desert-road", you=a("viewer-walk"), items=I("EGYPT", "RED SEA", "SINAI", "HOME", s=.1, g=.7), d=2.8)` |
| `stairs` | it goes up step by step, more and more | L93, L103 | `S("stairs", "temple", you=a("viewer"), items=I("PRAY", "WAIT", "TRUST", "WALK", g=.5))` |
| `hexes` | three possible answers, and in the end only one stays | J26, L48, L71 | `S("hexes", "palace-dark", items=DS(.1, .3), pick=[2, 1.6])` |
| `orbit` | one big word and everything that belongs to it | L10, L46, L63, L88 | `S("orbit", "night-count", t="GRACE", items=I("free", "for all", "today", "undeserved", "costly", g=.3))` |
| `loop` | the end leads back to the beginning | L76 | `S("loop", "heaven", a=sc("garden", f("adam-eve-hide", 50, 60), t="THE GARDEN"), b=sc("jewelcity" if 0 else "heaven-gate", f("people", 50, 40), t="THE CITY"), go=.7)` |
| `chiasm` | the story is built like a mirror, the middle is the point | L83, L100 | `S("chiasm", "library", items=[dict(t="GARDEN", at=.1), dict(t="PROMISE", at=.35), dict(t="THE CROSS", at=1.4), dict(t="PROMISE KEPT", at=.85), dict(t="GARDEN CITY", at=1.1)])` |
| `giants` | somebody is much bigger and stronger than the other one | L16, L41, L94 | `S("giants", "war", items=[dict(img=a("viewer"), t="YOU", at=.1), dict(img=a("herod-rage"), t="THE KING", at=.6), dict(img=a("foe-point"), t="THE ENEMY", at=1.2, sil=1)])` |
| `rec` | the exact place and hour, as if a camera was there | L64 | `S("rec", "golgotha", **sc("golgotha", f("jesus-cross", 50, 78)), t="JERUSALEM, FRIDAY, 9 AM")` |
| `puppeteer` | somebody else is secretly pulling the strings | L80 | `S("puppeteer", "herod", hand=a("foe-hand"), figs=[dict(img=a("princes")) if 0 else dict(img=a("persian-king")), dict(img=a("herod-smile"))])` |
| `cards` | reminds us of earlier moments, three pictures of a life | C3, I25, J9, K3, K17, L24, L32, L81, L87 | `S("cards", "bedroom", scenes=[sc("garden", f("adam-eve-hide", 50, 60), t="ADAM", at=.1), sc("nile", f("basket-baby", 50, 40), t="MOSES", at=.5), sc("stable", f("mary-baby", 50, 80), t="JESUS", at=.9)])` |
| `strips` | shows three worlds or three stories at the same time | I24, L56, L77 | `S("strips", "palace-dark", scenes=DS(0, .35))` |
| `gavel` | a judge decides, the verdict falls, guilty or free | L90, L97 | `S("gavel", "palace-dark", t="NOT GUILTY", go=.9)` |
| `pulse` | life or death, a heart that beats, it happens again and again | L122 | `S("pulse", "palace-dark", t="THREE TIMES", times=[.6, 1.2, 1.8], dur=2.6, d=2.6)` |
| `dial` | the right moment has come, the wheel stops at the right one | L110, L123 | `S("dial", "night-count", labels=["PRIDE", "MONEY", "FAME", "JESUS", "FEAR", "WORK"], to=3, go=1.6)` |
| `bookstacks` | many books and verses say the same, proof on proof | F2, J13, L47, L91 | `S("bookstacks", "library", left=I("ISAIAH 7", "MICAH 5", "PSALM 22", g=.4), right=I("MATTHEW 1", "LUKE 2", "JOHN 19", s=.4, g=.4))` |
| `bubblepic` | somebody tells what happened, we see what he says | J29, K15, L27, L78 | `S("bubblepic", "library", img=a("host-explain"), **sc("stable", f("mary-baby", 50, 84)))` |
| `peek` | somebody is watching or comes in from the side | C5, C11, I19, LK9 | `S("peek", "garden", img=a("foe-peek"), side="right")` |
| `cage` | somebody is trapped by guilt, fear or lies, and gets free | L70 | `S("cage", "palace-dark", img=a("viewer-sad"), words=["GUILT", "SHAME", "FEAR", "DEBT", "LIES"], go=1.5)` |
| `rails` | several kingdoms or stories run at the same time | L34, L60, L101 | `S("rails", "map", rails=[dict(t="ISRAEL", at=.1, marks=[dict(t="DAVID", p=.35, at=.6), dict(t="EXILE", p=.75, at=1.0)]), dict(t="BABYLON", at=.3, marks=[dict(t="FALLS", p=.85, at=1.2)]), dict(t="ROME", at=.5, marks=[dict(t="JESUS", p=.6, at=1.5)])])` |
| `strikeout` | not this but that: one word is wrong, another one is right | B13, F4, G5, L104, L114 | `S("strikeout", "street", a="GOOD LUCK", b="GOD'S PLAN", go=.9)` |
| `summit` | a hard way up, falling and going on, at last the top | L99, L108 | `S("summit", "nile", you=a("viewer-walk"), items=I("DOUBT", "FAILURE", "MERCY", s=.1, g=.8), d=2.8)` |
| `reasons` | counts the reasons: first, second, third | G2, I16, J7, J21, K4, K13 | `S("reasons", "autumn", head="WHY SEPTEMBER?", items=I("THE PRIEST", "THE SHEEP", "THE FEAST", s=.1, g=.75), d=2.6)` |
| `circles` | two things are the same, or not the same at all | F7, L11, L12 | `S("circles", "heaven", a=sc("garden", f("adam-eve-hide", 50, 60), t="ADAM"), b=sc("tomb", f("jesus-risen", 50, 80), t="JESUS"), sign="≠", go=.9)` |
| `poll` | asks the viewer for an opinion, a vote, an answer in the comments | J19 | `S("poll", "lineup", q="WHICH DATE DO YOU PICK?", opts=[dict(t="December"), dict(t="Spring"), dict(t="September")], hit=1.1, pick=2)` |
| `progress` | how close we are to the answer, stay until the end, subscribe | L57, L115 | `S("progress", "palace-dark", t="THE ANSWER", keys=[[.3, .35], [1.0, .7], [1.6, 1]], open=1.9, d=2.8)` |
| `stops` | leaves one place and goes to the next one, the next chapter | F1 | `S("stops", "desert-road", a=sc("garden", f("adam-eve-hide", 50, 60), t="LAST: EDEN"), b=sc("war", f("soldiers-march", 50, 40), t="NEXT: THE FLOOD"), you=a("viewer-walk"), go=.6)` |
| `worlds` | one person stays the same while the world and the years around change | J10, J23, K12, L26, L105, L106, LK7, T1 | `S("worlds", "garden", img=a("moses-lead"), scenes=[sc("nile", t="EGYPT", at=0), sc("desert-road", t="DESERT", at=.9), sc("heaven", t="GLORY", at=1.7)])` |
| `btn` | subscribe or like: the button is pressed, because there is a reason | G9 | see `projects/format-test/film.py` |

## Old entries that live in our other devices
- `arrows`: J12
- `bloodink`: K11
- `bloodmoon`: D6
- `blueprint`: L40
- `board`: J14
- `bookopen`: L119
- `boxes`: G1, L35
- `candle`: E6
- `candleglow`: I31, L19
- `cardflip`: J25
- `chess`: LK5
- `cloudrace`: H3
- `constel`: L79
- `contourmap`: L14
- `crashzoom`: L18
- `daynight`: L98
- `desk`: E10, F8, K1
- `dissolvedust`: L3
- `domino`: L125
- `evidence`: L13
- `file`: G4, L42
- `geode`: L116
- `glassbreak`: D7
- `groundsplit`: C13
- `halospin`: L75
- `journey`: J15
- `keyhole`: E2
- `laser`: L92
- `lightpulse`: L126
- `lightwrite`: L120
- `liquidmorph`: L52, T8
- `magnify`: L124
- `medal`: I27
- `meter`: L2
- `mosaic`: L74
- `mountainpass`: L44
- `neonword`: L117
- `ophanim`: L96
- `phone`: L95
- `pile`: L39
- `planetrise`: L50, L109
- `polaroid`: L65, L128
- `popupbook`: L127
- `portal`: D4, K7, L38
- `rackfocus`: I3, J11, L9, L20, LK10
- `rain`: L29
- `rainbow`: L66
- `redacted`: L58, L89
- `redsky`: L43
- `ripples`: H5
- `ruler`: K8
- `searchbeam`: D3, L113
- `shadow`: L6
- `shadowpass`: C9
- `silhouette`: L1, L118
- `slices`: E5
- `splitscreen`: L121
- `stormsea`: H1, H2
- `swap`: C7
- `thermal`: L45
- `three`: G7
- `thunder`: H4
- `timeline`: L61
- `timetunnel`: E4
- `tv`: G8, L102
- `verse`: B15, B21
- `vinegrow`: C8
- `waterline`: L51
- `web`: L25
- `xray`: K9
- `zoomthrough`: J6, L37

## Old entries that are not a device
- **Text look:** stack (B1, B2, B4, B6, B9, F5, I9, J2, J5); slam (B3, B7, I6, I7, J4, L59); third (B5, B11, I11, L85); giant (B8, I8, L22); sign (B14, F10); dict (B16); define (B17); pixel (F11, L5, L30); rank (G6); banner (I12, I13); chapter (I32, J31, L84); whisper (J20); tiles (K5); neon (L23)
- **Transition:** cut (E1); iris (E3, L69); blur (I2); slide (I4, T2); whip (I5); flash (I28, L8, T4); black (I29); through (J27)
- **Camera:** travel (A1, A3, A7, J16, L21, L53); push (A2)
- **How a shot is built (layers, light, pose):** front (A4, A5, A6, I30, L7, L17, L67, LK1, T7); bubble (B18, B19, I20); enter (C1, I17, T10, T11); ghost (C4, J30); glow (C6, D2, F9, L72); prop (C10); grade (D1, D5, K10); host (E8); walk (H6); pose (I18, L4); hold (LK3, T12); high (LK8); handoff (T3)
- **Rule of the gates:** endscreen (E9); motionblur (I1); pausebeat (J8); anchor (LK6, T6); match (T5); living (T9); rhythm (T13)
