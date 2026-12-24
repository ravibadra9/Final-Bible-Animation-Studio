# OUR DEVICES, LOCKED (owner, 2026-12-23)

**Since 2026-12-24 the leading look is the CINEMA KIT (300 real-motion devices): `docs/CINEMA_KIT.md`. This page is the support.**

98 devices + 43 old ones (`docs/OLD_DEVICES.md`) + verse page + figure shot. The meaning list is `scripts/device_brain.py`; the analyser suggests from it, the gate accepts only names from it.
See them move: `projects/signature-kit/reel50.py` + `reel.sh reel50`. Code: `Kit4.tsx` (trademark), `Kit5.tsx`, `Kit6.tsx` (our 50), `Kit.tsx` to `Kit3.tsx` (excitement kit).

## How variety works (locked)
1. `window` and `truth` come in EVERY film. `step` once. Nothing else is a must.
2. Every other device at most twice in a film, at least 12 sentences apart.
3. Different devices for at least 70 % of the sentences (up to 45; owner, 2026-12-24, was half). At least 40 % of the devices are our own.
4. A device is chosen for the MEANING of the sentence, never because it looks nice.
5. In a device `s` is the size and `k` is the name: never use `k` as a parameter for something else (it broke the footprints once).


## Trademark devices (12)
| Device | Use it when the sentence ... |
|---|---|
| `window` | opens the big question, gives a clue, or gives the final answer. Fixed in every film |
| `truth` | says how sure we are: Bible says, Christians believe, we don't know. Fixed in every film |
| `step` | invites the viewer into the scene. Fixed: once per film |
| `shadow` | has Satan, a lie or a temptation in it |
| `bloom` | a truth is found and everything looks different |
| `geode` | explains a Hebrew, Greek or Latin word |
| `lamp` | looks for somebody or something in the dark |
| `stitch` | links the Old and the New Testament |
| `scroll` | the same thing happened again and again |
| `depth` | asks a deeper why |
| `context` | needs who speaks, to whom, when |
| `candle` | runs small through the whole film |

