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
- VIDEO IN WORK: `projects/why-satan-stop-christmas` "Why Satan Tried to Stop Christmas". Style OK, script OK (owner). Opening test (34 s) made:
  `opening.py` (scenes) -> `engine/src/flat` (new scene player for this style) -> `build/OPENING_TEST_1080p.mp4`. WAITS for the owner's verdict.
- Images: `make_images.py` (ElevenChime, 0 credits) -> `new/` -> `prep.py` (cuts them out). 44 made; redo `ch-foe-small-01` (shows two figures).
- NEXT: Acts 1 to 9 as scenes like `opening.py`; more movement (measured 2.6, target 5): walking, arm moves, more layers. Calendar with 7 doors still to draw.
- VOICE: David WORKS on ElevenChime (test 2026-12-23, `voice/test_david.wav`, model eleven_multilingual_v2, pitch 137 vs 139 in the pork video). A job can take 2+ minutes.
  Full voice = 9,361 characters = 9,361 credits: waits for the owner's yes.
- Voice service is now ElevenChime (`app/elevenchime.py`, also makes images). Key window: `scripts/save_ec_key.py`. ElevenLabsOfficial fell back to a Free plan.
- **Next:** the owner gives a topic. A test blueprint exists: `docs/blueprints/why-did-god-strike-uzzah.md`.

## Videos made before this studio (do not repeat their opening or main picture)
| Video | Main idea | Opening | Owner said |
|---|---|---|---|
| Why Did Jesus Pray to God If He Is God? | debate | montage | weak: too few objects, overlaps |
| Why Did God Forbid Tattoos? | debate | (template) | "same flow" |
| Why Did God Shorten Human Life From 900 Years to 80? | debate | (template) | no verdict noted |
| Why Did God Make Humans? (pilot) | creation | keyhole | "same style, boring, useless sounds" |
| Why Did God Hide Moses' Body? | cold case file | Moses from behind | sound and variety fixed in 3 rounds |
| Why Do Christians Eat Pork? | one table through time, an empty plate | quote on screen | final verdict open |
