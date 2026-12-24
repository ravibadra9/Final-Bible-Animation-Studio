# THE CINEMA KIT: 300 devices with real motion (LOCKED by the owner, 2026-12-24)

Owner: "the visual style is nothing special, I want a real feel: rain, thunderstorm, fire ... 100 more devices, top notch, next level editor style." Then: "double the numbers and lock 200 more."

Drawn by the graphics card (code: `engine/src/flat/CineGL.ts`, `CineGL2.ts`, `CineGL3.ts`, `Cine.tsx`): real rain, fire, smoke, water and light, and **the light falls on our people**. See them all: `projects/cinema-kit/` (`reel100.py`, `reel200.py`, `sheet.py`, `reel_sound.py`).

## Rules
1. **This is the leading look of every new film.** At least half of the sentences use a cinema device (gate in `scripts/analyse_script.py`). Our trademarks (`window`, `truth`, `step`) stay.
2. The meaning of the sentence chooses the device, never the effect. Rain = sorrow, not decoration.
3. Every device at most twice in a film, at least 12 sentences apart. Change the group: never three fires or three waters in a row.
4. A cinema device fills the whole picture: put it alone in a shot: `S("5", "#000000", [], [], [], [D(...)], cam=dict(z=[1, 1]))`. People go INSIDE it (`**sc("street", fig(...))`), then they get the light.
5. Dark and bright shots change. After two dark ones a bright one.
6. Its sound: `amb_rain`, `amb_storm`, `amb_sea`, `amb_fire`, `amb_wind`, `amb_deep`, `amb_quake`, `amb_stone` ... (`library/sfx`, made by us), hits with `@word`.
7. Render on the NVIDIA card (`scripts/render_gpu.py`). `scripts/cine_check.py` compiles all of them, `sheet.py` draws them.

## The fields
`bg`/`figs` = place and people (from `sc()`), `b` = the second scene behind it (`b=sc(...)`), `t` = big word (`fs` size, `tx`, `ty` place in pixels), `go` = when it happens (a word time works: `go="5:fell"`), `lx`, `ly` = where the light is (0 to 1, y goes up), `air=1` on a figure = no shadow on the ground.

## Sky and weather (42)
| Device | Use it when the sentence is about ... | Example |
|---|---|---|
| `rainfall` | sorrow, waiting, a hard night; rain falls and the ground is wet | `D("rainfall", 0, t="IT RAINED", fs=170, ty=200, **sc("street", fig("cain-alone", 40, 66, 7)))` |
| `thunder` | the anger of heaven, a shock; clouds, lightning, everything lights up | `D("thunder", 0, go=0.5, **sc("golgotha", fig("jesus-cross", 40, 78, 4), fig("mothers-cry", 76, 30, 5)))` |
| `boltstrike` | one sudden moment changes everything; a bolt hits the ground | `D("boltstrike", 0, go=0.8, fs=230, t="ELIJAH", ty=200, **sc("golgotha", fig("prophet", 20, 62, 6)))` |
| `hurricane` | chaos, nothing holds; the wind throws everything sideways | `D("hurricane", 0, **sc("tyre", fig("peter-run", 48, 58, 8)))` |
| `whirlwind` | God answers out of the whirlwind; a force nobody can stop | `D("whirlwind", 0, **sc("field", fig("job", 26, 52, 5)))` |
| `snowfall` | silence, a cold and lonely time | `D("snowfall", 0, **sc("night-count", fig("family-donkey", 50, 46, 7)))` |
| `firehail` | a plague, a judgment that falls from the sky (Exodus 9) | `D("firehail", 0, **sc("egypt-hall", fig("servants-angry", 50, 44, 5)))` |
| `fogbank` | nobody can see the truth yet; somebody comes out of the fog | `D("fogbank", 0, go=0.9, **sc("field", fig("prophet", 50, 80, 3)))` |
| `sandstorm` | the desert, a hard way, everything disappears | `D("sandstorm", 0, fs=190, t="40 YEARS", ty=200, **sc("desert-road", fig("courier", 50, 52, 6)))` |
| `cloudsea` | heaven, a view from above, peace after the storm | `D("cloudsea", 0, lx=0.72, ly=0.72, **dict(figs=[fig("jesus-teach", 50, 62, 6)]))` |
| `cloudbreak` | hope breaks in; the sky opens and one beam falls down | `D("cloudbreak", 0, go=0.8, fs=170, t="FORGIVEN", ty=200, **sc("beach", fig("peter-kneel", 50, 54, 5)))` |
| `wetglass` | sadness, somebody looks out and waits; drops run down the glass | `D("wetglass", 0, **sc("street", fig("viewer-sad", 50, 60, 6)))` |
| `aurora` | wonder, the glory of the Creator in the night | `D("aurora", 0, **sc("sheepfield", fig("shepherds", 50, 44, 6)))` |
| `sunshower` | a promise after the judgment; sun and rain together | `D("sunshower", 0, fs=150, ty=190, t="A PROMISE", **sc("wheat", fig("family-donkey", 40, 46, 6)))` |
| `puddlerain` | a lonely street in the rain; the world upside down in a puddle | `D("puddlerain", 0, **sc("street", fig("cain-alone", 50, 74, 6)))` |
| `cloudburst` | bad news comes suddenly; a wall of rain rolls over a bright day | `D("cloudburst", 0, **sc("street", fig("people", 50, 46, 6)))` |
| `stormfront` | danger comes closer; the dark front moves over the land | `D("stormfront", 0, go=1.3, **sc("field", fig("prophet", 24, 60, 5)))` |
| `sheetlight` | God speaks from the thick cloud; it lights up from inside without a bolt | `D("sheetlight", 0, **sc("desert-road", fig("moses-lead", 50, 40, 5)))` |
| `boltfield` | war in heaven, plague after plague; bolts everywhere on the horizon | `D("boltfield", 0, **sc("war", fig("soldiers-march", 50, 30, 10)))` |
| `hailstorm` | hard blows from above, one after another; hail jumps on the ground | `D("hailstorm", 0, **sc("egypt-hall", fig("servants-angry", 50, 44, 5)))` |
| `blizzard` | lost in the cold, no sight, only going on | `D("blizzard", 0, **sc("field", fig("cain-alone", 50, 62, 5)))` |
| `coldbreath` | he is alive and cold; every breath can be seen | `D("coldbreath", 0, lx=0.5, ly=0.63, **sc("night-count", fig("peter", 40, 88, -4)))` |
| `hillmist` | early morning, a quiet beginning; mist lies between the hills | `D("hillmist", 0, lx=0.66, **dict(figs=[fig("joseph-staff", 28, 58, 4)]))` |
| `mistwalk` | somebody comes, but nobody knows who; only a shape in the bright fog | `D("mistwalk", 0, lx=0.5, ly=0.62, **sc("wheat", fig("jesus-walk", 50, 66, 8)))` |
| `dustdevil` | an empty land; small winds dance and nothing lives here | `D("dustdevil", 0, **sc("desert-road", fig("slaves", 72, 30, 8)))` |
| `windlines` | the wind blows where it wants (John 3:8); something invisible moves everything | `D("windlines", 0, **sc("wheat", fig("mary-sit", 60, 46, 5)))` |
| `cloudrace` | time runs; clouds and their shadows race over the same place | `D("cloudrace", 0, **sc("wheat", fig("job", 50, 46, 5)))` |
| `towercloud` | a small beginning becomes a giant; Elijah's little cloud (1 Kings 18:44) | `D("towercloud", 0, **sc("tyre", fig("prophet", 20, 58, 5)))` |
| `cloudshape` | coming with the clouds (Daniel 7:13); a cloud takes the shape of somebody | `D("cloudshape", 0, **dict(figs=[fig("jesus-hug", 50, 82, 8)]))` |
| `moonclouds` | a night full of doubt; the light comes and goes | `D("moonclouds", 0, lx=0.66, ly=0.74, **sc("bethlehem", fig("viewer-sad", 28, 46, 5)))` |
| `redsky` | a warning in the sky (Matthew 16:3); a day of blood begins | `D("redsky", 0, lx=0.62, **dict(figs=[fig("soldiers-march", 40, 26, 30)]))` |
| `hangclouds` | the calm before judgment; the sky hangs heavy over them | `D("hangclouds", 0, **sc("babylon", fig("people", 50, 34, 5)))` |
| `roofdrip` | waiting inside, hour after hour; water drips from the roof | `D("roofdrip", 0, **sc("street", fig("viewer-sad", 50, 52, 5)))` |
| `rainshafts` | it rains there, but not here; one part of the land is blessed (Amos 4:7) | `D("rainshafts", 0, **sc("field", fig("farmer", 26, 62, 5)))` |
| `skyrift` | the heavens were torn open (Mark 1:10); another world looks in | `D("skyrift", 0, go=0.7, b=sc("heaven"), **sc("beach", fig("jesus-teach", 34, 60, 5)))` |
| `starwheel` | nights and years turn around one fixed point: he does not change | `D("starwheel", 0, lx=0.5, **dict(figs=[fig("shepherds", 50, 34, 4)]))` |
| `cometpass` | a rare sign, once in a lifetime | `D("cometpass", 0, **sc("sheepfield", fig("wise-camels", 34, 30, 5)))` |
| `featherfall` | an angel was here; soft feathers fall, protected under his wings (Psalm 91:4) | `D("featherfall", 0, **sc("bedroom", fig("mary-sit", 50, 56, 5)))` |
| `manna` | bread from heaven, enough for one day (Exodus 16) | `D("manna", 0, **sc("desert-road", fig("people", 50, 40, 8)))` |
| `ravens` | death is near, but also Elijah's ravens who bring bread | `D("ravens", 0, **sc("field", fig("prophet", 50, 60, 5)))` |
| `skyfire` | the day of the Lord: even the sky burns (2 Peter 3:10) | `D("skyfire", 0, **sc("war", fig("people", 50, 36, 5)))` |
| `skyroll` | the sky rolls up like a scroll (Revelation 6:14) | `D("skyroll", 0, go=0.8, **sc("desert-road", fig("people", 28, 34, 5)))` |