## Our 50
| Device | Use it when the sentence ... | Example call |
|---|---|---|
| `magnify` | corrects what everybody thinks, or finds one small word | `P_, a="ISRAEL WAS SAFE", b="NOT", go=1.1, fs=190, tx=60` |
| `maze` | somebody is lost or looks for the way | `S_, go=.3, dur=1.8, t="HOME"` |
| `keyhole` | shows something private or secret | `V, go=1.5, **sc("garden", f(HID, 50, 58))` |
| `puzzle` | several facts make one picture | `T_, times=[.1, .55, 1.0, 1.6], **sc("golgotha", f("ch-jesus-cross-01", 50, 88))` |
| `compass` | is about direction, what comes first, or running the wrong way | `G, labels=["GOD", "FAME", "ME", "MONEY"], to=0, go=1.2` |
| `steps` | somebody walks, follows, leaves | `"wheat", go=.1, dur=1.7, t="EXODUS"` |
| `well` | something good comes out of the deep | `S_, t="GRACE", go=.4` |
| `peel` | the first reason is not the real reason | `R_, a="GOOD LUCK", b="GOD'S PLAN", go=.9` |
| `sundial` | the hour has come, a day passes | `T_, t="THE HOUR", go=.1, dur=2.1` |
| `hourglass` | time runs out, days are counted | `V, t="3 DAYS", dur=2.4, x=700` |
| `rip` | days or years go by one after another | `S_, items=[dict(t="YEAR 1", at=0), dict(t="YEAR 40", at=.9), dict(t="TODAY", at=1.8)]` |
| `rings` | generations, layers of history | `G, x=700, items=[dict(t="ABRAHAM", at=.3), dict(t="MOSES", at=.9), dict(t="JESUS", at=1.5)]` |
| `rewind` | goes back in time to the cause | `"#000000", scenes=[dict(sc("street", f(VI, 50, 80)), at=0), dict(sc("golgotha", f("ch-jesus-cross-01", 50, 88)), at=.9), dict(sc("garden", f(HID, 50, ` |
| `arrowshot` | a prophecy hits its goal after many years | `"sheepfield", a="ISAIAH", b="JESUS", n=700, go=.7` |
| `tug` | two forces pull at one person | `T_, a="FAITH", b="FEAR", keys=[[.4, .55], [1.5, -.75]]` |
| `fork` | a choice between two ways | `G, a="LIFE", b="DEATH", pick="a", go=1.1, you=a(VI)` |
| `domino` | one thing leads to the next | `V, items=["A LOOK", "A LIE", "A BITE", "SHAME", "EXILE"], go=.5` |
| `chain` | somebody is set free | `N_, a="DEBT", b="FREE", go=1.1` |
| `wall2` | something strong falls and shows what is behind it | `"#000000", t="JERICHO", go=1.0, **sc("babylon", f("ch-soldiers-march-01", 50, 34))` |
| `mask` | somebody is not what he seems, or shows another face | `R_, a='"I\'m your friend"', b="THE LIAR", go=1.1` |
| `chess` | the enemy thought he won and lost | `V, t="CHECKMATE", go=1.2` |
| `shield` | protection against attack | `R_, t="FAITH"` |
| `echo` | one word that keeps sounding | `S_, t="HOLY"` |
| `knock` | God or a question knocks at the door | `T_, t="KNOCK", times=[.5, .9, 1.3]` |
| `redacted` | a secret that is opened word by word | `B_, t="THE PLAN", lines=[dict(a="The enemy", h="LOST", b="already.", at=.6), dict(a="The price is", h="PAID", b="in full.", at=1.1), dict(a="The guest` |
| `xray` | what is really inside a person | `S_, a=sc("street", f(VI, 50, 84)), b=dict(figs=[f(SAD, 50, 70)]), go=.6` |
| `evidence` | proofs are laid out | `B_, items=[dict(t="the bite", img=a("pr-fruit-hand-01"), at=.1), dict(t="the scroll", img=a("pr-bible-open-01"), at=.7), dict(t="the cross", img=a("pr` |
| `plumb` | God measures and something is crooked | `"babylon", a="ISRAEL", go=1.1` |
| `ledger` | debts and guilt, forgiven or counted | `R_, items=[dict(t="every lie"), dict(t="every hate"), dict(t="the thing I hide")], paid=1.5` |
| `flap` | a name, a word or a number changes | `N_, words=[dict(t="SAUL", at=0), dict(t="PAUL", at=1.3)], n=6` |
| `ladder` | heaven and earth meet | `"#5b7fd0", a="EARTH", b="HEAVEN", go=1.0` |
| `veil` | the way to God opens | `"#000000", go=.8, **sc("heaven-gate", f("pr-hands-light-01", 50, 56, -6))` |
| `seal` | a letter, a decree, words that are opened | `V, t="IT IS\nFINISHED", go=.8, fs=170` |
| `tablet` | commandments, words that stay | `"desert-road", lines=[dict(t="NO OTHER", at=.2), dict(t="GODS", at=.6), dict(t="HONOUR", at=1.0), dict(t="YOUR", at=1.4), dict(t="PARENTS", at=1.7)]` |
| `dove` | peace, the Spirit, good news | `S_, t="PEACE"` |
| `rainbow` | God promises something | `"#7cc0ea", t="A PROMISE", go=.1` |
| `crown` | shame becomes glory | `"#5a2140", a="MOCKED", b="KING", go=1.1` |
| `multiply` | little becomes much, big numbers | `G, n=5000, **{"from": 5}, t="people ate", go=.6` |
| `constel` | a sign in the stars, written in advance | `N_, shape="cross", t="WRITTEN IN ADVANCE", go=.4, fs=110` |
| `fireword` | God's name, holy fire | `N_, t="I AM"` |
| `sea` | a way where there was no way | `"#e6c98c", t="A WAY", go=.5` |
| `seed` | something small grows | `"#8fd0f0", items=[dict(t="A SEED", at=.1), dict(t="A PLANT", at=1.0), dict(t="A TREE", at=2.0)], go=.1, dur=2.3` |
| `storm` | trouble comes, or it becomes calm | `N_, a="STORM", b="BE STILL", go=1.4` |
| `heart` | asks what is in the heart | `"#f3bcae", t="PRIDE", go=.8` |
| `mirror` | somebody has to see himself | `V, a=a(SAD), b=a("ch-king-tyre-01"), t="GOD SEES", go=.8, fs=110` |
| `phone` | a short talk, told as if it were today | `T_, x=960, t="JONAH", msgs=[dict(t="Go to Nineveh.", at=.2), dict(t="No.", me=1, at=.9), dict(t="Nice boat you have there.", at=1.6)]` |
| `burden` | guilt or fear is carried and dropped | `"desert-road", img=a(SAD), items=[dict(t="GUILT", at=.1), dict(t="SHAME", at=.5), dict(t="FEAR", at=.9)], drop=1.8, t="LET GO"` |
| `mend` | something broken is made beautiful | `S_, a="BROKEN", b="BEAUTIFUL", go=.7` |
| `spread` | a message spreads from one to many | `N_, t="ALL NATIONS", go=.2` |
| `letter` | a personal message | `R_, lines=[dict(t="Dear friend,"), dict(t="come home."), dict(t="Dad", c="#c8202a")], go=.5` |

## Excitement Kit devices
| Device | Use it when the sentence ... |
|---|---|
| `medal` | small round pictures, where are we |
| `desk` | a case is looked at like a file on a desk |
| `cinema` | we watch it like a film |
| `lids` | we open our eyes |
| `wipe` | one world pushes the other away |
| `ring` | one thing must be marked |
| `journey` | several stops, the camera flies |
| `boxes` | things are ticked off |
| `crowd` | a mass of people |
| `note` | a short written note |
| `pile` | examples, one after another |
| `pen` | something is written down |
| `scale` | two sides are weighed |
| `three` | exactly three things |
| `heads` | people cheer or watch |
| `laser` | before a big moment |
| `slices` | several worlds at once |
| `swap` | same person, other places |
| `tv` | shown on a screen |
| `web` | who belongs to whom |
| `armies` | two armies |
| `wall` | many scenes at once |
| `meter` | a feeling grows |
| `timeline` | where are we in the story |
| `lock` | something closed opens |
| `tangle` | a knot, a hard problem |
| `ruler` | how far |
| `chips` | several answers are possible |
| `venn` | two things belong together or not |
| `file` | facts about one person |
| `portal` | a second world opens |
| `rain` | words fall, a secret |
| `arrows` | all are against one |
| `curtain` | the stage opens, years later |
| `board` | the whole map of the film |
| `reveal` | a dark figure is shown |

## Base
| Device | Use it when the sentence ... |
|---|---|
| `verse` | a Bible verse, word by word, own colour and picture |
| `figure` | a person in a place with one strong text look (stack, giant, hollow, banner, slam, neon, hand, dict, sign) |

![Our 50, page 1](kit/our50_1.jpg)
![Our 50, page 2](kit/our50_2.jpg)
![Our 50, page 3](kit/our50_3.jpg)

## The old collection (43 devices, all 318 entries)
Own page: `docs/OLD_DEVICES.md`.
