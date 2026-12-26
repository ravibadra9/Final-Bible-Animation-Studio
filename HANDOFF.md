# HANDOFF: status now

**2026-12-23 · New clean studio.** Everything old was left behind on purpose: test projects, old notes, old reference frames.

- Ready: blueprint method, engine, checks, one clean art library (142 cut-outs, 34 backgrounds), music, sounds, voice settings.
- Checker changed with the owner's yes: at least 10 kinds of text device (was 25); up to 60 % of objects may return with a reason (was 12 %).
- New opponent **Nadia Cole** is planned (`docs/CAST.md`). Her 7 images are not made yet (free, the owner makes them).
- Tested here: the pork video's cards compile, layout 0 errors, voice cost shows without paying.
- WAITS FOR THE OWNER: the checker still wants 4 NEW images per minute and 2 objects in half of the shots. A video that returns to its
  pictures on purpose needs fewer. Relax these two as well? (`MIN_NEW_PER_MIN`, `MIN_RICH_SHOT_SHARE` in `app/pro_gate.py`)
- First demo made (34 s, 1080p, no voice): `projects/demo-30s-forsaken`. Voice would cost 411 credits: waits for the owner's yes and verdict.
- STYLE (owner, 2026-12-23): match the look of the reference Christmas video as closely as possible (thick black lines, white people, flat
  coloured backgrounds, red villain, orange / black-box Montserrat text), only with OUR characters. "One Flame" was rejected.
  How: `projects/why-satan-stop-christmas/match/flat.py` (turns our cut-outs into that look) + `frames.py` (4 test frames). WAITS for the owner's OK.