## Fire (51)
| Device | Use it when the sentence is about ... | Example |
|---|---|---|
| `wildfire` | destruction spreads, war, a city burns | `D("wildfire", 0, fs=170, t="THE FALL", ty=200, **sc("babylon", fig("king-babylon", 50, 72, 5)))` |
| `campfire` | people talk at night, a secret, a denial; the light flickers on their faces | `D("campfire", 0, lx=0.52, ly=0.15, **sc("courtyard", fig("shepherds", 25, 48, 6), fig("joseph-staff", 78, 62, 5)))` |
| `holyfire` | God is near, holy and not destroying: the bush burns and does not burn up | `D("holyfire", 0, ly=0.42, fs=130, ty=130, t="HOLY GROUND", **sc("desert-road", fig("prophet", 50, 74, 6)))` |
| `burnpaper` | the old story ends, a letter or a law is burnt, and another picture is behind it | `D("burnpaper", 0, go=0.9, b=sc("rome-sun", fig("paul-write", 50, 70, 5)), **sc("library", fig("notice", 50, 70, 14)))` |
| `emberfall` | after the battle, a memory still glows | `D("emberfall", 0, **sc("rome-feast", fig("people", 50, 46, 6)))` |
| `firewall` | a way opens through the fire; the danger steps aside | `D("firewall", 0, go=0.8, b=sc("street", fig("jesus-walk", 50, 74, 5)))` |
| `firepillar` | God leads by night (Exodus 13); one bright thing shows the way | `D("firepillar", 0, lx=0.64, **sc("desert-road", fig("moses-lead", 27, 40, 5)))` |
| `furnace` | the hardest test, and somebody stands in it unhurt (Daniel 3) | `D("furnace", 0, fs=140, ty=130, t="NOT BURNT", **dict(figs=[fig("cain-alone", 26, 56, 6), fig("peter-deny", 46, 56, 4), fig("joseph-staff", 66, 58, 6, flip=True), fig("hands-light", 84, 18, 46)]))` |
| `meteors` | fire from heaven, Sodom; the end comes fast | `D("meteors", 0, fs=190, ty=190, t="SODOM", **sc("babylon", fig("mothers-cry", 26, 36, 5)))` |
| `lavaflow` | anger under the surface, hell, a heart that is hard and burning | `D("lavaflow", 0, fs=250, ty=540, t="PRIDE")` |
| `torchlight` | somebody searches in the dark; the torch finds one thing after another | `D("torchlight", 0, **sc("palace-dark", fig("soldier-torch", 24, 70, 5), fig("family-hide", 74, 36, 6)))` |
| `candleglow` | a quiet hope, a life; the candle goes out | `D("candleglow", 0, go=1.4, lx=0.68, ly=0.52, **sc("bedroom", fig("job", 32, 62, 6)))` |
| `firetext` | one word burns itself in: a name of God, a warning | `D("firetext", 0, fs=300, ty=540, t="PENTECOST", **sc("upper-room"))` |
| `ashfall` | everything is over; grief, repentance in ashes | `D("ashfall", 0, **sc("war", fig("cain-alone", 66, 62, 6)))` |
| `smokereveal` | the truth was covered; the smoke clears and we see it | `D("smokereveal", 0, go=0.8, b=sc("babylon", fig("slaves", 50, 46, 6)), **sc("war"))` |
| `blast` | the turning point hits like an explosion | `D("blast", 0, go=0.7, **sc("war", fig("soldiers-march", 50, 34, 6)))` |
| `incense` | prayers go up like incense (Revelation 8); a quiet holy moment | `D("incense", 0, **sc("temple", fig("mary-sit", 50, 56, 5)))` |
| `candlerow` | one light lights the next; prayer, memory, hope that spreads | `D("candlerow", 0, **sc("temple", fig("mary-sit", 50, 50, 5)))` |
| `oillamp` | your word is a lamp (Psalm 119:105); the wise women keep their oil | `D("oillamp", 0, lx=0.64, ly=0.5, **sc("bedroom", fig("scribe", 30, 60, 5)))` |
| `matchstrike` | one idea, one small act starts everything (James 3:5) | `D("matchstrike", 0, lx=0.6, ly=0.5, go=0.7, **sc("street", fig("viewer", 28, 70, 5)))` |
| `bonfire` | a great feast or a sacrifice; people stand dark around the fire | `D("bonfire", 0, **dict(figs=[fig("shepherds", 22, 40, 3), fig("roman-party", 80, 36, 3)]))` |
| `fireball` | a power that nobody can hold in his hands | `D("fireball", 0, lx=0.6, ly=0.58, **sc("war", fig("wise-kneel", 24, 34, 5)))` |
| `firering` | no way out; or protected: a wall of fire around her (Zechariah 2:5) | `D("firering", 0, **sc("desert-road", fig("three-men", 50, 52, 12)))` |
| `sparkshower` | work, power, a breakthrough; sparks rain down | `D("sparkshower", 0, **sc("palace-dark", fig("slaves", 50, 40, 5)))` |
| `forge` | God forms a person under pressure; swords into plows (Isaiah 2:4) | `D("forge", 0, **sc("colonial-room"))` |
| `moltenpour` | refined like gold in the fire (Zechariah 13:9); a cast idol | `D("moltenpour", 0, **sc("idol-temple", fig("idol-carver", 22, 50, 5)))` |
| `burnedge` | an old document, a memory in danger; the edges already burn | `D("burnedge", 0, **sc("library", fig("scribe", 50, 72, 5)))` |
| `wordburn` | a word, a law or a debt burns away letter by letter | `D("wordburn", 0, t="DEBT", fs=420, ty=540, go=0.6, **sc("library"))` |
| `ashword` | fame, money, a name: gone with the wind like ash | `D("ashword", 0, t="FAME", fs=420, ty=540, go=0.5, **sc("palace-dark"))` |
| `smolder` | it looks dead, but it still burns inside; old hate, old love | `D("smolder", 0, **dict(figs=[fig("cain-alone", 50, 60, 5)]))` |
| `coalbed` | the fire of coals (John 18 and 21); coals of fire on his head | `D("coalbed", 0)` |
| `fireeyes` | eyes like a flame of fire (Revelation 1:14); something watches from the dark | `D("fireeyes", 0)` |
| `firewings` | a messenger of God, a seraph (Isaiah 6); burning wings open | `D("firewings", 0, lx=0.5, **sc("heaven-gate", fig("gabriel", 50, 60, 12)))` |
| `firewheel` | a wheel inside a wheel (Ezekiel 1); the chariot of fire (2 Kings 2:11) | `D("firewheel", 0, lx=0.6, ly=0.6, **sc("field", fig("prophet", 22, 56, 5)))` |
| `firesword` | the way back is closed by a flaming sword (Genesis 3:24) | `D("firesword", 0, lx=0.6, ly=0.52, **sc("garden", fig("adam-eve-hide", 20, 34, 5)))` |
| `firetongues` | Pentecost: a flame comes down on every single one (Acts 2:3) | `D("firetongues", 0, ly=0.66, **sc("upper-room", fig("people", 50, 48, 5)))` |
| `altarfire` | a sacrifice; Abraham, Elijah, the price that is paid | `D("altarfire", 0, lx=0.6, **sc("field", fig("prophet", 24, 58, 5)))` |
| `smokecolumn` | seen from far away: something terrible happened there (Genesis 19:28) | `D("smokecolumn", 0, lx=0.62, **sc("babylon", fig("job", 20, 40, 5)))` |
| `volcano` | Sinai was all smoke, because God came down in fire (Exodus 19:18) | `D("volcano", 0, go=0.9, **sc("desert-road", fig("people", 50, 22, 4)))` |
| `lavafall` | wrath poured out; nothing can stand below it | `D("lavafall", 0, **dict(figs=[fig("soldiers-march", 50, 24, 8)]))` |
| `firelake` | the lake of fire (Revelation 20); the place nobody should reach | `D("firelake", 0, **dict(figs=[fig("cain-alone", 22, 36, 6)]))` |
| `cityfire` | Jerusalem 70 AD, Babylon has fallen; a whole city in flames | `D("cityfire", 0, **dict(figs=[fig("mothers-cry", 50, 26, 3)]))` |
| `torchline` | they come at night to arrest him; an army with torches (John 18:3) | `D("torchline", 0, **dict(figs=[fig("jesus-hug", 18, 46, 3)]))` |
| `joyburst` | joy in heaven over one who comes home (Luke 15:7) | `D("joyburst", 0, **sc("bethlehem", fig("roman-party", 50, 36, 5)))` |
| `fuse` | it will explode, only a question of time; a plan runs to its end | `D("fuse", 0, go=1.1, **sc("colonial-room"))` |
| `inferno` | falling into the fire; a nightmare without a floor | `D("inferno", 0, **dict(figs=[fig("viewer-sad", 50, 40, 34)]))` |
| `flamewipe` | fire runs over the picture and leaves a new one | `D("flamewipe", 0, go=0.9, b=sc("temple", fig("priest-lamp", 50, 66, 5)), **sc("idol-temple", fig("idol-worship", 50, 40, 5)))` |
| `firebody` | our God is a consuming fire (Hebrews 12:29); somebody made of flames | `D("firebody", 0, **sc("palace-dark", fig("jesus-hug", 50, 80, 3)))` |
| `smokebody` | a vapour that appears for a little time (James 4:14); a spirit, a vision | `D("smokebody", 0, **sc("palace-dark", fig("prophet", 50, 80, 3)))` |
| `brandmark` | a mark that never goes away; property of a king | `D("brandmark", 0, t="SLAVE", fs=360, ty=540, go=0.5)` |
| `emberheart` | was not our heart burning within us? (Luke 24:32) | `D("emberheart", 0, lx=0.5, ly=0.54, **sc("palace-dark"))` |

