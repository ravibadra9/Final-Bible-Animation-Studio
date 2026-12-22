# Device catalogue — Ref 1 watched minute by minute (32 min, 1 frame per second, 2026-12-03)

Source strips: `reference/analysis_Ref1/minutes/min_00.jpg … min_32.jpg`. "How often" is counted from the strips
(roughly; per 30 minutes). Status: ✅ engine has it · 🆕 built in this pass · ⏳ later.

## A. Shots and camera
| # | Device | Seen at | How often | Status |
|---|---|---|---|---|
| A1 | **One painting, many shots**: cut between the wide view and tight crops of the same illustration (crop on a face, on the serpent, on a hand) | 2:12, 2:55, 13:44, 16:26, 17:37 … | every scene set; 3–8 crops per painting | 🆕 `camera.frame` |
| A2 | Slow push / pull / pan on every shot, never fully still | everywhere | ~100 % | ✅ |
| A3 | Very wide panorama with a slow sideways pan | 18:24, 23:40 | 4–6 | ✅ pan_lr |
| A4 | Over-the-shoulder: big blurred person or hand in the foreground | 8:23, 15:24, 16:01 | ~15 | ✅ fg layer |
| A5 | Crowd seen from behind in the foreground looking at the subject | 16:06, 17:11, 18:17 | ~10 | ✅ fg layer |
| A6 | Big foreground branch / object framing the shot | 13:44, 14:41, 20:24 | ~15 | ✅ fg layer |
| A7 | Extreme close-up of a face or object (hand + nail, apple) | 23:27, 27:22, 30:47 | ~10 | ✅ shot close + frame |

## B. Text
| # | Device | Seen at | How often | Status |
|---|---|---|---|---|
| B1 | Orange keyword, outline + 3D, on dark box | everywhere | 4–6 per minute | ✅ |
| B2 | **Small line above or below the big word** ("Sprouted / ALMONDS", "TREES / perspective") | 0:03, 12:09, 28:51, 31:06 | ~60 | 🆕 `above`, `sub` |
| B3 | **Word swaps in the same spot** (WARPED→MANGLED→FRUIT, LAMPS→LANTERNS→TORCHES, ARRESTED→COURT→ILLEGAL TRIAL) | 2:07, 21:27, 23:32 | ~25 | 🆕 auto replace |
| B4 | **Title builds word by word with the voice** ("CAUGHT in a" → "CURSE") | 9:24, 21:59 | ~20 | 🆕 `build` |
| B5 | Subtitle line swaps under a fixed title ("WALKED / 3 days" → "/ to his DEATH") | 7:00, 9:49 | ~15 | 🆕 via B3 on `stack` |
| B6 | Stack grows to 2–3 lines ("CHERUBIM / Protecting Humans / from SIN") | 4:42, 17:04 | ~25 | ✅ stack |
| B7 | **Red keyword for negative words** (WITHERED, BLOOD, DOUBTS, LIFELESS, CURSE) | 16:19, 20:03, 24:17, 27:06 | ~20 | 🆕 `tone: red` |
| B8 | Question keywords ("WHY?", "TANTRUM?", "COURAGE?") | 9:05, 16:24, 16:27 | ~10 | ✅ |
| B9 | Two words placed left and right of the subject ("MAN" ← → "WOOD") | 24:47 | ~5 | ✅ x/y |
| B10 | **Word shatters into pieces**, replaced by its opposite (CURSE → HEALING) | 27:08 | ~3 | 🆕 `exit: shatter` |
| B11 | Small place title ("NEW YORK", "GARDEN OF EDEN", "LUZ") | 1:03, 1:39, 13:52 | ~15 | ✅ keyword small / label |
| B12 | Name label above a person; **big name intro + trait tag** ("TIM" + "Super Smart Bible Nerd") | 0:59, 5:04, 5:11 | ~40 | 🆕 `trait` |
| B13 | **Label renames itself** (LUZ→BETHEL, JACOB→ISRAEL) | 14:00–14:09 | ~4 | 🆕 via B3 on `label` |
| B14 | "YOU" tag on a generic person (addresses the viewer) | 3:31, 22:22 | ~8 | ✅ label |
| B15 | Verse card beside/over the scene, **yellow highlight sweeping as spoken** | 3:51, 8:54, 10:04, 20:39 | ~15 | ✅ (sweep 🆕) |
| B16 | **Dictionary card on the grid**: 'WORD' + Hebrew + numbered meanings, presenter on the left | 8:00, 9:27, 13:55, 20:20, 25:17 | ~6 | 🆕 `dict` |
| B17 | Two similar words stacked for comparison ('SHAQED' / 'SHOQED') | 13:06 | ~2 | ✅ stack |
| B18 | Speech bubbles: dialogue alternating, **text typing in**; big bubble from the screen edge; **many small bubbles over a crowd** ("CRUCIFY HIM") | 2:17, 8:09, 17:00, 23:44 | ~30 | 🆕 typing, `edge`, crowd |
| B19 | Emote icons over a head (red "!" shock, "?", "…") | 10:53 | ~5 | 🆕 `emote` |
| B20 | Ellipsis / suspense words ("AGONY…", "COULD BE HIM…") | 20:10, 19:28 | ~6 | ✅ |
| B21 | **Title turns into a verse card** in the same spot | 20:53 | ~3 | 🆕 via B3 |

## C. Elements and motion
| # | Device | Seen at | How often | Status |
|---|---|---|---|---|
| C1 | Characters slide in from the edge, props rise / pop | everywhere | ~80 | ✅ |
| C2 | **Presenter interrupt**: last shot freezes, blurs and greys; the presenter steps in front | 3:23, 7:13, 8:16, 12:00, 14:17, 16:56, 21:13, 22:07, 25:06 | ~20 | 🆕 `freeze_prev` |
| C3 | **Recap tiles**: earlier shots as small pictures, labels popping one by one | 3:37, 18:44, 19:07, 25:35 | ~6 | 🆕 `tiles` |
| C4 | **Ghost overlay**: huge faint God symbol in the sky, translucent glowing angel, see-through memory figure | 7:24, 8:28, 11:13 | ~10 | 🆕 `alpha`, `ghost` |
| C5 | God's crown symbol peeking in from a frame edge / rising behind | 13:08, 14:10, 14:53, 11:52 | ~8 | ✅ layer + rise |
| C6 | **Glowing aura** around a holy figure; warm halo behind a character | 22:22, 28:54, 29:15 | ~8 | 🆕 `aura`, `fx-halo` |
| C7 | Object swap in place (lamb → ram, apple → rotten apple) | 8:33, 30:59 | ~6 | ✅ exit + enter |
| C8 | Branches growing over an image (draw-on growth) | 26:32 | ~3 | 🆕 enter `grow` |
| C9 | Silhouette / shadow in the foreground; shadow sweeping across a face | 3:19, 23:30 | ~5 | 🆕 `silhouette` |
| C10 | Joke props (hot dog) | 1:06 | ~3 | ✅ |
| C11 | Hand reaching for an object | 30:47 | ~3 | ✅ slide |
| C12 | Map / roadmap: numbered round medallions, a route line drawing, a boat or icon travelling along it | 0:11, 11:23 | intro + chapters | 🆕 route icon |
| C13 | Ground opening under a crowd, fire and light coming down | 11:37, 11:42 | ~3 | ⏳ |
| C14 | Many small labels on an object ("LIGHTS" over the earth) | 22:13 | ~3 | ✅ labels |

## D. Light, colour and effects
| # | Device | Seen at | How often | Status |
|---|---|---|---|---|
| D1 | **Orange-red colour wash** over a scene for temptation, anger, hell | 2:38, 3:19, 28:26 | ~10 | 🆕 grade `fire` |
| D2 | Glowing radial background with a symbol in the centre (apple, Jesus) | 2:30, 3:15, 15:45 | ~10 | ✅ builtin glory |
| D3 | **Spotlight cone** from above in the dark; light rays | 21:21, 23:55 | ~5 | 🆕 `fx-spotlight`, `fx-rays` |
| D4 | **Fiery glowing portal** | 29:18, 30:29 | ~4 | 🆕 `fx-portal` |
| D5 | Sepia / grey world for despair; dark circular spotlight around a character | 27:50, 29:11 | ~5 | 🆕 grade `sepia`, `vignette_spot` |
| D6 | Night with moon, red sky at the cross, dark grade | many | ~25 % of shots | ✅ |
| D7 | Bars breaking with a white flash | 29:06 | ~2 | 🆕 transition `flash` |

## E. Transitions and structure
| # | Device | Seen at | How often | Status |
|---|---|---|---|---|
| E1 | Hard cuts (~90 %) | everywhere | — | ✅ |
| E2 | **Opening through a keyhole** in a dark wall; **circular porthole frame** for flashbacks | 0:00, 0:07, 1:17 | ~6 | 🆕 `mask: circle`, transition `iris` |
| E3 | **Iris close** (dark circle closing in) | 27:47 | ~3 | 🆕 `iris_out` |
| E4 | **"Travel" transition**: character spins and shrinks into the centre of speed-lines; **time jump** clock spinning on speed-lines | 10:48, 11:20, 14:40, 29:43 | ~6 | 🆕 builtin `speedlines`, motion `spin_away`, `spin` |
| E5 | Rapid preview montage, 1.5 s per stop | 0:27–0:50, 24:28 | 2–3 | ✅ short scenes |
| E6 | **Chapter name faint at the top centre all chapter; chapter medallion top-left** | 2:00+, 4:57, 10:51 | always | 🆕 HUD |
| E7 | Split screen with a divider and a curved arrow between halves | 26:10, 28:28 | ~4 | 🆕 `clip` + arrow |
| E8 | Recurring modern presenter room (sofa, plant) between stories | every 1–2 min | ~30 | ✅ (a background) |
| E9 | End screen: 2 video slots + Subscribe circle over a moving scene, ~15–20 s | 31:50 | 1 | 🆕 builtin `endscreen` |
| E10 | Scene shrinks into a B&W photo on a desk; torn notes (from Ref A) | Ref A 0:09 | ~3 | ⏳ (torn note ✅) |

## Pace inside a shot (from the strips)
A new text or element arrives every **1–3 s**; a painting is held **10–40 s** while 3–8 crops and 3–6 text
changes play over it; the presenter room returns every **1–2 minutes**.

