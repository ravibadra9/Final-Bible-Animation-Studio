# THE CINEMA KIT: 100 devices with real motion (LOCKED by the owner, 2026-12-24)

Owner: "the visual style is nothing special, I want a real feel: rain, thunderstorm, fire ... 100 more devices, top notch, next level editor style."

Drawn by the graphics card (code: `engine/src/flat/CineGL.ts`, `Cine.tsx`): real rain, fire, smoke, water and light, and **the light falls on our people**. See them all: `projects/cinema-kit/` (`reel100.py`, `sheet.py`, `reel_sound.py`).

## Rules
1. **This is the leading look of every new film.** At least half of the sentences use a cinema device (gate in `scripts/analyse_script.py`). Our trademarks (`window`, `truth`, `step`) stay.
2. The meaning of the sentence chooses the device, never the effect. Rain = sorrow, not decoration.
3. Every device at most twice in a film, at least 12 sentences apart. Change the group: never three fires or three waters in a row.
4. A cinema device fills the whole picture: put it alone in a shot: `S("5", "#000000", [], [], [], [D(...)], cam=dict(z=[1, 1]))`. People go INSIDE it (`**sc("street", fig(...))`), then they get the light.
5. Dark and bright shots change. After two dark ones a bright one.
6. Its sound: `amb_rain`, `amb_storm`, `amb_sea`, `amb_fire`, `amb_wind`, `amb_deep`, `amb_quake`, `amb_stone` ... (`library/sfx`, made by us), hits with `@word`.
7. Render on the NVIDIA card (`scripts/render_gpu.py`). `sheet.py` and `cinecheck.tsx` test the devices.

## The fields
`bg`/`figs` = place and people (from `sc()`), `b` = the second scene behind it (`b=sc(...)`), `t` = big word (`fs` size, `tx`, `ty` place in pixels), `go` = when it happens (a word time works: `go="5:fell"`), `lx`, `ly` = where the light is (0 to 1, y goes up), `air=1` on a figure = no shadow on the ground.

## Sky and weather (14)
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

## Fire (17)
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

## Water (15)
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

## Light and heaven (17)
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

## Earth and life (16)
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

## Camera, glass, film and cloth (editor looks) (21)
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

## Pictures (two moments of each)
![Cinema kit 1](kit/cinema_1.jpg)
![Cinema kit 2](kit/cinema_2.jpg)
![Cinema kit 3](kit/cinema_3.jpg)
![Cinema kit 4](kit/cinema_4.jpg)
![Cinema kit 5](kit/cinema_5.jpg)
![Cinema kit 6](kit/cinema_6.jpg)
![Cinema kit 7](kit/cinema_7.jpg)
![Cinema kit 8](kit/cinema_8.jpg)