## Water (45)
| Device | Use it when the sentence is about ... | Example |
|---|---|---|
| `oceanwaves` | wide and calm, a journey begins, the call at the lake | `D("oceanwaves", 0, lx=0.62, fs=150, t="THE WATERS", ty=200)` |
| `stormsea` | fear at sea; Jonah, the disciples in the boat | `D("stormsea", 0, go=1.1, **dict(figs=[fig("basket-baby", 50, 24, 33)]))` |
| `underwater` | deep down, alone, no way out by himself; sinking | `D("underwater", 0, fs=180, t="JONAH", ty=200, **dict(figs=[fig("viewer-sad", 50, 44, 28)]))` |
| `partedsea` | God makes a way where there was none (Exodus 14) | `D("partedsea", 0, go=0.8, fs=190, ty=170, t="A WAY", **sc("desert-road", fig("moses-lead", 50, 28, 4)))` |
| `ripples` | one small act has a long effect; a drop hits the still water | `D("ripples", 0, go=0.4, **sc("beach", fig("john-baptist", 50, 80, 4)))` |
| `mirrorlake` | the reflection shows something else: who he really is | `D("mirrorlake", 0, go=1.0, b=sc("beach", fig("peter-cry", 50, 60, 4)), **sc("beach", fig("peter", 50, 70, 4)))` |
| `flood` | the days of Noah; it rises and nobody can stop it | `D("flood", 0, go=1.2, **sc("street", fig("people", 50, 48, 6)))` |
| `waterfall` | grace without end, living water | `D("waterfall", 0, **sc("garden", fig("jesus-teach", 50, 56, 5)))` |
| `bloodriver` | the first plague; something good becomes a sign of judgment | `D("bloodriver", 0, go=0.9, t="BLOOD", fs=170, ty=200, **sc("nile", fig("pharaoh-point", 80, 66, 6)))` |
| `teardrop` | somebody cries; we see the world through one tear | `D("teardrop", 0, go=1.0, **sc("courtyard", fig("peter-cry", 50, 76, 3)))` |
| `inkwater` | a story begins to form, a memory comes up like ink in water | `D("inkwater", 0, go=0.9, b=sc("bedroom", fig("viewer-sad", 50, 60, 6)))` |
| `frostover` | a heart becomes cold and hard | `D("frostover", 0, go=1.0, fs=200, t="SILENCE", ty=200, **sc("palace-dark", fig("king-tyre", 50, 74, 5)))` |
| `wineturn` | water becomes wine (John 2); the ordinary becomes wonderful | `D("wineturn", 0, go=1.1, fs=520, ty=540, t="WINE", **sc("upper-room"))` |
| `moonwater` | faith goes where nobody can walk; Jesus on the water at night | `D("moonwater", 0, lx=0.66, **dict(figs=[fig("jesus-walk", 40, 52, 22)]))` |
| `surfacing` | baptism, saved from the deep; the first breath above the water | `D("surfacing", 0, go=1.0, **sc("beach", fig("jesus-teach", 50, 74, 5)))` |
| `wavecrash` | it hits him with full force; after the wave everything is different | `D("wavecrash", 0, go=0.8, b=sc("beach", fig("peter-kneel", 50, 60, 5)), **sc("beach", fig("peter", 50, 74, 5)))` |
| `whirlpool` | pulled down, deeper and deeper; addiction, sin, despair | `D("whirlpool", 0, **dict(figs=[fig("cain-alone", 50, 34, 32)]))` |
| `tidalwave` | small people before a giant power; Pharaoh's army sees the sea come back | `D("tidalwave", 0, **sc("desert-road", fig("soldiers-march", 50, 20, 6)))` |
| `dropcrown` | one drop, one tear, one small moment in slow motion | `D("dropcrown", 0, go=0.6, **sc("bedroom"))` |
| `icecrack` | the cold silence breaks; the ground under his feet is not safe | `D("icecrack", 0, go=0.6, ly=0.45, **sc("night-count", fig("peter", 50, 60, 5)))` |
| `icemelt` | a cold heart becomes soft (Ezekiel 36:26); winter is over | `D("icemelt", 0, **sc("garden", fig("viewer", 50, 74, 5)))` |
| `waterline` | between life and death, half in the world and half under it | `D("waterline", 0, lx=0.7, **dict(figs=[fig("peter", 50, 74, 12)]))` |
| `seabed` | what lies hidden on the ground of the sea; sins thrown into the depths (Micah 7:19) | `D("seabed", 0)` |
| `glowsea` | wonder at night; light where nobody expected it | `D("glowsea", 0, **dict(figs=[fig("jesus-walk", 40, 44, 24)]))` |
| `fishschool` | the net was full to breaking (Luke 5:6) | `D("fishschool", 0)` |
| `bigfish` | God had prepared a great fish (Jonah 1:17); something huge swims by | `D("bigfish", 0, **dict(figs=[fig("job", 12, 22, 22)]))` |
| `netcast` | cast the net on the right side (John 21:6); fishers of men | `D("netcast", 0, go=0.9, lx=0.62, ly=0.72, **dict(figs=[fig("peter", 14, 60, 5)]))` |
| `wellshaft` | Jacob's well (John 4); look down and see yourself | `D("wellshaft", 0, **sc("street", fig("mother-basket", 50, 66, 12)))` |
| `waterpour` | hands are washed, feet are washed (John 13); something is poured out | `D("waterpour", 0, lx=0.62, **sc("upper-room", fig("jesus-teach", 26, 60, 5)))` |
| `foamshore` | like the sand on the shore (Genesis 22:17); waves come and go | `D("foamshore", 0)` |
| `riverbend` | peace like a river; a long way through the land, seen from above | `D("riverbend", 0)` |
| `poollight` | the pool of Bethesda (John 5); a place where people hope for healing | `D("poollight", 0, **sc("temple", fig("people", 50, 42, 21)))` |
| `fountain` | a fountain of life (Psalm 36:9); joy that jumps up | `D("fountain", 0, **sc("garden"))` |
| `rockspring` | water out of the rock (Exodus 17:6); help from where nobody expected it | `D("rockspring", 0, go=0.6, **dict(figs=[fig("moses-lead", 22, 40, 3)]))` |
| `dewdrops` | I will be like the dew to Israel (Hosea 14:5); a fresh morning, small and pure | `D("dewdrops", 0, **sc("garden"))` |
| `waterword` | one word that quenches thirst; living, clear, in motion | `D("waterword", 0, t="LIFE", fs=480, ty=540, **sc("garden"))` |
| `bloodink` | the life is in the blood (Leviticus 17:11); guilt spreads, or a sacrifice for all | `D("bloodink", 0)` |
| `anointoil` | you anoint my head with oil (Psalm 23:5); David is chosen | `D("anointoil", 0, lx=0.5, **sc("persia", fig("david-harp", 50, 62, 5)))` |
| `milkhoney` | a land flowing with milk and honey (Exodus 3:8) | `D("milkhoney", 0)` |
| `floodgates` | all the fountains of the deep burst open (Genesis 7:11); it cannot be held back | `D("floodgates", 0, go=0.7)` |
| `icewalk` | one wrong step; faith on thin ground | `D("icewalk", 0, **sc("night-count", fig("peter", 50, 60, 13)))` |
| `fogmirror` | a message from somebody who was here; written with a finger | `D("fogmirror", 0, t="HELP", fs=400, ty=540, **sc("bedroom", fig("viewer", 50, 80, 0)))` |
| `sinking` | Lord, save me! (Matthew 14:30); the light goes away above him | `D("sinking", 0, **dict(figs=[fig("peter", 50, 56, 22)]))` |
| `calmsea` | Peace! Be still! (Mark 4:39); in one moment the storm is over | `D("calmsea", 0, go=0.8, **dict(figs=[fig("jesus-hug", 50, 40, 30)]))` |
| `cupfill` | let this cup pass from me (Matthew 26:39); the cup of suffering or of salvation | `D("cupfill", 0, lx=0.5, ly=0.52, **sc("garden"))` |