# Ref 2 additions (36 min, minutes 0–8 and 10–15 at 1 fps, the rest at 1 frame / 2 s, 2026-12-03)
Ref 2 repeats almost all of Ref 1's grammar (keyword + sub lines, word swaps, verse cards, presenter, glow, crops).
New or much more frequent:
| # | Device | Seen at | How often | Status |
|---|---|---|---|---|
| F1 | **Stop header**: two round medallions on poles (last stop / next stop) with a dotted route and the boat travelling; the stop number above the next one | 0:26, 5:11, 7:33, 13:19 … every chapter | 13 | 🆕 text `stops` |
| F2 | **Library word study**: book stacks + shelves, original word in white, meaning in orange under it (Rachaph / To Hover, Ruach / Wind, Breath, Spirit) | 2:09, 2:30, 7:05, 11:35, 13:50 … | ~15 | 🆕 `bg-builtin-library` + `sub_tone` |
| F3 | **Full-screen Bible page verse** (no card): underlined reference, text below on the grey printed page | 1:40, 3:24, 4:00, 7:23 … | ~20 | 🆕 verse `plain` |
| F4 | **Strike-through correction**: word crossed out in red, the right word appears under it (Crystal Sea → Crystal River; Frozen / Hardened → It's Still Flowing Water) | 35:00, 35:54 | ~3 | 🆕 exit `strike` |
| F5 | Mixed-case titles ("He Has Been / Sailing / His Rowboat", "Same Water") and **3–4 sub lines** under one title | 0:38, 12:14, 23:00 | ~30 | 🆕 `case: mixed`, multi-line `sub` |
| F6 | **Divider line on the grid** with a label on each side (God's Side / World Side; Waters are divided) | 2:35, 10:45 | ~4 | 🆕 connector `divider` |
| F7 | **Two circle pictures compared** with labels (HEAVEN Water / EARTH Water, PERFECT Calm / CURSED Chaotic) | 4:08, 5:01, 25:16 | ~5 | 🆕 tiles `shape: circle` |
| F8 | Scene shown as a **torn parchment picture on a wooden desk** (memory / storytelling) | 1:47, 23:16, 23:36, 26:48 | ~6 | 🆕 layer `style: parchment`, `bg-builtin-desk` |
| F9 | Red glow behind a monster / evil figure | 32:38 | ~3 | 🆕 fx `color` |
| F10 | Orange-on-black label titles ("Riding a Horse", "Bitter Cup") | 28:38, 32:56 | ~8 | 🆕 label `tone: orange` |
| F11 | Pixelated "memory" image, photo stack of past scenes | 4:25, 13:07 | ~2 | ⏳ |

# Ref 4 additions (87-min "full movie" argument compilation, 1 frame / 4 s, 2026-12-03)
Same grammar again; argument-video devices that are new:
| # | Device | Seen at | Status |
|---|---|---|---|
| G1 | **Checklist**: accusations tick in one by one (✓ PETTY ✓ UNJUST ✓ UNFORGIVING) | 0:12, 0:44 | 🆕 `checklist` |
| G2 | **Numbered questions**: 1 · 2 · 3 circles, each question appearing beside its number, a hand pointing | 12:12, 39:48, 47:52 | 🆕 `numbered` |
| G3 | **Counter**: a big number counting up (529,473 DEAD · 12,000 · 24,000) | 21:08, 38:00 | 🆕 `counter` |
| G4 | **Character with stacked traits** (Richard: divorced / middle aged / discord moderator / atheist) | 39:28, 46:00 | 🆕 label `traits[]` |
| G5 | **Red slash over an object** (crown, skull) | 36:32, 37:48 | 🆕 layer `cross: true` |
| G6 | Rank banner ("RANK #2"), topic medallions (GENOCIDE / SLAVERY / WOMEN) | 33:56, 0:32 | ✅ keyword + circle tiles |
| G7 | Three-panel split 1 | 2 | 3 | 20:52 | ✅ `clip` |
| G8 | Verse on a computer screen / monitor frame | 23:08 | ✅ photo layer |
| G9 | Channel logo sting between episodes; mid-video subscribe pop | 32:24, 44:48 | ⏳ own logo sting |
| G10 | Red dotted path from YOU to a goal ("FREEDOM") | 27:36 | ✅ route connector |

# Ref 5 = Ref 2 at 60 fps — motion study (2026-12-03)
Optical flow per region over 0.2 s (1280 px): sea band 70–80 % of pixels moving, 5–20 px/s in alternating directions
with vertical bob; sky clouds ~12 px/s sideways (~1 % width/s); walker +44 px/s (~3.4 % width/s); river ripples.
| # | Device | Status |
|---|---|---|
| H1 | Layered scrolling + bobbing waves, front layer over the hull | 🆕 `fx-builtin-waves_back/front` |
| H2 | Boat bob + rock (calm / storm) | 🆕 motion `boat`, `boat_storm` |
| H3 | Drifting clouds | 🆕 `fx-builtin-clouds`, motion `cloud` |
| H4 | Rain, lightning | 🆕 `fx-builtin-rain`, `fx-builtin-lightning` |
| H5 | Ripple rings on water | 🆕 `fx-builtin-ripples` |
| H6 | Walking across with step bounce | 🆕 motion `walk_r` / `walk_l` |


# New refs V1–V9 — true frame-by-frame study (8 videos, ~1 M frames, 2026-12-03)
Full study, numbers and opening recipes: `reference/NEW_REFS_FRAME_STUDY.md`. Planner: use every ✅ device; ⏳ = engine to-do.
Status: ✅ engine has it (plan field) · ⏳ to build in the engine.

| # | Device (frame-exact) | Seen | Plan field / status |
|---|---|---|---|
| I1 | **Motion blur on every fast move** — entrances, whips, slams are blurred for 2–4 frames, then sharp | all | ⏳ engine: blur along motion when speed > ~2 % frame/frame |
| I2 | **Defocus transition**: whole shot blurs out over ~12–15 f → hard cut → new shot blurs in over ~10 f | V8 (many), V1, V7 | ⏳ `transition_in: defocus` |
| I3 | **Rack focus inside a shot**: blurred labels/background sharpen (or blur) while the camera drifts — keeps a long hold alive | V8 split-screen 20 s, V1, V7 | ✅ `focus {bg_blur, bg_grey}` (blur→sharp direction ⏳) |
| I4 | **Slide-down push transition**: new scene slides over the old one in ~6 f with blur | V8 0:04 | ⏳ `transition_in: slide_down` (layer slides ✅) |
| I5 | **Whip zoom into a card/object used as a cut** (~6 f, blur) and whip zoom-out | V8, V5 whale | ✅ `whip` (blur ⏳) |
| I6 | **Big word slam**: huge orange text with radial zoom blur in 2 f, background darkens + blurs behind | V8 "AT THE SAME TIME" | ✅ `big_word` + `focus` (zoom blur ⏳) |
| I7 | **Giant title scale-down from oversize** in 2 f, small word above ("KING / SOLOMON") | V1 0:00.2 | ✅ `chapter_title` (oversize start ⏳) |
| I8 | **Title behind the character** (depth layering: text sits behind the figure) | V7 "JACOB" | ⏳ `text.layer: behind` |
| I9 | **Word-by-word tagline** ("MOST SUCCESSFUL TO EVER LIVE", "CHANGE HUMANITY FOREVER") and **typewriter letters** ("POLITICS") | V1, V9, V7 | ⏳ `text.reveal: word / letter` |
| I10 | **Count-up digits** 6 → 60 → 600 + small subline "YEAR OLD MAN" | V9 0:01 | ✅ `counter` |
| I11 | **Two-line lower title**: big orange line + small white subline ("BECOME ATHEISTS / Turning away from God!") | V8 0:07 | ✅ `stack` |
| I12 | **Black caption bar** at the bottom with orange text | V8 | ⏳ text style `caption_bar` |
| I13 | **Tilted black tag** flies in from off-screen, ~5° tilt, blur, 7 f ease-out | V1 "Judah" | ✅ `label` (tilt ⏳) |
| I14 | **Word cloud of tags** around a character (FALSELY TRIED, BEATEN, MOCKED…), one per spoken word | V8 13:24 | ✅ several `label` on word cues |
| I15 | **List build**: icon + black label pairs pop ~2 s apart (MORE WEALTH / WIVES / POWER) | V1 0:05 | ✅ `checklist` / props + label |
| I16 | **#1–#4 black tiles** pop 0.2 s apart from the edges | V8 0:04 | ✅ `tiles` / `numbered` |
| I17 | **Rise from the bottom with blur, 4–5 f** — the main entrance for presenter, picture cards, crosses, props | all | ✅ `enter: rise` (blur ⏳) |
| I18 | **Pose change = 4 f ghost dissolve** (both poses visible for a moment) | V8, V5 | ✅ pose swap with `enter: ghost`/`fade` |
| I19 | **Presenter peeks in** from the top / side edge, giant head | V8 0:12 | ✅ `enter: peek` |
| I20 | **Speech bubble fades in** next to a figure | V8, V6 | ✅ `bubble` |
| I21 | **Curved arrow draws itself** from one figure to another (David → Solomon) + small name label | V1 0:14 | ✅ `arrow` + `draw` |
| I22 | **Black name tag on the chest** of each character (SAUL, SAMUEL) | V6 | ✅ `label` |
| I23 | **Split-screen comparison** (Moral Evil / Natural Evil; Pagan fear / Holy fear) held 15–20 s with rack focus and drift | V8, V5 | ✅ `clip` split + `focus` |
| I24 | **Slanted panels**: 3 diagonal strips with circled 1 2 3; START / END panels wipe sideways | V9 0:14 | ⏳ `clip` slanted (`clip_skew`) |
| I25 | **Graph-paper board** with framed picture cards and verse cards (PROVERBS 9:10) | V5, V7 | ✅ `bg-builtin-grid` + `card` + `verse_card` |
| I26 | **Roadmap of arcs** (yellow cards, map pins, blue connectors), camera travels along it | V7 0:00 | ✅ `roadmap` |
| I27 | **Frame-in-frame**: crowd from behind watching a framed picture, ray-burst background, title above | V7 0:09 | ✅ fg layer + `bg-builtin-speedlines` (+ frame card) |
| I28 | **White flash 3–8 f → white silhouette → colour/line fills in** ("power reveal") | V7 1:29, 23:20 | ✅ `flash` + `silhouette` (fill-in ⏳) |
| I29 | **Dip to black** at chapter ends / mood drops | V5, V7 | ⏳ `transition_in: dip_black` |
| I30 | **Blurred foreground layer** (palm leaves, crowd heads) drifting faster than the scene (parallax) | V5, V7 | ✅ fg layer |
| I31 | **Cinematic letterbox + slow cold open** (15 s candle + floating light dots, then dissolve) for serious story videos | V6 | ⏳ `meta.letterbox` (use rarely; user wants the fast opening) |
| I32 | **Big orange chapter number** in a corner | V5 | ✅ chapter HUD |
| I33 | **Background slowly darkens** under a title / question ("Why does GOD ALLOW suffering?" two-tone) | V8 | ✅ `focus.bg_grey` |


# New refs — FULL inventory (~170 devices, every shot, 2026-12-04)
See `reference/NEW_REFS_FRAME_STUDY.md` §5: E1–E25 motion/transitions, T1–T59 text/graphics, C1–C38 composition, S1–S14 structure. Planner: per chapter use ≥2 E, ≥4 T, ≥3 C and ≥1 S device; ⏳ = engine to-do.


# Ref 10 — "The Entire Bible Drawn and Explained (Every Book)" (Bible Animations, 3:21:56) — LOCKED 2026-12-06
https://www.youtube.com/watch?v=mTPHF1iDUwA · first 3:00 studied from REAL frames (every 1 s, every 0.5 s in 0:00–0:20),
shot list in `reference/study_Ref10/FIRST_3_MIN.md`. Rest of the video NOT studied (owner said enough). vidIQ text
walkthroughs were checked against the frames and were invented → never lock devices from vidIQ text alone.
Status: ✅ plan field exists · ⏳ engine to-do. Engine batch built + checked on stills 2026-12-06 (fields in docs/PLAN_FORMAT.md "Ref 10 devices"). Never copy their bowl-head narrator, animal mascots, logo sting or music —
we use our presenter, our oil-lamp mascot and our own icons.

| # | Device | Seen at | Plan field / status |
|---|---|---|---|
| J1 | **Colour-block shelf**: a row of rounded coloured blocks (one colour per category) on graph paper; camera swoops close and travels along it | 0:00, 0:51–1:04 | ✅ `shelf` text style |
| J2 | **Word-by-word stacked title** in the first 3 s, each word its own size/colour ("THIS / IS THE / ENTIRE / BIBLE") | 0:00–0:02.5 | ✅ `build: true` on `stack` / `keyword` |
| J3 | **Icon on top of each category** (their animals; ours = own icons/lamp) — colour + icon identity per section | 0:03, 2:00 | ✅ props on blocks |
| J4 | **One big word per beat at the bottom while the camera travels** (DRAWN → ANIMATED → EXPLAINED, ~1 s each) | 0:03–0:05.5 | ✅ B3 word swaps + camera pan |
| J5 | **Two words sandwich the subject** (ONE above, VIDEO below) | 0:06–0:08.5 | ✅ two `keyword` with y |
| J6 | **Zoom-through into white** to change section | 0:09, 0:21 | ✅ `whip`/`flash` white |
| J7 | **Number ladder**: stats replace each other in one spot with a cross-dissolve (6 MONTHS → 66 BOOKS → 1,189 CHAPTERS → 31,102 VERSES), ~2.5 s each, last one pushes in | 0:09.5–0:21 | ✅ `swap: "dissolve"` on `number` / `keyword` |
| J8 | **1-second empty beat** (plain grey) before a new section | 0:22 | ✅ empty shot, `pause_after` |
| J9 | **Tilted 3D picture cards** floating on grey, black tag above + small caption on the card | 0:23–0:30 | ✅ layer `tilt3d` + `style: photo` |
| J10 | **Pictures swap inside a fixed card** every 1–2 s (montage in a frame) | 0:24–0:30 | ✅ `poses` (also on bg layers) |
| J11 | **Figure rises in front, background blurs/greys** (depth focus) | 0:31, 1:34, 2:40 | ✅ `enter: rise` + `focus` |
| J12 | **Converging arrows**: white arrows fly in from all sides pointing at the hero ("everything points to Him") | 0:33 | ✅ several `arrow` + `draw` |
| J13 | **Book-stack stage**: open book bridging two big stacks of books | 0:35 | ✅ props (library stage like F2) |
| J14 | **Structure diagram**: title + chapter boxes linked by red arrows (shows a book's shape, e.g. chiasm) | 0:40 | ✅ tiles + arrows (dedicated template ⏳) |
| J15 | **Map card with curved route arrows** from one city to many | 0:44 | ✅ map + route connector |
| J16 | **Long travelling pan along a row** (13 s hold kept alive only by camera travel) | 0:51–1:04 | ✅ pan_lr (≤ 13 s) |
| J17 | **Crowd on a floating disc** (thousands of tiny people) for "every person" | 1:05 | ✅ prop |
| J18 | **Quiet thin question**: small thin white centred text on a blurred background, no figure ("IS THAT GOING TO BE YOU?") | 1:17 | ✅ `quiet` style |
| J19 | **Subscribe ask as a UI mock** (button + poll card) over a blurred scene, ~3 s | 1:20 | ✅ `subscribe` style (our design) |
| J20 | **Quiet section word**: one thin word on a soft gradient before the big chapter card | 1:25 | ✅ `quiet` style (`tone: dark`) |
| J21 | **Count circle**: big number in a ringed circle ("3" themes coming) | 1:27 | ✅ `numbered` / tiles circle |
| J22 | **Theme emblems**: white icon + heavy word (crown GOD HIMSELF · crowd GODS PEOPLE · mountain GODS LAND) rise one by one | 1:30 | ✅ props + `label` (emblem style prompt) |
| J23 | **Fixed overlay + background montage**: emblems stay put while the dimmed picture behind cuts every ~1 s | 1:40–1:48 | ✅ text `hold_scenes` + `focus.bg_grey` |
| J24 | **Theme split-screen with swapping pairs**: 50/50 split, each half re-cuts every ~2 s, emblem at the bottom of each half | 1:49–1:57 | ✅ `clip` split + bg `poses` |
| J25 | **Category card that flips** to show its name; mini map on the card face | 2:00–2:03 | ✅ layer `flip_to` |
| J26 | **Meaning shape**: the word's meaning as geometry (pentagon with 1–5 for PENTA-teuch) pops over the card | 2:04 | ✅ `shape` style |
| J27 | **Zoom into the card face** to make it the next scene | 2:09 | ✅ `whip` into card / camera frame |
| J28 | **Book trail map**: book names + chapter counts linked by a dashed path; camera follows the path | 2:09–2:15 | ✅ `roadmap` |
| J29 | **Presenter holds up a card** (flag/picture) as a personal aside; background greys | 2:22 | ✅ presenter pose + prop + `focus` |
| J30 | **Echo / afterimage** behind a moving prop (dark duplicate trail) | 2:37, 2:41 | ✅ layer `echo` |
| J31 | **Colour-washed chapter card**: chapter name over the painting tinted in the section's colour | 2:57 | ✅ `chapter_title` + fx `color` |

Pace (0–3:00): new element every 0.5–1 s for the first 9 s, stat swap every 2.5 s, then every 1–3 s; longest hold 13 s
(moving camera). Opening recipe = J2 → J4 → J5 → J6 → J7 → J8 → J9/J10 → J11+J12 (8 devices in 34 s).

## K. Visual-grammar study devices (10 refs, sentence by sentence, 2026-12-08)

Source: `docs/VISUAL_GRAMMAR.md`, `data/visual_grammar.json` (1,182 labelled sentences). Status: ✅ engine has it · ⏳ later.

| # | Device | Seen at | Use | Status |
|---|---|---|---|---|
| K1 | **Storyboard desk recap**: the story pauses (grey + pause icon), the frame becomes a print on a wooden desk, a hand with a marker writes black tags on it one per phrase (ROCK BOTTOM, PUNISHMENT, REPERCUSSIONS); camera slides along earlier prints | V7 16:39-17:15, 28:27-28:40 | SUM / analysis of a scene | ⏳ |
| K2 | **Pause-icon freeze**: scene freezes, desaturates, big white pause bars appear, before an explanation | V7 16:39, 28:20 | LINK into analysis | ⏳ |
| K3 | **Callback memory cards**: tilted picture cards of EARLIER shots fly in beside the hero while the voice reminds us (memory) | V7 27:10, 27:37; V5 20:40 | SUM / TIME callbacks | ✅ via tilt3d photo cards (J9) |
| K4 | **Statement plaques + ring**: coloured plaques (small 'Statement #n' + black label + coloured icon above) on dark wood; then placed on a ring diagram where one gets struck through | V8 0:00-2:30 | ARG with several premises | ⏳ |
| K5 | **Acronym tiles**: black letter tiles drop in one by one to form a word (S-A-F-E); each step later gets its own tile + label card | V8 8:28, 8:46, 12:11, 13:54 | LIST of steps / method | ⏳ (tiles exist, acronym template missing) |
| K6 | **Question -> answer card**: small black question tag at top of a grid board, the answer in orange quotes pops below | V8 2:00, 2:20 | ARG / Q answers | ✅ via stack (small + big) |
| K7 | **Porthole vignettes**: each list item is a mini scene inside a round porthole frame with a caption (REMOVING CANCER, ELIMINATES CRIMINALS...) | V8 9:16-9:31 | LIST of hypotheticals | ✅ via mask circle frame (E2) |
| K8 | **Distance ruler**: two place boxes (WEST / EAST) on a ruler; coloured bars grow with the miles (2,500 vs 500) | V5 37:00 | PLACE + NUM journeys | ⏳ |
| K9 | **Cut-away window**: a round window on a figure shows what is inside (twins in the womb), then it moves/kicks | V7 2:48 | ACT inside a body/building | ⏳ |
| K10 | **Body-part highlight**: one part of a figure turns red/colour to show the injury or focus (Jacob's hip) | V7 28:53 | ACT injury, no gore | ⏳ (fx color on a layer) |
| K11 | **Paint splat violence**: a red paint splat covers the attacked thing instead of showing violence | V7 27:21 | ACT violence, family-safe | ✅ prop |
| K12 | **Fixed hero, background swaps**: hero stays in place while the backgrounds behind dissolve (desert -> sea, scene -> scene) to show time/list/change | V7 15:12, V9 1:16, V5 19:50 | LIST / TIME / CON | ✅ via bg poses (J10) |
| K13 | **Numbered reason board**: grid board: small black section tag on top, big outline number, black thesis bar, then verse lines + corner props (book top-left, figure bottom corner) | V9 16:00-29:30 | ARG with reasons 1-2-3 | ⏳ |
| K14 | **Good/Bad number lower bar**: slanted black lower bar with the point name + small coloured 'Good number five' line, stays across verse pages | V1 17:54-19:20, 31:20-33:50 | LIST counted across a long section | ✅ via I11 two-line lower title |
| K15 | **Verse in a bubble**: the verse text + reference is inside the speaker's speech bubble | V7 29:40 | DIAL + VERSE | ✅ bubble |
| K16 | **Sort into columns**: two category tags at top left/right; an item tag pops by the figure then slides under one category | Ref A 12:23 | CON / classification | ⏳ |
| K17 | **Own-video callback card**: a card of the channel's earlier video slides in when it is mentioned (cross-promo) | V9 15:38 | CTA in the middle of a video | ✅ photo card (use OUR thumbnails only) |

## L. Deep 1 fps / 30 fps Observation Locks (2026-12-09 — 4 Videos: `PynIjMsPyZ0`, `DNE1iEPkQAw`, `L87ooPlt2cg`, `4JLEkhAU3PE`)

Measured directly via 30 fps cut/luma/sharpness scan + `faster_whisper` ASR + 1 fps frame sheets (`data/visual_grammar.json` keys: `locked_devices_l`, `editor_brain_rules`).

| # | Device | Observed at | Editor Thought (When to Use) | Notes |
|---|---|---|---|---|
| L1 | **Silhouette Hook** | `DNE1iEPkQAw` 0–2.5s | Mystery opening: hide identity behind blurred crowd + centered black silhouette | Pairs with 2-tone question |
| L2 | **Metaphor Meter / Power Bar** | `DNE1iEPkQAw` 13–17s, 67–71s | Make invisible power/faith loss physically visible as a draining level bar | Drains live across 3 s |
| L3 | **Entity Vanish / Grey-Out** | `L87ooPlt2cg` 28–31s | Someone died/left -> turn figure grey and fade out on the exact spoken word | "Abel, who is dead" |
| L4 | **Pose State Swap Mid-Shot** | `L87ooPlt2cg` 2–5s; `PynIjMsPyZ0` 27–33s | Physical state change without cutting camera (pregnant / arms / reaction) | Instant drawing swap |
| L5 | **Mosaic / Pixelate Censor Beat** | `L87ooPlt2cg` 5–6s | Brief 1 s pixelation punch on "something off" / taboo detail | Resolves sharp at `6s` |
| L6 | **Ghost / Threat Silhouette Rising Behind** | `L87ooPlt2cg` 14–15s, 53–57s; `4JLEkhAU3PE` 13–17s | Unseen danger -> dark spear silhouette / ghostly aura fades `10%->80%` behind text | Zero blood needed |
| L7 | **Persistent FG Audience Across Cut** | `PynIjMsPyZ0` 26–33s | Keep foreground audience heads pinned while BG cuts from TV monitor -> grid board | Smooth analytical bridge |
| L8 | **White-Silhouette Flash Wipe** | `PynIjMsPyZ0` 25s; `4JLEkhAU3PE` 3.5s | Overexpose figure/card to pure blazing white (~8 f) into next scene cut | `sharp` dip ~27 |
| L9 | **Reverse Rack Focus (Front Blur -> Back Sharp)** | `L87ooPlt2cg` 84–89s | Front intro blurs out while background portal/doorway sharpens behind | Visual quest handoff |
| L10 | **Radial Mind-Map Arrows** | `L87ooPlt2cg` 68–76s | 1 centered hero + 3 curved arrows shooting out 1 s apart to question plaques | Replaces cluttered lists |
| L11 | **Binary Option Circles (1)/(2)** | `DNE1iEPkQAw` 44–66s | Two competing options in open sky; pills pop above (1) and below (2) as spoken | Side caveat bubble |
| L12 | **100% / 100% Flank Climax** | `DNE1iEPkQAw` 86–99s | Dual paradox: giant centered chest-up hero + `100% A` left + `100% B` right | Continuous slow push |
| L13 | **Icon + 3-Passage Evidence Stack** | `DNE1iEPkQAw` 76–85s | Attribute icon LEFT + 3 clean stacked verse blocks RIGHT, then swaps side-by-side | Zero card clutter |
| L14 | **Tactical Overhead War Map** | `4JLEkhAU3PE` 24–33s, 64–68s | Siege / territory: bird's-eye tan map + army blocks + dotted routes + retreat slide-off | Props pop 1 per beat |
| L15 | **Staggered Door Options (`DOOR 1/2/3`)** | `L87ooPlt2cg` 16–20s | Three explanations framed as 3 doors; titles stagger `0.8 s` apart on beat | Concrete metaphor |
| L16 | **Extreme Scale Contrast** | `PynIjMsPyZ0` 36–38s; `4JLEkhAU3PE` 79–86s | 55% giant God emblem vs 8% tiny prophet, OR back-view king over massive soldier horizon | Pure awe & contrast |
| L17 | **Over-the-Shoulder Look-In** | `PynIjMsPyZ0` 2–4s, 23s; `L87ooPlt2cg` 90–99s | Back-view hero facing inward toward title / chasm / roadmap instead of staring out of frame | Fixes facing direction |
| L18 | **Alley Tunnel -> Close-Up Slam** | `4JLEkhAU3PE` 18–23s | Crowd FG + deep street tunnel -> snap close-up with bold verdict title across chest | Builds dread fast |
| L19 | **Cinematic Slow Burn / Candle Hook** | `bnKZAZNpw-Q` 0–15s | Philosophical/emotional question with zero clutter | 15s dark glow hold on single flame + bokeh -> direct cross-dissolve into desaturated cast |
| L20 | **Shallow-DOF Foreground Face Split** | `bnKZAZNpw-Q` 28–41s | Quiet tension between two characters | Huge blurred close-up face FG left (`h~0.95`) while sharp subject acts in right midground |
| L21 | **Macro Object Beat + BG Ghost Fade** | `bnKZAZNpw-Q` 58–63s | Pivotal physical detail ("first drop hangs...") | Tight macro close-up on hero object (oil drop) while BG figure ghost-fades into head silhouette |
| L22 | **Giant Split Name Behind Head** | `bnKZAZNpw-Q` 68–70s; `3qFxhrRFnNI` 15–25s | Mythic hero / monster title reveal | Centered bust/head splits massive `behind: true` title (`DA[Head]ID`, `NEP[Head]LIM`) |
| L23 | **Pure-Black Red Neon Chapter Card** | `bnKZAZNpw-Q` 71–74s | Dramatic tonal shift into act/chapter | Hard cut to pure black (`luma=21`) with glowing red serif/horror chapter typography |
| L24 | **3D Tilted Callback Panels + Silhouette Smash** | `3qFxhrRFnNI` 0–5s | Referencing prior videos before raising stakes | Twin slanted episode thumbnails slide L/R before giant dark hero silhouette slams center in front |
| L25 | **Animated Vector Perspective Web Grid** | `3qFxhrRFnNI` 26–34s | Framing an unsolved mystery or scale shift | Shooting white perspective triangles/grid lines on dark sky framing hero headline |
| L26 | **Fixed Center Hero + Rapid Location-Jump BGs** | `3qFxhrRFnNI` 51–59s | Travel, era-hopping, time-travel montage | Stationary center cutout (`x=0.50`) while 5 location BGs hard-cut behind every 1–1.5s |
| L27 | **Picture-in-Speech-Bubble + Extended Mosaic Mystery** | `3qFxhrRFnNI` 68–70s, 82–89s | Mocking/disbelief cutout & unresolved monster tease | Speech bubble holds illustrated icon/character (no text); mosaic-blurred creature holds while caption swaps |
| L28 | **S-Curve Pin Roadmap + Night Dim** | `xOhYeYI-I74` 0–5s, 59–70s | Multiple stories / sequential stops across a book | Winding gold path linking `Story #1..#N` pins; dims black leaving lit path or cycles silhouettes 1/sec |
| L29 | **Matrix Code / Secret Rain Backdrop** | `xOhYeYI-I74` 46–55s | Hidden deeper meaning in original language/context | Falling green glyph rain behind darkened pins + centered `SECRET / DEEPER MEANING` |
| L30 | **Censored Pixel Title -> Reveal Swap** | `xOhYeYI-I74` 20–23s | Disturbing or shocking book/name reveal | Bold title pixelates above open Bible for `2s` before curtains part crisp into sharp reveal |
| L31 | **Split-Screen Vertical Duel Panels** | `oVXM44PUfZQ` 19–24s | Comparing two prophets / figures / eras | Thin vertical black center line (`x=0.50`) splits 50/50 stage rising 1s offset on cue |
| L32 | **Horizontal Card Carousel -> Dark Thesis Zoom** | `oVXM44PUfZQ` 50–62s | Repeating chapter pattern across a book | Framed chapter cards slide across grid wall then dim dark behind centered thesis box |
| L33 | **50/50 White-List / Dark-Stage Split** | `w47PRLUICbA` 33–58s | Rapid numbered chapter breakdown | Left `40%` pure white studio (`CHAPTER N` node + vertical stem); Right `60%` moody stage swapping beats |
| L34 | **Horizontal Numbered Node Timeline + Macro Glide** | `w47PRLUICbA` 0–5s | Multi-chapter sequence preview before zooming in | Horizontal `1–8` node rail across backdrop; camera glides macro past stacked chapter labels |
| L35 | **Armor / Slot Matrix + Red Target Ring** | `zYcNy3SLCzc` 13–28s, 52–59s | Specific attack vs missing armor defense | Hero left + 3 right slots while red crosshair ring targets body; or `1-to-1` curved arrow rebuttal |
| L36 | **Overhead Inventory Arc** | `zYcNy3SLCzc` 5–8s, 75–85s | Gear / missing pieces around a person | 5–6 cutouts curved cleanly in an overhead semi-circular halo rather than a bottom row |
| L37 | **Symbol-Container Headline Zoom** | `1vuR-vNgg84` 19–33s | Tying thesis directly to a core visual symbol | Iconic prop zooms giant center-screen and holds stacked headline right inside its silhouette |
| L38 | **Circular Right Porthole + Fixed Left Phase Card** | `1vuR-vNgg84` 55–82s | Multi-phase breakdown with animated sub-scenes | Fixed left half holds bold Phase title while circular right mask swaps contrasting animated scenes |
| L39 | **Piled Physical Word Cards Heap** | `1vuR-vNgg84` 47–50s | Showing sheer volume of biblical proof (>10) | Black label pills drop and stack into a physical messy heap on the ground instead of bullet lists |
| L40 | **Sacred Chalk Blueprint -> Cutout Leader Arrows** | `TC_Y5J48sxk` 0–3s; `wJfzewRrOVk` 0–3s | Mapping cosmic/spiritual hierarchy | Glowing cosmos sigils -> full creature cutouts pop right wired back to tier via colored leader lines |
| L41 | **Cute Misconception -> Giant Cosmic Threat Creep** | `TC_Y5J48sxk` 5–17s | Contrasting pop myth with terrifying biblical reality | Tiny bright-sky cartoon stays FG while colossal grey eye-wheel/entity creeps quietly behind |
| L42 | **RPG Character Dossier Profile Card** | `TC_Y5J48sxk` 65–72s, 86–89s | Structured identity facts (Age, Gender, Address) | Square framed portrait left + typed form lines right filling one answer per spoken line |
| L43 | **Solid Crimson Drop-Fall Silhouette** | `wJfzewRrOVk` 69–71s | Sudden spiritual ruin / too-late tragedy | Hard cut to pure crimson canvas (`0` clutter) with tiny black figure falling head-first |
| L44 | **Cliff Island Named Hero + Blurred Distant Titan** | `Cj6nSWtzLGU` 26–36s | Human underdog vs incomprehensible monster | Hero on isolated cliff island (`curved ink arrow name`) while blurry beasts swell in sky behind |
| L45 | **Silhouette Weakness Scan + Pulsing Red Rings** | `Cj6nSWtzLGU` 47–50s, 63–68s | Inspecting monster traits / weak spots | Monsters fill solid dark silhouette while pulsing red rings lock onto claws, horns, or chest |
| L46 | **7-Orb Cosmology Hub + Inside-Orb Zooms** | `JTpZyJqRnhA` 1–11s, 19–30s, 56–74s | Multi-realm afterlife map without hard cuts | Connected circular realm portals; smooth camera dives full-screen into orbs or unravels row |
| L47 | **Twin Book Towers Framing Verse Storm** | `JTpZyJqRnhA` 12–16s | Overwhelming scriptural consensus (15+ citations) | Symmetrical stacks of drawn books line L/R edges framing swirling staggered scripture refs center |
| L48 | **Hexagonal Trio Badges + Icon Pill Stack** | `tWdb0FH4xiA` 62–71s | 3 competing views or WHERE/WHY inquiry cues | Three glowing hex portrait badges (`SHEM/TYPE/CHRIST`) transitioning into circular-icon gold pills |
| L49 | **50/50 Color-Tinted Hemisphere Split** | `V20` 50–74s; `V45` 49–57s | Rival theological camps or parallel sacred sites | Royal-blue left tint vs amber-orange right tint splitting globe around hero, or L/R Temple/Cross vertical split |
| L50 | **Curved Horizon Arc Boundary** | `V38` 0–6s | Separating ordinary sin from beyond-forgiveness realm | Crisp upward white parabola arcing dark void dividing realm text above from shadowed `?` below |
| L51 | **Waterline Underwater Portal Split** | `V40` 66–74s | Submerging beneath surface text into OT shadow structure | Camera dips halfway below teal ocean revealing glowing connected hex nodes (`[Miracle]—o—[OT Verse]`) |
| L52 | **Liquid & Atmosphere Color-Shift Morph** | `V36` 9–19s | Physical curse-to-blessing transformation | Continuous 2s hue ramp shifts pond from toxic green to luminous cyan right on pivot verb without cutting |
| L53 | **Push-In Peripheral Edge Clearing** | `V32` 8–19s | Stripping outward traits inward to solitary person | Continuous 1.0x->1.45x push-in pushes L/R world-locked trait words naturally off frame edges |
| L54 | **3D Isometric Pedestal Path & Camera Glide** | `V37` 0–10s, 51–66s; `V48` 48–59s; `V51` 8–30s | Sequential gospel steps or geographical missionary legs | Elevated stepping-stone turf podiums / regional maps with diagonal camera glide + walking sprite pins |
| L55 | **Floating Detachable Plateau & Panoramic Pull-Out** | `V34` 1–5s; `V28` 60–68s; `V54` 9–16s | Revealing total isolation or miracle suspension | Continuous reverse zoom reveals sky island / barren valley, or levitates detached rock slab skyward |
| L56 | **Inside-Letter Portals & Folding Panel Fan** | `V40` 5–7s, 23–37s; `V55` 18–34s | Packing rich vignettes inside title letters or multi-panels | Giant glyphs mask live footage inside letters (`ARCS`), unfold into 3-panel fan, or sharpen 1-by-1 |
| L57 | **Presence Gauge Meter & Progressive Tracker Board** | `V41` 8–26s, 48–74s; `V44` 16–74s | Tracking spectrum % or accumulating doctrine checkpoints | Sliding `0%->100%` presence curve under 3-stop spectrum + cyan-bordered Tracker Board stamping rules (`NEW!`) |
| L58 | **Selective Line-Blur Checklist Tease** | `V20` 23–34s; `V26` 50–70s; `V44` 59–74s | Showing 4–5 item scope while locking eyes on active row | Full 5-row list stays visible with adjacent/prior lines Gaussian-blurred leaving only active item crisp |
| L59 | **1-Word-Per-Beat Edge-Pinned Kinetic Punch** | `V24` 63–71s; `V19` 25–33s | Rapid machine-gun thesis claims in clean negative space | Tight chest profile pinned flush Right facing Left while single stressed words snap in open left third |
| L60 | **Multi-Track Colored Timeline Rails + Finger Pick** | `V24` 1–11s; `V39` 32–58s | Comparing timelines or translation lineage | Vertical scrolling year bar (`1536..1769`) OR `3` parallel colored tracks selected via bounce arrow/fist |
| L61 | **Multi-Year Aging Tally -> Death Blackout -> Glory Flash** | `V32` 60–74s | Compressing empty lifetime into sudden eternity pivot | Empty hall increments `5->40 YEARS` on aging solo figure -> pitch-black death -> blinding white -> gold gates |
| L62 | **Live Academic PDF Zoom & Highlighter Sweep** | `V45` 58–71s | Scholarly/scientific proof distilled to 1 key term | Real paper PDF zooms tight on paragraph, yellow marker sweeps key phrase, blurs behind center monitor pill |
| L63 | **Anatomic Radial Callout Arrows** | `V30` 5–12s, 31–45s | Pinpointing physical marks, signs, or props to body spots | Centered figure ringed by `4` curved black ink arrows pointing from labels to forehead/hand/prop |
| L64 | **True-Crime Camcorder REC + Mugshot Evidence Grid** | `V22` 1–29s | Secular true-crime / archival evidence intrusion | `WARNING` -> `REC` viewfinder tilted archival photos -> `3x4` B&W monochrome headshot grid |
| L65 | **Real B&W Photo Collage + Mirror-Double Action** | `V31` 31–60s | Modern geopolitical links & Antichrist/Christ mimicry | B&W real politician cutouts beside shadow entity, then Red vs White figures perform synchronized mirrored actions |
| L66 | **Emblem Rainbow / Light-Beam Pillar Sanctuary** | `V35` 5–6s, 25–35s; `V52` 54–74s | Isolating covenant sign or humble overlooked figure | Vivid rainbow emblem arch wrapping text swaps OR vertical white light beam piercing terrain on solo character |
| L67 | **First-Person Giant Foreground Hands** | `V28` 2–3s; `V32` 41–45s; `V34` 16–20s; `V43` 55–58s | Care, manipulation, tiny seed, or offering proof to viewer | Giant camera-plane hands cupping miniature crowd, pinching mustard seed, helping diagonal hands, or holding refs |
| L68 | **Era-Mindset Split Contrast + Dual Passage Duel** | `V42` 0–15s, 24–30s, 57–66s | Modern confusion vs 1st-century obviousness / text tensions | Split panel pitting `21st Century` vs `1st Century` bubbles, plus dual passage banners behind warriors |
| L69 | **Geometric Diamond Iris Wipe & Whip-Blur World Hop** | `V48` 37s; `V51` 33s, 66s; `V54` 8s, 16s; `V56` 8s, 17s | Fluid high-craft world transitions across hook/story turns | `<0.35s` horizontal blur whip-pans or sharp 45-degree geometric diamond iris opening/closing across worlds |
| L70 | **Text-Cage Character Trap & Floating Fragment Shards** | `V55` 54–74s | Simplistic label trapping a complex character / scattered clues | Giant `EVIL` glyph `'V'` physically boxes in tiny figure -> zooms inside letter -> orbiting stone shards grid |

## L2. Full-Video Latest-30 Locks (`L71–L90`, 2026-12-09 — 16 Complete Videos, 812.9 min / 5,257 Shots)

| # | Device | Observed at | Editor Thought | Notes |
|---|---|---|---|---|
| L71 | **Hexagon Bookend Theory Callback + Personal Note Arrow** | `R29_tWdb0FH4xiA 01:01, 17:40-18:15; R18_eMUVuUUezh8 00:52, 20:58` | Tying final verdict directly back to opening mystery options without jarring recap | Blurred 3-hexagon options (SHEM/TYPE/CHRIST) return crisp on deep gradient with hand-drawn white arrow + parenthetical note '(This is my view)', collapsing to winner before end-screen |
| L72 | **Glowing White Outer Halo + Bottom Pill Verse Bar** | `R29_tWdb0FH4xiA 16:45; R04_PynIjMsPyZ0 32:50; R28_Dq9oFB2eeAI 21:26, 1:41:07` | Separating light-linework characters from rich vivid blue/cobalt skies while placing full verse unobtrusively | Soft outer translucent white glow rim around hero cutout paired with rounded dark-slate bottom verse pill bar |
| L73 | **Stacked YOU Head-Hat Accusation Pills** | `R05_XR7xPYKMxUc 27:19-29:36; R09_4JLEkhAU3PE 38:20, 39:50; R15_ktAQpgsYR-Q 36:35; R18 43:56; R21 40:14; R30 28:50` | Turning objective theology personal right before gospel application pivot | Wide-eyed chibi listener cutout wears black pill tag 'YOU' directly atop head, stacking escalating pill charges (LIAR/THIEF/ADULTERER/MURDERER) vertically above |
| L74 | **Numbered Mosaic Censorship Split (1) | (2)** | `R05_XR7xPYKMxUc 05:26-05:39; R04 14:19; R28 58:55; R30 00:22` | Communicating disturbing biblical events or geometric schematics while staying advertiser-clean | Hard-edge square mosaic pixelation blurring sensitive groups/crucifixions behind crisp numbered white circles (1)/(2) or schematic labels |
| L75 | **Concentric Radiating Halo Crown & Framing Hands** | `R05_XR7xPYKMxUc 08:05, 29:31; R18 41:53; R28 1:42:36` | Conveying cosmic reverence, awe, or victory without adding chaotic clutter | Gold/rose concentric sunburst rays framing God crown + huge open hands OR 360-degree olive-leaf wreath circle centered on Christ/cup |
| L76 | **Circular Phase-Loop Arrow Bridge (PHASE #8 -> #1)** | `R04_PynIjMsPyZ0 23:07, 32:07` | Showing how biblical eschatology loops finale directly back to Eden/Genesis origins | Twin circular illustrated medallions labeled 'PHASE #8 HEAVEN' and 'PHASE #1 EDEN' linked by horizontal arrow over misty valley |
| L77 | **Vertical Multi-Panel Slice Triptych & White-Orange Diagonal** | `R04 13:35; R05 29:27; R09 20:23; R26_oVXM44PUfZQ 28:09` | Comparing 2-3 figures, eras, or spiritual destinies cleanly inside a single unified composition | Sharp 2-way or 3-way vertical frame slices OR 22-degree diagonal plane splitting pure white calm left vs fiery orange chaos right |
| L78 | **Speech-Pointer Scripture Bubble Beside Speaker** | `R04_PynIjMsPyZ0 24:39; R05 27:38; R09 18:55; R28 1:06:49` | Grounding scripture quotes directly as live spoken argument from presenter/apostle rather than cold screen fill | Rounded grid-paper or translucent dark speech-bubble plaque with corner triangle pointer aimed straight at speaker |
| L79 | **Neon Constellation Wireframe Hierarchy Map** | `R09_4JLEkhAU3PE 20:31; R27_SUc2jUCHguY 47:24, 53:55-54:52` | Mapping complex pagan/angelic/demonic hierarchies with unmistakable architectural gravity | Starry cosmos hosting glowing neon-violet/red triangular pyramids or framed constellation boards filled with white wireframe creature icons |
| L80 | **Crimson Marionette Puppeteer Over Globe** | `R09_4JLEkhAU3PE 39:37; R07_a_D9olh-mCo 1:38:37; R30_w47PRLUICbA 13:07` | Depicting invisible cosmic manipulation or tyrannical deception behind global events | Towering crimson-suited antagonist in starry sky pulling taut white marionette strings attached down to rotating Earth sphere (or locked under crosshair target) |
| L81 | **Twin Setup-Payoff Polaroid Ruler & Arc Cards** | `R07_a_D9olh-mCo 18:27-20:48; R15 34:49` | Bridging multi-decade Bible arcs clearly without losing the story thread | Two framed polaroid snapshots ('THE SETUP' vs 'THE PAYOFF') linked on wood table by graduated tick ruler ('20 YEARS') OR yellow gradient ARC cards with flight pins |
| L82 | **Serpentine S-Curve Boustrophedon Chapter Corridor** | `R07_a_D9olh-mCo 1:33:38; R26_oVXM44PUfZQ 13:59, 17:25, 24:48, 28:50` | Showing structured progression across 5-7 sequential chapters across a long book | Back-and-forth winding corridor/ribbon path over beige studio card with miniature chapter vignettes & host stops |
| L83 | **Chiasm Mirror-Structure Symmetric Flanking Board** | `R07_a_D9olh-mCo 58:16, 1:23:04; R13_3qFxhrRFnNI 32:16` | Proving Hebrew literary symmetry (chiasm) or parallel prophet/Christ contrasts side-by-side | Stacked outlined CHAPTER 1-4 badges mirrored symmetrically against bullets OR two parallel sprites atop left/right comparative bullet columns |
| L84 | **Radial Spotlight Gradient Numeral Studio Title** | `R07_a_D9olh-mCo 2:13:59, 2:17:50; R30_w47PRLUICbA 11:55, 14:15` | Clean mental palate reset between heavy narrative chapters and numbered thematic sections | Zero-clutter radial spotlight gradient (warm gold, olive lime, or black crimson) centering crisp 'CONCEPT + 1/2' or spaced 'C H A P T E R 3' title |
| L85 | **Angled Chamfered Lower-Third Lesson Ticker Bar** | `R07_a_D9olh-mCo 2:09:23, 2:21:18, 2:22:17, 2:31:22, 2:34:35` | Keeping numbered thematic takeaway pinned visibly without obstructing full-screen Bible verses or character shots | Sleek angled-edge charcoal bar anchored bottom-left with violet/green chamfer accent stripe displaying point summary & tally |
| L86 | **Selective Illuminated Stone Archway Portal (3-Door Reveal)** | `R15_ktAQpgsYR-Q 12:16, 20:23, 37:12` | Visualizing competing theological interpretations where one path opens glowing while rivals remain stone-shut | Three carved stone arched doors across stage; active option ('YOUNG EARTH') illuminates bright green glow inside open doorway |
| L87 | **Historical Portrait & Modern Scholar Gallery Strip** | `R15_ktAQpgsYR-Q 21:34-21:49, 34:26; R18_eMUVuUUezh8 42:21` | Establishing historical/scholarly credibility via real archival portraits or hall-of-faith roll calls | Clean studio/grid backdrop aligning square archival paintings, modern scholar photo, or 6 portrait tiles ('HEBREWS 11') above sharp black nameplate bars |
| L88 | **Orbital Concept Ring Around Central Typographic Core** | `R14_L87ooPlt2cg 17:42` | Framing multi-disciplinary evidence (science, architecture, history, genealogy) around one central thesis | Starry deep space centering 2-tone bold thesis text surrounded radially by 5 evenly spaced thematic cutouts |
| L89 | **White-Trim Dark Checklist Card + Blurred Redaction List** | `R14_L87ooPlt2cg 21:25-21:40; R07_a_D9olh-mCo 1:16:31; R18_eMUVuUUezh8 05:24` | Delivering 5-6 dense doctrinal facts beside animated scene OR withholding upcoming numbered points until spoken | Tall sharp white-bordered black panel occupying right half stacking crisp white rows sequentially; blurred 1-3 lines sharpen one by one on cue |
| L90 | **Venn Spheres, Book-Shelf Bar, Gavel Overlay & Flame Montage** | `R27 06:30, 23:04; R28 00:33, 56:08, 1:04:39, 1:50:27; R25 14:48, 30:29; R30 27:07, 29:53` | Distilling panoramic structure (entire NT, spiritual overlap, 2000-year courtroom verdict, end-times preview) at high impact | Includes translucent overlapping Venn spheres (PHYSICAL+SPIRITUAL), multi-book gradient bar chart, 3-col genealogy table, stacked initial mnemonics (Gentiles Eat Pork Chops), red strikeout inserts, 1st-person gavel over '2000 years ago' black card, foreground animated flames over rapid clip silhouettes, and honeycomb diamond arc clusters |

## L3. Full-Video Next-20 Locks (`L91–L102`, 2026-12-09 — 17 Complete Videos in Ranks `#31–#50`, 665.0 min / 4,426 Shots)

| # | Device | Observed at | Editor Thought | Notes |
|---|---|---|---|---|
| L91 | **Sunburst Proportional Book-Stack & Dotted Pointer Card** | `R36_XwAwlIlkBTs 02:18, 49:10` | Showing quantitative weight across biblical books (Psalms 61.7% vs Proverbs/Ecclesiastes) without dry spreadsheet rows | Bright yellow vertical proportional stacked bar or sunburst segment slice annotated with right-aligned percentages and curved dotted chapter leader lines pointing to callout cards |
| L92 | **Neon-Green Horizontal Inventory Highlight Scan + Kinship Pills** | `R31_zYcNy3SLCzc 17:40, 17:55` | Auditing a specific subset of gear or family relationships one spoken beat at a time without leaving unmentioned items visually loud | Equipment pieces aligned horizontally across lower-third glow vivid neon-green sequentially while dormant items stay desaturated slate grey; pairs with overhead pill badges ('Father' / 'Brother' / 'Uncle') |
| L93 | **5-Tier Stacked Proof Pill Waterfall + Root-Word Morphology Swap** | `R32_Cj6nSWtzLGU 19:45, 22:30; R46_vPO7Ss83MPc 10:15` | Proving overwhelming scriptural volume alongside ancient beast artwork AND breaking down Hebrew/Greek root morphology cleanly | 5 dark cyan-bordered scripture cards vertically waterfall-stacked beside looming Leviathan/Behemoth creature cutout, paired with typographic root-split cards ('Behemoth -> Beh'hem (beast) + -oth (magnifies)' or 'GARBAGE -> σκύβαλα (dung)') |
| L94 | **Escalating Threat Scale Lineup & Multiplied Shadow Afterimage** | `R35_wJfzewRrOVk 24:50, 25:25` | Communicating spiritual warfare rank escalation and pervasive demonic multiplicity instantly by silhouette scale and echo | 3 tiered adversarial figures scaling ~3x left-to-right under tilted white header pills ('Unclean Spirit -> Principalities -> Rulers and Powers'), plus translucent crimson/charcoal offset silhouette echoes radiating behind central idol ('Molek') |
| L95 | **First-Person Widescreen Phone Dialer, Vertical Year Ruler & Circular Genealogy Tree** | `R33__tjdbw5NDLU 20:10; R45_rNa3UqUixKM 12:35, 13:20` | Grounds modern prophetic hotline analogies, manuscript dating timelines, and translational branching inside tactile geometric frames | Dual foreground illustrated hands holding landscape dialer screen ('(123) 456-7890'), right-edge vertical graduated year ruler ('1955 | 1957 | 1961 | 1973'), and centered circular portrait-node lineage tree |
| L96 | **Gyroscope Ophanim Wheel & Monochrome-Contrast Focal Relic** | `R38_TC_Y5J48sxk 14:20; R44_g3HWKaqbEsI 15:10, 16:40` | Conveying divine omniscience via mechanical cosmic symmetry AND isolating one covenant symbol or hostile crowd inside flashback desaturation | Concentric counter-rotating Ophanim eye rings bisected by 4-way attribute axes ('OMNISCIENCE'), paired with vibrant full-color hero artifact (Joseph's multi-color coat) centered inside monochrome flashback OR whole hostile crowd flashing neon-amber |
| L97 | **White-Framed Documentary Clip Inset & 3-Judge Courtroom Bench** | `R42_gIsztge-xBQ 09:15, 10:10, 18:15; R50_LxcElqusdx0 1:27:34, 1:39:11` | Injecting real-world testimony/sermon receipts with clean citation AND staging theological verdicts across a symmetrical heavenly bench | Crisp white-bordered archival interview/sermon video box with italic bottom-left 'Source: ...' credit over muted atmospheric canvas, alongside symmetrical 3-judge courtroom bench ('TRINITY COURT' / Heaven Courtroom) cycling white-bordered visual evidence cards center-stage |
| L98 | **3-Column Dark Icon Temptation Grid & Rapid Sun/Moon Cycle Flicker** | `R48_w4vRLtZilIg 10:25-11:55` | Distilling triadic sin taxonomy into stark architectural columns after visually compressing 40 days of endurance | 3 tall matte-black icon panels separated by hairline gutters ('LUST OF THE FLESH [bread] | LUST OF THE EYES [eye] | PRIDE OF LIFE [fist]'), preceded by rapid sub-second warm-daylight vs deep-moonlight wilderness backdrop swaps |
| L99 | **Comic Blast Mushroom Aura & Zigzag Summit Switchback Flags** | `R49_FhD19mU77BM 11:20, 11:55, 13:15` | Amplifying heroic steadfastness under spiritual assault and visualizing disciplined ascent toward virtue milestones | Stylized orange comic explosion mushroom or jagged golden anime aura erupting behind calm steadfast hero cutout, plus zigzag switchback trail scaling snowy peak dotted with red/green flag milestones ('Humility') |
| L100 | **Persistent Corner Virtue Stamp, Dual-Color Keyword Highlight & Chiastic Kite** | `R49_FhD19mU77BM 18:40-19:45; R40_JTpZyJqRnhA 17:10, 26:20; R39_GbSO4Y3NxMM 1:50:10` | Anchoring thematic continuity over hyper-cut montages, contrasting eternal outcomes inline, and driving high CTR outro handoffs | Upper-left translucent virtue badge ('HUMILITY -> STRENGTH -> TOUGHNESS -> SELF SACRIFICE') pinned across rapid cuts; teal vs coral keyword highlight inside stacked comparative verse cards ('eternal punishment' vs 'eternal life'); inverted diamond chiastic plot kite; dimmed outro promo featuring 'MOST VIEWED VIDEO' pill + hand pointer |
| L101 | **Tri-Color Parallel Prophetic Ribbons & Triangular Prophecy Split** | `R50_LxcElqusdx0 03:00, 05:12, 06:16` | Synchronizing multi-century Daniel/Revelation timelines visually inside classical grandeur without losing arithmetic clarity | Three parallel crimson/teal/purple horizontal timeline ribbons floating across stone colosseum backdrop ('S039'), causal triangular prophecy tree ('70 Weeks -> 7 Weeks / 62 Weeks / 1 Week', 'S046'), and dual math breakdown box ('46 years John 2:20 | 3 years Ezra 4:1-24 = 49 years', 'S052') |
| L102 | **Floating Self-Reference Video Screen & Pinned Debate Question Header** | `R50_LxcElqusdx0 1:28:12, 1:34:45, 1:37:36, 1:38:02-1:39:11` | Recalling channel back-catalog episodes smoothly mid-argument and locking recurring debate questions atop fast counter-example cuts | Glowing angled screen displaying prior episode thumbnail ('What Jesus ACTUALLY Said About Hell') beside scene with curved pointer, dark-beveled sermon video embed card, and top-edge numbered debate question header ('#2 - Do people in Hell want God?' / '#3 - Do People Stop Sinning in Hell?') persisting across split hell-heaven / sprint / 3-judge courtroom transitions |

## L4. Full-Video Next-50 Locks (`L103–L118`, 2026-12-09 — 45 Complete Videos in Ranks `#51–#100`, 788.2 min / 4,609 Shots)

| # | Device | Observed at | Editor Thought | Notes |
|---|---|---|---|---|
| L103 | **Stepped Chapter Bar Staircase & Caret Typewriter** | `R068_V6cLQVFQN7o 03:01-05:02` | Visualizing multi-chapter verse counts as ascending physical steps before zooming tight to annotate micro-takeaways under key chapters | Stepped teal bar staircase (6 [24v] -> 5 [33v] -> 4 [32v] -> 3 -> 2 -> 1) over lush river scene, blinking white typewriter-caret headlines ('MAPPING OUT|', 'MOST IMPORTANT|'), and real open Bible spread embedded in nature |
| L104 | **Giant Descending Finger & Rapid Cross-Out Miracle Montage** | `R051_3L1l4TJ8jUg 06:26-07:36` | Underscoring human insignificance under divine command and hammering impossible-looking biblical miracles through fast rhythmic proof cuts | Gigantic 1:20 foreground index finger descending toward tiny prophet, bold red X stamp canceling expectation over parted sea, glowing violet 'Faith Fact #1' blur pill, and 1-2s rhythmic cycles through Sea / Bush / Beast / Manna / Crown |
| L105 | **1st-Person Handshake Strength Morph & Dual-Column Angel Flank** | `R053_Z1yESjser7Y 13:27-16:08` | Translating theological hand/arm imagery cleanly across covenant, blessing, and strength before framing dense prophecy verses symmetrically | Foreground 1st-person hands clasping -> twin flexing bicep icons glowing mid-clasp ('1. Covenant | 2. Blessing | 3. Strength') -> bright blue crowd speech tag ('REPENT AND WORSHIP GOD!') -> left & right paragraph blocks flanking centered winged sword angel |
| L106 | **Dimmed Single-Word Contrast Lock & 4-Backdrop Swarm Swap** | `R056_n48X8jCOV0A 12:27-13:20; R061_7iw0gRfvJ3o 16:35-16:42` | Drilling a recurring lexical verb ('PERISH') across changing metaphors while showing continuous multi-location ministry travel in fast motion | Bright metaphor frame (Lamb / Prophet / Manna / Bible-Boat) dimming sharply by 65% to lock single uppercase center word ('PERISH' / 'PERISHED' / 'PERISHING'), plus locking identical crowd/leader cutouts while flipping 4 geographic environments every 1.2s |
| L107 | **Continuous Dotted Map Walk & Locked Bottom-Left Bible Address** | `R074_JYHw-Mbi6PE 26:56-32:58; R075_-NNn-Kp_Jdc 01:51-03:57` | Anchoring complex missionary geography with real walking character movement and zero viewer confusion over which Acts passage is being dramatized | Walking miniature apostle tracing dotted overland/sea map routes ('Troas -> Philippi -> Berea -> Athens', 'Caesarea -> Jerusalem') paired with permanent clean bottom-left scripture stamp ('Acts 16:6-12 -> 16:13-24 -> 17:1-9') across cell-bar 1st-person hands |
| L108 | **Endless Teal Whiteboard Flight & 2-Stage Sanctification Slope** | `R066_wFAmmtZy6qk 02:57-05:28` | Connecting every sub-doctrine of Heaven inside one unified spatial mental map instead of disconnected disconnected slides | Vast teal single-canvas hand-drawn whiteboard infographic ('REVELATION 21-22', 'River of LIFE', 'WE KEEP THESE: Free Will / Memories') navigated via continuous camera pans/zooms before pulling full wide at finale; paired with ascending 2-stage slope graph ('Justified -> Fully Sanctified') |
| L109 | **Rose-Copper Monochrome Arc & Radiant White Spirit Trio** | `R086_0kfpO8Up7Ek 18:44-24:59; R097_aNlesHdUuh8 04:27-08:49` | Giving Satan-perspective storytelling unmistakable dark atmospheric cohesion and rendering heavenly transfiguration glory via luminous pure-white outline cutouts | Full rose-copper monochrome palette with locked corner citation ('Matt 2:16-18 -> Isa 53:2 -> Matt 4:1-11 -> Phil 2:9-11') and 3D chessboard glide, plus radiant outer-glowing pure white silhouettes (Moses/Jesus/Elijah) hovering against dusk cliffs and twin God-hands ('JOHN'S BAPTISM | TRANSFIGURATION') |
| L110 | **4-Quadrant Watch Clock & Interlocking Rope Typology Hexagons** | `R065_ZN_BUsMlpKo 04:13-06:34` | Mapping Roman night hours radially and proving Old/New Testament typology links visually as woven parallel strands | Sunlit-to-indigo 4-quadrant Roman watch layout ('First Watch 6pm-9pm ... Fourth Watch 3am-6am'), paired with intertwined teal braided rope linking hexagon typology nodes ('JESUS WALKS ON WATER' <==> 'MOSES PARTS RED SEA') topped by timing compare lines ('IMMEDIATELY' vs '40 YEARS LATER') |
| L111 | **Green-Framed Parable Catalogue Cross & White Reaction Canvas** | `R094_mISlsCoOzhA 07:15-09:45; R095_PNAd5NWAlzQ 03:45-06:25` | Cataloguing 20+ parables in rapid succession with unified card framing and breaking tension via relatable plain-white narrator reactions | Square green-beveled parable cards arranged in starfield Cross formation -> rapid 4-6s sliding catalogue cards over river backdrop ('THE SOWER..THE GOOD SAMARITAN'), alternating with pure white minimal mascot reaction panels ('I find this image quite profound...') and curved thumbnail callback arrows |
| L112 | **Center-Line Split Duel & 4-Pedestal Hologram Stage Row** | `R054_Hl6gTETeMe4 07:12-09:45` | Pitting true vs counterfeit messiah traits cleanly across a sharp divider before summarizing 4 prophetic dossiers across a unified dark stage | Crisp central vertical dividing line pitting TRUE CHRIST (white radiant) vs ANTI CHRIST (red horned) with aligned trait bullets mid-frame, followed by 4 dark circular glowing pedestals ('DANIEL'S VISION | SATAN'S OFFER | MESSIAH CLAIMS | DEATH & RES') and overhead conference table ('ETERNAL COVENANT') |
| L113 | **Dark Spotlight Cone Pile, Monochrome Portrait & Frequency Duel** | `R057_fAEeEG8nIVs 07:53-09:33; R097_aNlesHdUuh8 07:43` | Isolating worldly wealth greed on a pitch-black stage, citing recognizable moral icons without cartoonifying them, and contrasting verse counts | Conical warm spotlight beam piercing solid black backdrop onto money-bag heap ('I'm gonna have to say no'), archival B&W portrait blur card (Gandhi) next to crown pillar, and dark-amber vs sunlit-gold vertical split comparing scripture frequency ('FEAR GOD 10 TIMES' vs 'DON'T BE AFRAID 70+ TIMES') |
| L114 | **Strikethrough Arrow Decalogue Column & Red-vs-Cyan Shield Split** | `R062_F4GhI2-aQpU 09:26-11:23; R069_gZLvYungAJw 04:51-07:18` | Eliminating visual clutter when showing all 10 Commandments + audience comments, and dramatizing doctrinal tension via dual-color shield polarity | Compact left-aligned numbered 1-10 Commandments column with curved arrow to struck-out diagonal label ('unforgivable!'), floating viewer praise pills over river crowd, plus red-left vs cyan-right shield split stage behind pilgrim and branching lightning questions ('PREDETERMINED?' vs 'FREE WILL?') |
| L115 | **Gold Retention Progress Ribbon, 16-Mile Distance Arc & Shorts Inset** | `R052_fg1P7OyXhTs 02:44; R085_K5IjfFTpyyQ 05:20; R098_DQW1DGSok94 02:17, 05:12` | Gamifying viewer retention on complex prophecy timelines, quantifying Old Testament travel mileage, and cross-pollinating vertical YouTube Shorts clips | Bottom-edge bright gold chapter progress gauge + curved 5-item sponsor carousel, dashed map arc banner ('16 MILES · Mt Carmel -> Jezreel'), vertical Genesis 5 bracket roll-call card, and vertical portrait '#Shorts' inset embedded directly beside widescreen skeleton/exegesis art |
| L116 | **Hebrew Source Parchment & 7-Virtue Radial Halo Burst** | `R082_mxP2q43xMqI 14:15-14:25; R100_6sct32QZ3TQ 02:07, 04:59-05:11` | Grounding Rabbinic oral tradition citations in actual Hebrew script and surrounding tight verse paradoxes with radial semantic clusters | MISHNAH primary source book popping clean blue-slate parchment block displaying authentic Hebrew text, open Bible ejecting stacked gold reference crest, and 7 orange-rimmed white virtue badges orbiting darkcrimson core above giant 'IMPOSSIBLE?' banner |
| L117 | **Neon-Orange Rim Box, Angel Hue-Strobe & Emerald Hyssop Morph** | `R093_A_e-r34iOe8 03:20-05:32; R096_hsh8JRtZvCc 03:50-05:22` | Creating electric title impact with minimal ink, shifting emotional temperature via pure RGB hue strobe, and linking Calvary hyssop directly to Exodus Passover | Bold black block title rimmed bright orange ('BATTLEFIELD', 'THE FIELD'), sub-second orange->cobalt->orange hue flash across static angel trio silhouettes, monochrome green-silhouetted hyssop sponge morphing onto Exodus 12:22 doorway, magenta stacked pill chip pile, and green 'PROPHETIC FULFILLMENTS' NT vs OT side badges |
| L118 | **Solid Black Silhouette Inversion & Dual Converging Threat Arrows** | `R061_7iw0gRfvJ3o 19:30-19:47; R093_A_e-r34iOe8 03:26, 04:20` | Maximizing dramatic contrast at zero asset overhead by stripping figures to stark black/white silhouettes framed by directional vector threats | Pitch-black silhouette cutouts set cleanly against bright minimalist church/white canvas OR luminous pure-white Lamb silhouette over dark red crowd, plus converging crimson arrows pointing inward at hero center or cliff-chasm diagonal labels ('SLAVERY' vs 'VIOLENCE') |

## S1. Studio Original Signature Devices (`L119–L128` / `S01–S10`, 2026-12-10 — Proprietary Brand DNA)

| # | Device | Origin | Editor Thought | Implementation |
|---|---|---|---|---|
| L119 | **3D Parallax Sacred Codex Tunnel** | `STUDIO_ORIGINAL_S01` | Replacing flat 2D verse rectangles with genuine 3-plane 3D Z-depth perspective (ruins -> translucent Greek/Hebrew strips -> luminous gold focal scripture) | Three layered perspective panes (perspective: 1200px) with blurred background canyon, mid-ground drifting Hebrew/Greek codex calligraphy strips, and glass-crisp golden verse card advancing down Z-axis |
| L120 | **Living Word-to-Symbol Calligraphy Morph** | `STUDIO_ORIGINAL_S02` | Unifying typography and visual metaphor into one organic vector transformation from key spoken noun directly into its theological emblem | Key noun ('SIN -> THORN KNOT -> CROSS') draws as sleek gold/ivory calligraphy stroke then morphs via continuous SVG path interpolation into thorn crown and upright illuminated cross beam |
| L121 | **Temporal Mirror Wipe (2000 AD <-> Today)** | `STUDIO_ORIGINAL_S03` | Demonstrating timeless biblical human nature by keeping one identical pose locked while a brass astrolabe bar sweeps centuries across the canvas | Full-screen vertical brass astrolabe slider sweeping horizontally across split left (warm sepia 1st-century toga seeker) and right (cool teal modern hoodie listener) aligned at identical eye/shoulder coordinates |
| L122 | **Scripture Pulse-Wave EKG Narrative Meter** | `STUDIO_ORIGINAL_S04` | Visualizing emotional scriptural tension subconsciously along lower frame without cluttering character storytelling above | Minimalist luminous golden bottom-third pulse waveform flowing smoothly during calm exposition, then snapping to crimson P-Q-R-S-T EKG spike locking dramatic shock keyword at crest |
| L123 | **Rotating Brass Celestial Astrolabe Dial** | `STUDIO_ORIGINAL_S05` | Elevating dry chapter/verse transitions into an iconic scholarly astronomical brand seal | Concentric counter-rotating brushed brass & deep sapphire astrolabe rings locking notch pointers onto BOOK · CHAPTER · VERSE apertures while hairline constellation lines snap to center |
| L124 | **Optical Brass Glass Verse Magnifier** | `STUDIO_ORIGINAL_S06` | Turning long Bible verse slides into an engaging active treasure-hunt inspection spotlight | Dense dimmed 24pt scripture backdrop swept smoothly by a circular brushed-brass optical lens; only text inside lens clip renders 1.45x sharp glowing gold with glass specular arc |
| L125 | **Isometric Prophecy Domino Chain-Reaction** | `STUDIO_ORIGINAL_S07` | Clarifying centuries of cause-and-effect prophecy or judgment through crisp domino chain physics | Five 3D isometric obsidian-and-parchment monolith slabs ('PRIDE -> DECEPTION -> EXILE -> REMNANT -> MESSIAH') tipping sequentially while final Messiah monolith illuminates emerald upright |
| L126 | **Voice-Synced Harmonic Aura Halo** | `STUDIO_ORIGINAL_S08` | Making hero speakers breathe and radiate visual authority locked tightly to exact spoken syllables rather than monotonous idle-bob | Translucent concentric golden harmonic rings centered behind prophet/angel cutout expanding subtly during active narration beats and calming gently during pauses |
| L127 | **Extruded Isometric Blueprint Pop-Up** | `STUDIO_ORIGINAL_S09` | Giving biblical structures (Temple / Tabernacle / Ark) a tactile museum pop-up architectural wow factor | Dark indigo vellum drafting grid drawing crisp cream & terracotta elevation lines via strokeDashoffset before folding upright via 3D rotateX into multi-tier Temple walls (COURT -> HOLY -> HOLIEST) |
| L128 | **Ink-Wash Myth Dissolve & Forensic Polaroid** | `STUDIO_ORIGINAL_S10` | Refuting common theological misconceptions with refined editorial ink craft instead of harsh cartoon red X stamps | False assumption starts trapped beneath dark charcoal ink splatters & crimson MYTH stamp -> sweeping laser-gold brush stroke strips ink into sunlit truth card + warm prophecy Polaroid inset |

## LK. Layer linking inside a shot (Ref 11 "Satan's Christmas", 2026-12-13) — `docs/LAYER_LINKING_STUDY.md`
| # | Device | Where seen | Use | Status |
|---|---|---|---|---|
| LK1 | **Watcher in the foreground**: big figure, back to camera, looks AT the subject | Ref 11 0:21, 0:52, 5:00 | villain / witness / viewer's eye | ✅ plan (fg + face) |
| LK2 | **Face-off**: two forces on two halves facing each other | 1:48 | conflict, two sides | ✅ `linker` face_off |
| LK3 | **Hands hold things**: prop or text held by a character's hands | 0:58, 1:54 | ownership, control, giving | ✅ `parent` |
| LK4 | **Figurines on a pedestal**: people shrunk onto a stand, carried to next shot | 0:52→0:58 | humans as small / judged / held | ⏳ needs pedestal art |
| LK5 | **Story-long metaphor set** (chess board): returns changed | 3:15→30:17 | the video's big idea | ✅ `linker` metaphor |
| LK6 | **Recurring anchor props** with a change each return | scroll, clock | callbacks | ✅ `linker` anchors |
| LK7 | **Characters stay, world changes** | 0:27–0:31 | same people, new situation | ✅ `linker` carry |
| LK8 | **Vertical hierarchy**: God high, others under; shapes point down | 1:20, 5:30 | power, judgment | ✅ plan (positions) |
| LK9 | **Partial body from the edge**: only a hand / knife enters | 1:08, 3:52 | violence, God's action, unseen actor | ⏳ needs hand art |
| LK10 | **Focus pick + text beside the subject** | 2:09–2:27 | "this one" | ✅ `focus` |

## T. Layer-to-layer handovers + living holds (Ref 11 dense frames, 2026-12-13) — `docs/LAYER_TO_LAYER_EDITOR_STUDY.md`
| # | Device | Where seen | Use | Status |
|---|---|---|---|---|
| T1 | **Layer bridge**: a layer stays exactly in place, the world dissolves under it | 27.3→28.8 | same subject, new context | ✅ plan (same xy + dissolve) |
| T2 | **Panel wipe**: split divider slides, winner takes the frame, loser ghosts | 27.0→30.0 | replace / win | ✅ `keys` clip (B3) |
| T3 | **Hero → backdrop handoff**: old hero shrinks + fades to a corner, new hero in front | 37.6→37.9 | the last idea stays present | ✅ `keys` (B3) |
| T4 | **Same-spot flash morph**: new hero flashes in as white silhouette where the old one was | 63.4→64.2 | replacement, answer | ✅ plan (silhouette + fill_at + flash) |
| T5 | **Graphic match cut**: identical geometry across a hard cut | 1735.2 | symbol → reality | ✅ plan (same xy) |
| T6 | **Carried influence**: the controlling element fades in at the same spot in the new world | 1735.5 | control / presence carries | ✅ `keys` alpha (B3) |
| T7 | **Persistent dim watcher** across several subjects | 117–123 | someone is always watching | ✅ plan (fg silhouette) |
| T8 | **Shape dissolve** into a similar shape on the same spot | 133.8 | idea becomes person / thing | ✅ plan (dissolve + same xy) |
| T9 | **Living hold**: 2–3 motions at different speeds (push, breathing, particles, moving parts, tick pulse) | everywhere | never a still slide | ✅ motion `tick` (B3) |
| T10 | **Edge entrance onto a living shot** in ~6 frames | 20.75, 67.0 | new beat without a cut | ✅ slide_l / slide_r |
| T11 | **Physical prop**: slides up with tilt and settles | 85.0→86.2 | object with weight | ✅ slide_up / rise |
| T12 | **Text inside the object's face** | 80.6, 116.5 | text and object one unit | ✅ plan (text xy) |
| T13 | **Rhythm**: hard cut per sentence, a beat every 1–2 s, dissolve only for bridges | all | pace | ✅ plan |