- **FINISHED 2026-12-23: "Why Do Christians Celebrate Christmas If It's Not in the Bible?"** (11:04, 194 shots, Jonathon, movement 5.45, brightness 124, both inside the reference). `projects/why-celebrate-christmas/`; everything for the upload is in `Videos\Bible Finished Videos\Why Celebrate Christmas`. **Owner: FINAL (2026-12-23).** The owner uploads it. New devices in `Flat.tsx`: gift (paper layers), score, btn (subscribe / like). Best model folder for the next video.
- **FINISHED 2026-12-23: "Why Did God Create Lucifer If He Knew He Would Rebel?"** (8:20, 145 shots, Jonathon, first full film with the Excitement Kit) `projects/why-god-created-lucifer/`; upload files in `Videos\Bible Finished Videos\Why God Created Lucifer`. **Owner: FINAL (2026-12-23).** The owner uploads it. Movement 5.22, brightness 128, -14.6 LUFS. Master picture: the door. 17 text looks, 27 kinds of kit device.
- **EDITOR'S CHECKLIST (2026-12-24, locked):** first step after every script, `scripts/edit_checklist.py`, `docs/EDIT_CHECKLIST.md`, test: `tests/test_edit_checklist.py`. Not yet used in a real film.
- **CINEMA KIT (2026-12-24): 300 real-motion devices** (100, then 200 more on the owner's wish), `docs/CINEMA_KIT.md`. Check all: `scripts/cine_check.py`. Show reel of the 200: `projects/cinema-kit/reel200.py`. Demo with voice and music: `projects/cinema-demo` ("The whole Bible in 100 shots", 4:16, one device per sentence, on the word). Waits for the owner's verdict. Next films: cinema kit first.
- **1 MINUTE DEMO (2026-12-24): "Why Did Jesus Choose Peter If He Knew He'd Deny Him?"**, `projects/why-jesus-chose-peter`, 72 s, 28 shots, 23 different devices, made on the second PC. Test of the new rule "script first + maximum variety" (`CLAUDE.md`). Waits for the owner's verdict.
- **FILM 4 (2026-12-24): "Was Jesus Really Born on December 25? Luke Left a Clue"**, `projects/why-not-born-december-25`, 8:23, rendered, packed with `scripts/package_film.py`. Waits for the owner's OK. New: like/subscribe as a bet at 0:35.
- **PUBLIC + LINUX (2026-12-24):** the owner made the repo public so that Claude Code on the Muse AI Linux system needs only the link. `README.md` → `SETUP_LINUX.sh` → `MUSE_AI_HANDOFF.md`. Tested by GitHub on an empty Ubuntu (`.github/workflows/linux-setup-test.yml`). Key on Linux: `scripts/set_key.sh`.
- **NEW PC SETUP FIXED AND TESTED (2026-12-24):** `SETUP_NEW_PC.bat` installs all, builds the cast (`scripts/build_cast.py`), makes a test video (`scripts/selftest.py`). Tested in a fresh copy on this PC, not yet on another PC. Guide: `NEW_PC.md`.
- **VERSION 2 of two films (2026-12-23), WAIT for the owner's verdict:** `projects/why-god-created-lucifer-v2` (7:42, movement 5.18, brightness 128) and `projects/why-celebrate-christmas-v2` (9:46, movement 5.97, brightness 124). Full analysis, own devices, own Satan, Eleven v4 with emotion, speed 1.1. Files for the upload: `Videos\Bible Finished Videos\<film>\V2 NEW VOICE + NEW STYLE`. The first versions stay in the folder above. Film 1 (Why Satan Tried to Stop Christmas) stays in version 1.
- **OUR OWN STYLE LOCKED (owner, 2026-12-23):** 12 trademark devices + our 50 (`docs/OUR_DEVICES.md`), script analyser with gate (`docs/SCRIPT_ANALYSIS.md`), narration 1.1x, sounds duck. New films start from `projects/_template/`. Demos: `projects/signature-demo` (73 s), `projects/jonah-demo` (67 s, FINAL, first film made from an analysis; **owner: "perfect", speed and sound approved 2026-12-23**), reel of 50: `projects/signature-kit`.
- **EXCITEMENT KIT parts 1 to 3 locked (25 videos studied):** 17 text looks, 36 devices, 4 transitions. Guide with pictures: `docs/EXCITEMENT_KIT.md`; code: `engine/src/flat/Kit.tsx`, `Kit2.tsx`, `Kit3.tsx`; reel: `projects/excitement-kit/`.
- NEWEST FILE: `Why Satan Tried to Stop Christmas Before Jesus Was Born - NEW MUSIC.mp4` (the files without NEW MUSIC have the old, jumping music).
- **FINISHED 2026-12-23: "Why Satan Tried to Stop Christmas"** (YouTube title: "Why Satan Tried to Stop Christmas Before Jesus Was Born", thumbnail A snow globe) (10:43, 1080p, 197 shots, voice Jonathon, music redone as one calm flow): `projects/why-satan-stop-christmas/out/`, copy in
  `Videos\Bible Finished Videos`. Voice changed from David to Jonathon (owner picked it); **Owner: FINAL (2026-12-23).** Not uploaded by us; the owner uploads. PUBLISH.md + 3 thumbnails are ready. Measured: movement 4.4 (reference 5.3+), nothing still, brightness 111 (reference 122+), -14 LUFS.
  Method for the next video: `docs/MAKE_A_VIDEO.md`, "THE FLAT METHOD".
- Voice service is now ElevenChime (`app/elevenchime.py`, also makes images). Key window: `scripts/save_ec_key.py`. ElevenLabsOfficial fell back to a Free plan.
- **Next:** the owner gives a topic. A test blueprint exists: `docs/blueprints/why-did-god-strike-uzzah.md`.

## NOW (2026-12-24, late night): one checklist for everything, wide and tall
- 445 devices (300 cinema, 43 old, the rest our own and the kits). All 318 old catalogue entries are mapped (`data/old_devices.txt`, `edit_checklist.py --old`).
- Second filter `scripts/cross_check.py` (fit, pull, earned subscribe, real places, people, camera, rhythm). Shorts 9:16: `docs/SHORTS_9x16.md`.
- Test in both formats: `projects/format-test` (41 s, 0 credits). Tests: `tests/test_edit_checklist.py` (all OK).
- The render tool tries again with fewer windows when the graphics card is full.
- **GitHub sync by itself** (chat start: update, chat end: push): `scripts/sync.sh`, `.claude/settings.json`, test `tests/test_sync.sh`. Works for chats opened in the studio folder.
- **First Short made with it (2026-12-24):** `projects/short-no-innkeeper`, 48 s, 16 devices, cross-check 100/100, 903 voice credits. Waits for the owner's verdict. It promises "the wise men are next": the next Short is about the wise men.
- **FILM 5 (2026-12-24): "The Angel Said the Date Out Loud: Was Jesus Born on December 25?"**, `projects/december-25-the-night-heaven-said-it`, 14:53, 1080p, 261 shots, 198 different devices, cross-check 98/100, -14.4 LUFS, about 16,177 voice credits. Rendered, checked, packed in `Videos\Bible Finished Videos\The Angel Said the Date`. Waits for the owner's verdict. Thumbnails approved. Same question as film 4 (8:23): do not upload both close together. It ends with "why do Christians celebrate Christmas at all?": link that film on the end screen.
- **vidIQ pick for film 5 (2026-12-24):** title "Was Jesus REALLY Born on December 25? Both Sides Get It WRONG", thumbnails A WRONG DAY? (100), B NOT IN THE BIBLE (94), C NEVER SAID (87), folder `UPLOAD THESE 3 (vidIQ best)`. Method: `docs/LESSONS.md`.
- **PICTURE LIBRARY (2026-12-25):** 245 finished pictures in `library/cast` (148 people, 49 things, 48 places), `scripts/cast_library.py save | use | find`; `build_cast.py` now only copies them. In 4K: GitHub release `pictures-4k`.
- **UPLOAD PACK of film 5, final texts and thumbnails (2026-12-25):** `projects/december-25-the-night-heaven-said-it/upload/`.
- **RENDERED FILMS ARE GONE from this PC (found 2026-12-25):** `Videos\Bible Finished Videos` and every `projects/*/out` were emptied on 25 December at 01:11, not by a Claude session. All sources are here; `render.sh` makes a film again (film 5: about 13 minutes). Ask the owner before rendering.
- **Newest thumbnail for film 5 (replaces the ones below):** "NOT HIS BIRTHDAY?" redrawn by the ChatGPT model through vidIQ (`thumbnails/gptx/b.jpg` main, `a.jpg` test B).
- **Owner's thumbnail for film 5:** "HIS REAL BIRTHDAY?" with tree, lights, snow, gifts, Santa hat (scene 18 in `epic_html.py`, vidIQ 89; test B scene 19, 91). Upload folder: `Videos\Bible Finished Videos\00 FINAL - UPLOAD THIS`. This replaces the thumbnail pick above.
- **6 controversial title + thumbnail pairs** for film 5 (scenes 11 to 16 in `epic_html.py`); main title now: "December 25 Is NOT in the Bible. So Who Put Jesus' Birthday There?" Waits for the owner's pick.
- **10 more thumbnails in the reference channel's look** for film 5: `projects/_template/thumbnails/epic_html.py` (newest wish, waits for the verdict).
- **Thumbnails: 10 shocking ones in 10 art styles** (owner's newest wish): `projects/_template/thumbnails/shock.py`. Title of film 5 is now "The Bible NEVER Says December 25. An Angel Said THIS Instead".
- New tools: `scripts/patch_film.py` (draws only some shots again and puts them into the finished film), `sheets.py` in the template (3 moments of every shot).
- **UPLOAD PACK of film 6 (owner's wish, 2026-12-26):** `projects/why-christians-wear-a-cross/upload/`: title "Why Do Christians Wear a Cross? Jesus NEVER Said to Wear It" (vidIQ 95), 6 new thumbnails with Jesus and the cross locket (`thumbnails/gpt2.py`), new tags. The video itself is on the laptop.
- **FILM 6 (2026-12-26): "Why Do Christians Wear a Cross If the Bible Never Tells Them To?"**, `projects/why-christians-wear-a-cross`, 19:29, 347 shots, 271 different devices, 53 new pictures (0 credits), 20,386 voice credits. Thumbnails: `thumbnails/1_idol.jpg` (main), `2_notbible.jpg`, `4_rome.jpg`. Texts: `seo/`. The film promises the next one: why did Jesus cry "My God, why have you forsaken me?". All 4K pictures of the release are now on this PC too: `export/cast_4k`. With a black disclaimer page in front (19:37 in all). RENDERED 2026-12-26 and packed in `Videos\Bible Finished Videos\Why Do Christians Wear a Cross` on the laptop. Waits for the owner's verdict.
- **FILM 7 (2026-12-26): "Why Doesn't God Just Destroy Satan?"**, `projects/why-doesnt-god-destroy-satan`, 18:12 with the 8 s black disclaimer page, 289 shots. Master picture: a red button. Upload folder `Videos\Bible Finished Videos\Why Doesnt God Just Destroy Satan`. Movement 3.76, brightness 91: stiller and darker than the reference. Waits for the owner's verdict.
- **FILM 8 (2026-12-26): "Why Will Jesus Tell Some Christians I Never Knew You?"**, `projects/why-i-never-knew-you`, 17:20, 281 shots, 32 new pictures, movement 3.86, brightness 112. Master picture: a door at night and a suitcase. Folder `...\Why Will Jesus Say I Never Knew You`. Waits for the owner's verdict.
- **FILM 9 (2026-12-26): "Why Do Some Christians Refuse Cremation?"**, `projects/why-refuse-cremation`, 16:32 with the disclaimer page, 249 shots, 32 new pictures, stronger camera moves (movement 4.14, brightness 119). Finished and packed: `...\Why Do Some Christians Refuse Cremation`. Waits for the owner's verdict. Master picture: a form with two boxes on a kitchen table and a closed letter. If `out/film_1080p.mp4` is missing: `bash scripts/finish_film.sh projects/why-refuse-cremation` goes on where it stopped.
- **FILM 10 (2026-12-26): "Why Did Jesus Call a Desperate Mother a Dog?"**, `projects/why-jesus-said-dog`, about 15:40, 221 shots, 29 new pictures. Master picture: the view from under a table. If `out/film_1080p.mp4` is missing: `bash scripts/finish_film.sh projects/why-jesus-said-dog`.
- **FILM 11 (2026-12-26): "Why Was Jesus Dead for Three Days, and Where Was He?"**, `projects/why-jesus-dead-three-days`, about 15:35, 212 shots, 31 new pictures. Master picture: a night watch with a lantern at the tomb, five doors. Best for Easter. If the film is missing: `bash scripts/finish_film.sh projects/why-jesus-dead-three-days`.
- **Next:** the verdict of film 5 and of the Short, then the wise men Short.

## Videos made before this studio (do not repeat their opening or main picture)
| Video | Main idea | Opening | Owner said |
|---|---|---|---|
| Why Did Jesus Pray to God If He Is God? | debate | montage | weak: too few objects, overlaps |
| Why Did God Forbid Tattoos? | debate | (template) | "same flow" |
| Why Did God Shorten Human Life From 900 Years to 80? | debate | (template) | no verdict noted |
| Why Did God Make Humans? (pilot) | creation | keyhole | "same style, boring, useless sounds" |
| Why Did God Hide Moses' Body? | cold case file | Moses from behind | sound and variety fixed in 3 rounds |
| Why Do Christians Celebrate Christmas...? | one present with 6 paper layers, a score MARK : ANNA | hiding an illegal dinner, Boston 1659 | approved, final |
| Why Satan Tried to Stop Christmas | a calendar with 7 doors, door 7 locked | "Silent night... but not silent for everyone" | approved, final |
| Why Do Christians Eat Pork? | one table through time, an empty plate | quote on screen | final verdict open |