## Light and heaven (51)
| Device | Use it when the sentence is about ... | Example |
|---|---|---|
| `godrays` | holy presence; light streams past a person | `D("godrays", 0, lx=0.5, ly=0.86, **sc("stable", fig("mary-baby", 50, 70, 5)))` |
| `sunriser` | a new day, Easter morning; the night is over | `D("sunriser", 0, go=1.0, fs=230, ty=190, t="RISEN", **sc("tomb", fig("jesus-risen", 50, 62, 5)))` |
| `eclipse` | darkness at noon, the crucifixion (Matthew 27:45) | `D("eclipse", 0, go=1.0, **sc("golgotha", fig("jesus-cross", 50, 52, 5)))` |
| `daynight` | days and years go by over the same person | `D("daynight", 0, t="7 DAYS", fs=170, ty=200, **sc("garden", fig("sheep", 62, 26, 8)))` |
| `starflight` | before time, far away, through the heavens | `D("starflight", 0, go=1.0, **dict(figs=[fig("angels-choir", 50, 40, 28)]))` |
| `galaxy` | how big God is and how small we are; Abraham's stars | `D("galaxy", 0, fs=140, ty=880, t="IN THE BEGINNING")` |
| `firstlight` | Let there be light (Genesis 1:3); the very first moment | `D("firstlight", 0, go=1.0, fs=150, ty=850, t="LET THERE BE LIGHT")` |
| `bethstar` | a sign leads the way; the star of Bethlehem | `D("bethstar", 0, lx=0.68, **sc("bethlehem", fig("wise-camels", 34, 34, 7)))` |
| `starfall` | stars fall from heaven (Revelation 6); a wish, a wonder | `D("starfall", 0, **sc("desert-road", fig("prophet", 30, 70, 5)))` |
| `bloodmoon` | the end times, a warning in the sky (Joel 2) | `D("bloodmoon", 0, lx=0.66, go=1.0, **sc("war", fig("prophet", 26, 60, 6)))` |
| `glory` | glory, resurrection, transfiguration; too bright to look at | `D("glory", 0, go=0.9, **sc("heaven", fig("jesus-hug", 50, 76, 4)))` |
| `lensflare` | a heroic arrival; the camera looks into the sun | `D("lensflare", 0, **sc("garden", fig("eve-stand", 62, 74, 4)))` |
| `searchbeam` | all lights search for one person; found | `D("searchbeam", 0, go=0.9, **sc("palace-dark", fig("jesus-bound", 50, 72, 5)))` |
| `stainedlight` | church, tradition, a quiet beautiful truth in coloured light | `D("stainedlight", 0, **sc("temple", fig("jesus-table", 50, 48, 6)))` |
| `shadowpass` | something evil passes over the world; nobody sees it | `D("shadowpass", 0, **sc("garden", fig("adam-eve-hide", 72, 46, 4)))` |
| `silhouette` | a hero or a hard decision at sunset, only the shape counts | `D("silhouette", 0, lx=0.42, fs=190, ty=230, t="EXILE", **sc("field", fig("cain-alone", 60, 66, 9)))` |
| `jewelcity` | the new Jerusalem, streets of gold, every kind of jewel (Revelation 21) | `D("jewelcity", 0, fs=140, ty=880, t="NEW JERUSALEM", **dict(figs=[fig("angels-choir", 50, 34, 30)]))` |
| `doorlight` | a door opens for him; I have set before you an open door (Revelation 3:8) | `D("doorlight", 0, go=0.6, **sc("palace-dark", fig("viewer-walk", 50, 40, 10)))` |
| `windowbeam` | a quiet room, an ordinary day; God comes with a little light | `D("windowbeam", 0, **sc("bedroom", fig("mary-sit", 66, 46, 5)))` |
| `prisonbars` | in prison: Joseph, Paul, Peter; or the prison he built for himself | `D("prisonbars", 0, **sc("palace-dark", fig("scribe", 50, 62, 5)))` |
| `crosslight` | the cross shines into a dark room; it is finished | `D("crosslight", 0, **sc("bedroom", fig("viewer-sad", 72, 42, 5)))` |
| `halospin` | chosen and holy; a crown of light turns above him | `D("halospin", 0, lx=0.5, ly=0.68, **sc("temple", fig("mary-baby", 50, 66, 5)))` |
| `skylanterns` | prayers go up; remembering those who went before us | `D("skylanterns", 0, **sc("bethlehem", fig("people", 50, 32, 5)))` |
| `fireflies` | small lights in a dark world; you are the light of the world (Matthew 5:14) | `D("fireflies", 0, **sc("garden", fig("joash-play", 50, 36, 5)))` |
| `projector` | we look at the story like an old film; his life runs before his eyes | `D("projector", 0, **sc("golgotha", fig("jesus-cross", 50, 80, 5)))` |
| `prism` | one light, many colours: one God, many gifts (1 Corinthians 12) | `D("prism", 0, **sc("library", fig("scribe", 82, 44, 5)))` |
| `lightpulse` | a message goes out in rings: to the end of the earth (Acts 1:8) | `D("lightpulse", 0, lx=0.5, ly=0.52, c="#ffc45a", **sc("map"))` |
| `lightrain` | blessing is poured out, more than you can hold (Malachi 3:10) | `D("lightrain", 0, **sc("wheat", fig("jesus-hug", 50, 66, 5)))` |
| `ascension` | he was taken up while they were watching (Acts 1:9) | `D("ascension", 0, **sc("desert-road", fig("jesus-risen", 50, 52, 14)))` |
| `nebula` | the heavens declare the glory of God (Psalm 19:1) | `D("nebula", 0)` |
| `planetrise` | the whole world seen from above; for God so loved the world (John 3:16) | `D("planetrise", 0)` |
| `moonphases` | a month goes by, feast after feast; time in God's calendar | `D("moonphases", 0, **sc("desert-road", fig("joseph-staff", 50, 40, 5)))` |
| `blackhole` | a hunger that swallows everything; the outer darkness (Matthew 25:30) | `D("blackhole", 0, lx=0.5, ly=0.56)` |
| `supernova` | an end that is a new beginning; death brings life to the world | `D("supernova", 0, go=0.6, lx=0.5, ly=0.55)` |
| `sunface` | his face was like the sun shining at its brightest (Revelation 1:16) | `D("sunface", 0, lx=0.5, **dict(figs=[fig("jesus-walk", 50, 26, 26)]))` |
| `longshadow` | the day ends, the shadows grow; what he did follows him | `D("longshadow", 0, **sc("desert-road", fig("joseph-staff", 38, 52, 7)))` |
| `wallshadow` | his fear is bigger than he is; the shadow on the wall looks like a giant | `D("wallshadow", 0, **sc("bedroom", fig("viewer-sad", 50, 34, 4)))` |
| `outline` | who is it? only the edge of a person in total darkness | `D("outline", 0, **sc("palace-dark", fig("jesus-teach", 50, 84, 2)))` |
| `lightwrite` | a name is written in light; he writes it in the air | `D("lightwrite", 0, t="JESUS", fs=420, ty=540, **sc("palace-dark"))` |
| `neonword` | the big city at night, Babylon today; an offer that shines too much | `D("neonword", 0, t="MONEY", fs=400, ty=540, c="#ff3f8a", **sc("street"))` |
| `goldshine` | a title, a king, a great name; the best comes now | `D("goldshine", 0, t="KING", fs=480, ty=540, **sc("palace-dark"))` |
| `glassword` | clear as crystal: a truth you can look through | `D("glassword", 0, t="TRUTH", fs=420, ty=540, **sc("garden"))` |
| `starword` | he calls all the stars by name (Psalm 147:4); written in heaven | `D("starword", 0, t="YOUR NAME", fs=300, ty=540)` |
| `lightstairs` | Jacob's ladder (Genesis 28:12); step by step up to God | `D("lightstairs", 0, **dict(figs=[fig("joseph-sleep", 50, 18, 2)]))` |
| `leaflight` | a good shady place, the garden; he walks in the cool of the day (Genesis 3:8) | `D("leaflight", 0, **sc("garden", fig("jesus-walk", 40, 62, 5)))` |
| `moonroom` | a night without sleep; Nicodemus, Samuel hears his name | `D("moonroom", 0, **sc("bedroom", fig("joash-play", 34, 40, 5)))` |
| `lighthouse` | a light for those who are lost at sea; the church, a friend | `D("lighthouse", 0, **dict(figs=[fig("peter", 16, 40, 3)]))` |
| `strobe` | panic, a fight in the dark; we only see single moments | `D("strobe", 0, **sc("palace-dark", fig("herod-rage", 50, 82, 2)))` |
| `morningroom` | his mercies are new every morning (Lamentations 3:23) | `D("morningroom", 0, **sc("bedroom", fig("viewer", 50, 76, 5)))` |
| `goldenhour` | a beautiful memory; the last hour of a good day | `D("goldenhour", 0, **sc("wheat", fig("family-donkey", 42, 46, 8)))` |
| `ophanim` | wheels full of eyes (Ezekiel 1:18); a vision nobody can explain | `D("ophanim", 0, lx=0.5, ly=0.54)` |

## Earth and life (48)
| Device | Use it when the sentence is about ... | Example |
|---|---|---|
| `earthquake` | the ground shakes; the cross, a prison opens (Acts 16) | `D("earthquake", 0, go=0.5, **sc("temple", fig("priest-lamp", 50, 60, 6)))` |
| `groundsplit` | a separation nobody can cross; the earth opens (Numbers 16) | `D("groundsplit", 0, go=0.8, **sc("desert-road", fig("people", 20, 40, 14), fig("crowd-shout", 82, 38, 14)))` |
| `wallcrumble` | the walls of Jericho; a barrier falls stone by stone | `D("wallcrumble", 0, go=0.7, fs=300, ty=540, t="JERICHO", b=sc("babylon", fig("soldiers-march", 50, 34, 5)))` |
| `dustbreath` | the breath of life; dust becomes a man (Genesis 2:7) | `D("dustbreath", 0, go=1.2, fs=170, t="DUST", ty=200, **sc("field", fig("job", 50, 66, 5)))` |
| `dissolvedust` | you are dust; somebody is lost, a life goes with the wind | `D("dissolvedust", 0, go=0.6, **sc("field", fig("judas-bag", 50, 78, 4)))` |
| `sandwriting` | he wrote on the ground (John 8); written, and washed away | `D("sandwriting", 0, go=1.0, fs=280, ty=480, t="NO STONES")` |
| `stonecarve` | words that stay for ever, the commandments; carved in stone | `D("stonecarve", 0, fs=260, ty=540, t="I AM\nTHE LORD")` |
| `goldmelt` | riches, the golden calf, a crown, refined like gold | `D("goldmelt", 0, fs=240, ty=540, t="GOLDEN CALF", **sc("idol-temple"))` |
| `mirage` | thirst, temptation in the desert; is it real? | `D("mirage", 0, **sc("desert-road", fig("slaves", 60, 40, 8)))` |
| `leavesfall` | time goes by, a season ends, everything has its time | `D("leavesfall", 0, fs=170, t="400 YEARS", ty=200, **sc("street", fig("prophet", 34, 72, 5)))` |
| `blossoms` | new life, love, a wedding, spring after a long winter | `D("blossoms", 0, **sc("garden", fig("jesus-hug", 62, 72, 4), fig("joash-play", 34, 34, 5)))` |
| `locusts` | a plague, an army without number (Exodus 10, Joel 1) | `D("locusts", 0, **sc("nile", fig("pharaoh-point", 50, 72, 5, flip=True)))` |
| `whitebirds` | freedom, peace, the Spirit; a flock flies up | `D("whitebirds", 0, fs=230, ty=880, t="PEACE", **sc("heaven"))` |
| `goldenfield` | harvest, Ruth, a good land; the wind goes over the wheat | `D("goldenfield", 0, **dict(figs=[fig("mother-basket", 66, 50, 6)]))` |
| `vinegrow` | I am the vine (John 15); something small grows over everything | `D("vinegrow", 0, fs=250, ty=540, t="GROW", **sc("garden"))` |
| `rollstone` | the stone is rolled away; the grave is open and full of light | `D("rollstone", 0, go=0.8, **sc("tomb"))` |
| `sandpour` | time runs out, wealth trickles away; a house on sand (Matthew 7:26) | `D("sandpour", 0, lx=0.56, **sc("palace-dark", fig("king-feast", 22, 22, 5)))` |
| `dunewind` | forty years in the desert, no way, no shadow, only sand | `D("dunewind", 0, **dict(figs=[fig("moses-lead", 34, 26, 16)]))` |
| `drought` | no rain for three and a half years (James 5:17); a thirsty heart | `D("drought", 0, **sc("field", fig("farmer", 76, 56, 5)))` |
| `desertbloom` | the desert shall rejoice and blossom like a rose (Isaiah 35:1) | `D("desertbloom", 0, **sc("desert-road", fig("jesus-hug", 50, 58, 5)))` |
| `treegrow` | a tree planted by the water (Psalm 1:3); faith grows for years | `D("treegrow", 0, lx=0.56, **sc("field", fig("job", 18, 38, 5)))` |
| `witheredtree` | the fig tree dries up from the roots (Mark 11:20); a life without fruit | `D("witheredtree", 0, lx=0.6, **sc("field", fig("jesus-teach", 18, 56, 5)))` |
| `seedsprout` | unless a grain falls into the earth and dies (John 12:24) | `D("seedsprout", 0)` |
| `rootspread` | rooted deep (Colossians 2:7); the root of all evil; what lies under it | `D("rootspread", 0)` |
| `avalanche` | everything comes down at once; mountains, fall on us! (Revelation 6:16) | `D("avalanche", 0, **sc("war", fig("peter", 80, 34, 5)))` |
| `bouldercrush` | the weight comes straight at us; the stone that crushes kingdoms (Daniel 2:34) | `D("bouldercrush", 0, go=0.8, **sc("desert-road"))` |
| `pitview` | Joseph in the pit (Genesis 37:24); out of the depths I cry (Psalm 130) | `D("pitview", 0, **dict(figs=[fig("joash-play", 50, 40, 2)]))` |
| `mountainrise` | I will lift up my eyes to the hills (Psalm 121:1); a problem grows like a mountain | `D("mountainrise", 0, **dict(figs=[fig("prophet", 16, 40, 2)]))` |
| `mountainpass` | a narrow way through high rocks (Matthew 7:14); a long journey | `D("mountainpass", 0, **dict(figs=[fig("courier", 50, 30, 8)]))` |
| `potterwheel` | we are the clay, you are the potter (Isaiah 64:8, Jeremiah 18) | `D("potterwheel", 0, lx=0.5, **sc("colonial-room"))` |
| `potshatter` | you will break them like a potter's vessel (Psalm 2:9); Gideon's jars | `D("potshatter", 0, lx=0.5, go=0.6, **sc("babylon"))` |
| `claybody` | formed from clay, not finished yet; God still works on him | `D("claybody", 0, **sc("colonial-room", fig("david-harp", 50, 78, 5)))` |
| `saltpillar` | Lot's wife looks back (Genesis 19:26); he freezes and cannot move | `D("saltpillar", 0, go=0.5, **sc("war", fig("princess", 50, 74, 5)))` |
| `goldbody` | Nebuchadnezzar's image of gold (Daniel 3:1); people turn a man into an idol | `D("goldbody", 0, **sc("idol-temple", fig("king-babylon", 50, 88, 2)))` |
| `marblebody` | a hero of history, a monument; great, but cold and dead | `D("marblebody", 0, **sc("rome-sun", fig("king-tyre", 50, 84, 7)))` |
| `woodcarve` | the carpenter of Nazareth; the sign on the cross; words cut into wood | `D("woodcarve", 0, t="CARPENTER", fs=270, ty=540)` |
| `thorncreep` | thorns and thistles (Genesis 3:18); worries choke the good seed | `D("thorncreep", 0, **sc("garden", fig("cain-alone", 50, 60, 5)))` |
| `grassgrow` | all flesh is grass (Isaiah 40:6); he makes me lie down in green pastures | `D("grassgrow", 0, **sc("field", fig("sheep", 50, 30, 10)))` |
| `grapes` | good fruit (Galatians 5:22); the vineyard, wine for the feast | `D("grapes", 0, lx=0.5, **sc("wheat"))` |
| `breadbreak` | this is my body (Luke 22:19); their eyes were opened when he broke the bread | `D("breadbreak", 0, go=0.6, **sc("upper-room"))` |
| `footprints` | follow me: somebody walked here before you, step by step | `D("footprints", 0)` |
| `dustroad` | on the way: Abraham leaves, the caravan with Joseph, the road to Damascus | `D("dustroad", 0, **sc("desert-road", fig("courier", 60, 50, 8)))` |
| `stampede` | a crowd that cannot be stopped; the pigs of Gerasa, an army on horses | `D("stampede", 0, **sc("wheat"))` |
| `butterflies` | a new creation (2 Corinthians 5:17); the caterpillar is gone | `D("butterflies", 0, **sc("garden", fig("eve-stand", 50, 66, 5)))` |
| `serpentcoil` | the serpent was more subtle than all (Genesis 3:1); a lie that wraps itself around | `D("serpentcoil", 0, **sc("garden"))` |
| `spiderweb` | a trap that nobody sees; whoever forgets God leans on a spider's web (Job 8:14) | `D("spiderweb", 0, lx=0.5, **sc("stable"))` |
| `drybones` | the valley of dry bones (Ezekiel 37); what was dead comes together again | `D("drybones", 0, go=1.0, **sc("desert-road", fig("people", 50, 56, 8)))` |
| `gravesealed` | they rolled a great stone to the door (Matthew 27:60); it seems to be over | `D("gravesealed", 0, go=1.7, **sc("garden", fig("mothers-cry", 84, 26, 2)))` |

## Camera, glass, film and cloth (editor looks) (63)
| Device | Use it when the sentence is about ... | Example |
|---|---|---|
| `glassbreak` | an illusion breaks; the picture falls apart like glass and the truth is behind it | `D("glassbreak", 0, go=0.7, b=sc("heaven", fig("jesus-risen", 50, 78, 4)), **sc("golgotha", fig("cross", 50, 72, 5)))` |
| `mirrorcrack` | a broken picture of himself; he sees who he became | `D("mirrorcrack", 0, go=0.9, b=sc("war", fig("viewer-sad", 50, 70, 6)), **sc("garden", fig("eve-stand", 50, 90, 0)))` |
| `liquidmorph` | one thing slowly becomes another | `D("liquidmorph", 0, go=0.9, b=sc("beach", fig("peter-kneel", 50, 64, 5)), **sc("courtyard", fig("peter-deny", 50, 74, 4)))` |
| `dollyzoom` | the shock of understanding; the world runs away behind him | `D("dollyzoom", 0, **sc("golgotha", fig("viewer-doubt", 50, 84, -4)))` |
| `deepcamera` | a flat picture becomes a deep space, the camera moves through it | `D("deepcamera", 0, **sc("tyre", fig("joseph-staff", 50, 82, -4)))` |
| `rackfocus` | look here, not there; the focus jumps to the right person | `D("rackfocus", 0, go=0.9, **sc("rome-feast", fig("judas-bag", 66, 84, -2)))` |
| `filmburn` | a change of time or place with warm film light | `D("filmburn", 0, go=0.9, b=sc("heaven-gate", fig("viewer-walk", 50, 70, 5)), **sc("street", fig("viewer-doubt", 50, 84, 0)))` |
| `oldfilm` | a real memory, how it was in the past | `D("oldfilm", 0, fs=200, t="ROME", ty=200, **sc("rome-feast", fig("roman-party", 50, 46, 6)))` |
| `glitch` | a lie shows itself; the picture was manipulated | `D("glitch", 0, go=0.9, b=sc("golgotha", fig("coins", 50, 26, 34)), **sc("upper-room", fig("judas-bag", 50, 88, 0)))` |
| `hologram` | a modern look at an old person; data, a reconstruction | `D("hologram", 0, **dict(figs=[fig("prophet", 50, 74, 8)]))` |
| `doublexposure` | what a person carries inside: his past, his dream, his sin | `D("doublexposure", 0, b=sc("sheepfield"), **dict(figs=[fig("viewer", 50, 98, -4)]))` |
| `sketchin` | an idea becomes real; the drawing gets its colour | `D("sketchin", 0, go=1.3, **sc("beach", fig("peter", 34, 74, 3), fig("jesus-walk", 70, 74, 5, flip=True)))` |
| `brushpaint` | somebody paints a picture for us; a scene comes stroke by stroke | `D("brushpaint", 0, b=sc("wheat", fig("farmer", 60, 72, 5)))` |
| `speedramp` | speed; from a long road straight into the moment that counts | `D("speedramp", 0, go=1.0, b=sc("golgotha", fig("jesus-cross", 50, 90, 4)), **sc("desert-road"))` |
| `freezeframe` | stop! remember this person; the picture freezes and he is cut out | `D("freezeframe", 0, go=0.7, fs=300, ty=230, tx=430, t="YOU", **sc("street", fig("viewer-walk", 50, 84, 2)))` |
| `tiltshift` | from far above, the whole town like a small model | `D("tiltshift", 0, **sc("street", fig("people", 36, 20, 24), fig("sheep", 66, 13, 24)))` |
| `kaleido` | a vision, heaven in Revelation, a dream | `D("kaleido", 0, b=sc("heaven", fig("angels-choir", 50, 60, 20)))` |
| `timetunnel` | through the centuries to another time | `D("timetunnel", 0, go=1.1, b=sc("beach", fig("viewer", 50, 74, 5)), **sc("babylon"))` |
| `pagefold` | the next chapter; the whole scene turns like a page | `D("pagefold", 0, go=0.9, b=sc("street", fig("viewer", 50, 80, 4)), **sc("library", fig("scribe", 50, 72, 5)))` |
| `clothwave` | a banner, a kingdom, a flag of victory in the wind | `D("clothwave", 0, **sc("persia", fig("david-harp", 50, 74, 5)))` |
| `veiltear` | the curtain of the temple tears from top to bottom (Matthew 27:51) | `D("veiltear", 0, go=0.6, b=sc("heaven-gate", fig("hands-light", 50, 40, 24)), **sc("temple"))` |
| `whippan` | meanwhile, in another place; the camera whips to the next scene | `D("whippan", 0, go=0.9, b=sc("beach", fig("jesus-hug", 50, 74, 5)), **sc("courtyard", fig("peter-deny", 50, 72, 5)))` |
| `crashzoom` | wait. What? Look closer! Closer! three hard jumps to the face | `D("crashzoom", 0, lx=0.5, ly=0.66, go=0.5, **sc("courtyard", fig("peter-deny", 50, 82, 0)))` |
| `splitscreen` | then and now, he and she, two stories at the same moment | `D("splitscreen", 0, b=sc("golgotha", fig("jesus-cross", 40, 78, 5)), **sc("rome-feast", fig("roman-party", 66, 40, 5)))` |
| `filmstrip` | picture after picture: his whole life, a chain of moments | `D("filmstrip", 0, b=sc("courtyard", fig("peter-deny", 50, 76, 5)), **sc("beach", fig("peter", 50, 76, 5)))` |
| `polaroid` | keep this picture in mind; a family photo slowly appears | `D("polaroid", 0, **sc("garden", fig("joash-play", 34, 50, 5), fig("mary-sit", 64, 66, 5)))` |
| `newsprint` | breaking news in the year 33; what would the newspaper write? | `D("newsprint", 0, t="HE IS RISEN", fs=190, ty=540, **sc("golgotha", fig("jesus-cross", 50, 84, 5)))` |
| `comicpop` | action and humour; David against Goliath like a comic book | `D("comicpop", 0, **sc("war", fig("david-harp", 50, 80, 0)))` |
| `watercolour` | a tender memory; the scene flows onto the paper like watercolour | `D("watercolour", 0, **sc("beach", fig("jesus-walk", 40, 70, 5)))` |
| `oilpaint` | like a painting by an old master; a holy, famous scene | `D("oilpaint", 0, **sc("stable", fig("mary-baby", 50, 78, 5)))` |
| `mosaic` | the first churches told the story like this: stone by stone, a whole picture | `D("mosaic", 0, **sc("rome-sun", fig("jesus-hug", 50, 88, 0)))` |
| `stainedglass` | a story from the church window; light makes the old picture speak | `D("stainedglass", 0, **sc("sheepfield", fig("jesus-hug", 50, 82, 3)))` |
| `papercut` | a story for children and grown-ups; paper layers full of depth | `D("papercut", 0, **dict(figs=[fig("family-donkey", 46, 44, 26)]))` |
| `popupbook` | once upon a time, but true; the scene stands up out of the book | `D("popupbook", 0, **sc("sheepfield", fig("shepherds", 50, 50, 4)))` |
| `shadowtheatre` | a play of shadows; people only see the outside of the story | `D("shadowtheatre", 0, **dict(figs=[fig("moses-lead", 50, 44, 16)]))` |
| `woodcut` | like a page of Luther's Bible, 500 years ago | `D("woodcut", 0, **sc("tyre", fig("scribe", 50, 74, 5)))` |
| `goldleaf` | an icon: gold leaf, holy and very old | `D("goldleaf", 0, lx=0.5, ly=0.72, **dict(figs=[fig("mary-baby", 50, 84, 0)]))` |
| `pixelsort` | memory falls apart in long threads; the past runs into the present | `D("pixelsort", 0, go=0.9, b=sc("war", fig("cain-alone", 50, 60, 5)), **sc("babylon", fig("king-babylon", 50, 78, 5)))` |
| `tileflip` | the tables turn; tile by tile the truth comes up | `D("tileflip", 0, go=0.8, lx=0.5, ly=0.5, b=sc("beach", fig("peter-kneel", 50, 64, 5)), **sc("courtyard", fig("peter-deny", 50, 76, 5)))` |
| `cubeturn` | another side of the same thing; the scene turns like a cube | `D("cubeturn", 0, go=0.9, b=sc("desert-road", fig("moses-lead", 50, 46, 5)), **sc("nile", fig("pharaoh-point", 50, 74, 5)))` |
| `sliceslide` | opinions clash; the picture is cut into strips and put together new | `D("sliceslide", 0, go=0.8, b=sc("tomb", fig("mothers-cry", 50, 44, 5)), **sc("rome-feast", fig("roman-party", 50, 48, 5)))` |
| `zoomthrough` | into his head, into the eye of the needle, into the story | `D("zoomthrough", 0, go=1.0, lx=0.5, ly=0.76, b=sc("garden", fig("eve-stand", 40, 70, 5)), **sc("street", fig("viewer", 50, 84, 5)))` |
| `mirrorworld` | two hearts in one breast (Romans 7); his good and his dark side | `D("mirrorworld", 0, **sc("upper-room", fig("judas-bag", 27, 82, 2)))` |
| `upsidedown` | these men turned the world upside down (Acts 17:6); the last will be first | `D("upsidedown", 0, go=0.8, **sc("rome-sun", fig("roman-party", 50, 46, 5)))` |
| `bokehfade` | a soft goodbye; one picture dissolves in light spots, the next is born | `D("bokehfade", 0, go=0.9, b=sc("garden", fig("jesus-hug", 50, 72, 5)), **sc("bedroom", fig("viewer-sad", 50, 60, 5)))` |
| `vhs` | found on an old video tape; the nineties, a child remembers | `D("vhs", 0, **sc("street", fig("viewer-doubt", 50, 80, 5)))` |
| `nightvision` | secretly at night: spies in Jericho, thirty men look for him | `D("nightvision", 0, **sc("babylon", fig("soldiers-march", 50, 40, 5)))` |
| `thermal` | where is there still life? what burns in him that nobody sees? | `D("thermal", 0, lx=0.5, ly=0.5, **sc("courtyard", fig("viewer-doubt", 50, 86, 0)))` |
| `blueprint` | there was a plan from the beginning: the ark, the temple, salvation | `D("blueprint", 0, **dict(figs=[fig("ark", 50, 50, 26)]))` |
| `chalkboard` | let us explain it simply; a teacher draws it on the board | `D("chalkboard", 0, t="GRACE", fs=220, ty=360, tx=560, **dict(figs=[fig("host-explain", 66, 78, 4)]))` |
| `contourmap` | where exactly did it happen? the route over mountains and valleys | `D("contourmap", 0)` |
| `embroidery` | Joseph's coat; God weaves a life together, thread by thread (Psalm 139:13) | `D("embroidery", 0, **sc("wheat", fig("shepherds", 50, 60, 5)))` |
| `scrollopen` | it is written; the old scroll opens and the picture comes alive | `D("scrollopen", 0, **sc("temple", fig("prophet", 50, 76, 5)))` |
| `bookopen` | we open the book: left the promise, right the fulfilment | `D("bookopen", 0, t="BIBLE", fs=300, ty=540, b=sc("stable", fig("mary-baby", 50, 76, 5)), **sc("sheepfield", fig("prophet", 50, 76, 5)))` |
| `cardflip` | the other side of the coin; the last card is turned over | `D("cardflip", 0, go=0.8, b=sc("golgotha", fig("cross", 50, 66, 5)), **sc("garden", fig("eve-stand", 50, 76, 5)))` |
| `deepfall` | deeper and deeper into the memory; one picture hides the next | `D("deepfall", 0, b=sc("courtyard", fig("peter-deny", 50, 76, 5)), **sc("beach", fig("peter", 50, 76, 5)))` |
| `flutedglass` | he sees it only unclearly, as through a glass (1 Corinthians 13:12), then face to face | `D("flutedglass", 0, go=0.9, **sc("bedroom", fig("jesus-hug", 50, 82, 0)))` |
| `wipefog` | now I see! (John 9:25); a hand wipes the fog away | `D("wipefog", 0, **sc("beach", fig("jesus-hug", 50, 76, 5)))` |
| `paintmelt` | the beautiful picture was only paint; the facade melts away | `D("paintmelt", 0, go=0.5, b=sc("war", fig("cain-alone", 50, 60, 5)), **sc("persia", fig("king-tyre", 50, 78, 5)))` |
| `hexreveal` | new facts, new light; field after field the picture updates | `D("hexreveal", 0, go=0.8, lx=0.5, ly=0.5, b=sc("heaven", fig("jesus-hug", 50, 74, 5)), **sc("babylon", fig("king-babylon", 50, 74, 5)))` |
| `eyereflect` | what does he see? the scene is mirrored in an eye | `D("eyereflect", 0, c="#5a8fd0", b=sc("golgotha", fig("jesus-cross", 50, 88, 5)))` |
| `heartbeat` | fear, love, the last seconds; we hear and see the heart | `D("heartbeat", 0, lx=0.5, ly=0.62, **sc("courtyard", fig("peter-deny", 50, 86, 0)))` |
| `sonarping` | searching: the shepherd looks for the one lost sheep; a signal answers | `D("sonarping", 0, lx=0.68, ly=0.28, **sc("field", fig("sheep", 68, 26, 16)))` |

## Pictures (two moments of each)
![Cinema kit 1](kit/cinema_1.jpg)
![Cinema kit 2](kit/cinema_2.jpg)
![Cinema kit 3](kit/cinema_3.jpg)
![Cinema kit 4](kit/cinema_4.jpg)
![Cinema kit 5](kit/cinema_5.jpg)
![Cinema kit 6](kit/cinema_6.jpg)
![Cinema kit 7](kit/cinema_7.jpg)
![Cinema kit 8](kit/cinema_8.jpg)

## Pictures of the 200 newer ones
![Cinema kit, newer 1](kit/cinema2_1.jpg)
![Cinema kit, newer 2](kit/cinema2_2.jpg)
![Cinema kit, newer 3](kit/cinema2_3.jpg)
![Cinema kit, newer 4](kit/cinema2_4.jpg)
![Cinema kit, newer 5](kit/cinema2_5.jpg)
![Cinema kit, newer 6](kit/cinema2_6.jpg)
![Cinema kit, newer 7](kit/cinema2_7.jpg)
![Cinema kit, newer 8](kit/cinema2_8.jpg)
![Cinema kit, newer 9](kit/cinema2_9.jpg)
![Cinema kit, newer 10](kit/cinema2_10.jpg)
![Cinema kit, newer 11](kit/cinema2_11.jpg)
![Cinema kit, newer 12](kit/cinema2_12.jpg)
![Cinema kit, newer 13](kit/cinema2_13.jpg)
![Cinema kit, newer 14](kit/cinema2_14.jpg)
![Cinema kit, newer 15](kit/cinema2_15.jpg)
