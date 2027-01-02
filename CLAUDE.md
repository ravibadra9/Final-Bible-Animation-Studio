# Final Bible Animation Studio: read this first

YouTube channel **"Why In The Bible"**. A topic goes in, a finished animated video comes out.

**The owner** is a beginner and writes Hinglish. Reply in simple English, short steps, short messages. Token cost matters: small reads,
small outputs.

## Start of every chat
1. The newest version comes by itself (no "GitHub sync" message? run `bash scripts/sync.sh start`). 2. Read `HANDOFF.md` ("Status now"). 3. If `.venv` or `engine/node_modules` is missing: Linux `bash SETUP_LINUX.sh`, Windows `NEW_PC.md`. 4. The exact commands of a film are in `MUSE_AI_HANDOFF.md` section 3 (for every AI).

## The owner gives a topic (or a script): start at once
Follow **`docs/MAKE_A_VIDEO.md`** step by step. Do not ask how to begin. Your first result is the **visual blueprint** (rooprekha).
No topic given? Suggest 3 from `docs/TOPICS.md`.

## Never without a clear yes from the owner
- anything paid except the voice (standing yes, see below) · publishing · deleting files
- Never type, print, save or commit an API key. Only the owner enters keys.

## Always
- Every picture has a WHY. The blueprint comes before any device, shot card or image prompt.
- Our own art and people only (`docs/CAST.md`). Never copy names, designs, logo or music from another channel. God never has a face.
- Check your own work and tell the owner the faults before they find them.
- New wish or complaint from the owner → one line in `docs/LESSONS.md` the same day.

## End of every work session
Update `HANDOFF.md`, run `.venv\Scripts\python -I scripts\make_handoff_pdf.py`, commit, `git push` (`scripts/sync.sh end` pushes what was forgotten). One PC at a time.

## Files
| File | What |
|---|---|
| `docs/MAKE_A_VIDEO.md` | the only pipeline |
| `docs/STUDY_AND_BLUEPRINT.md` | why and how great videos work + the blueprint form |
| `docs/OWNER_RULES.md` · `docs/LESSONS.md` | what the owner likes, dislikes, and past mistakes |
| `docs/EDIT_CHECKLIST.md` | **the first step after every script: plan all locked styles** |
| `docs/CINEMA_KIT.md` | **the 300 real-motion devices (use these first)** |
| `docs/CAST.md` · `docs/IMAGE_STYLE.md` | our people · how to write image prompts |
| `docs/SHOT_CARD_FORMAT.md` · `docs/DEVICE_MENU.md` · `docs/PLAN_FORMAT.md` | how the engine draws |
| `docs/MEANING_PASS.md` · `docs/VOICE_RULES.md` · `docs/TOPICS.md` | sentence meaning · voice · topic list |

**MUSIC, LOCKED (owner, 2026-12-23):** one calm flow. The same music for minutes, never a jump from sad to energetic. At most 4 parts in a film, each at least 1 minute, from soft tracks that belong together (tested chain: mystery → somber → warm; never epic or tension as a bed). 10-second blends, only at quiet story turns. Music about 21 dB under the voice; ducking gentle (3 dB, slow). No hard music stops; one soft dip at most. Model: `projects/why-satan-stop-christmas/film_sound.py` (it refuses a mix that breaks this). `scripts/music_match.py` shows which tracks fit together.

**VOICE COST, STANDING YES (owner, by voice, 2026-12-23):** use as many ElevenChime voice credits as a script needs; do NOT ask each time. Order every act once only, and report what was used afterwards. Do not stop for step-by-step permissions while making a video. Still ask before: deleting the owner's files, publishing anything, paying for anything other than voice.

**ANALYSIS FIRST, LOCKED (owner, 2026-12-23):** no editing before the script is analysed sentence by sentence: `docs/SCRIPT_ANALYSIS.md`, `scripts/analyse_script.py`. The render refuses a film without it.

**OUR OWN STYLE, LOCKED (owner, 2026-12-23):** `docs/OUR_DEVICES.md` (12 trademark devices + our 50 + the kit) and `docs/SIGNATURE_KIT.md`. The Why Window and the Truth Stamp are in every film. New films start from `projects/_template/` (shared tools: `scripts/filmlib.py`).

**VOICE AND SOUND, LOCKED (owner, 2026-12-23):** voice model Eleven v4 with the emotions of the analysis (Jonathon); check every word afterwards with `scripts/voice_words.py`; narration 1.1 times faster (`align.py` SLOW=1.1, final word of the owner), voice clearly on top: music 22.5 dB under it, sound effects go 6 dB down while he speaks and are full in the gaps.

**EDITING, LOCKED (owner, 2026-12-23): never repetitive.** Read `docs/EXCITEMENT_KIT.md` before writing shots. Use the kit (stack, giant, hollow, slam, hand, type, define, sign, chapter, pixel, rank, whisper, neon, tiles, banner, dict, third; medal, desk, cinema, journey, lids, wipe, boxes, crowd, note, ring, pile, pen, scale, three, heads, laser, slices, swap, tv, web, armies, wall, meter, timeline, lock, tangle, ruler, chips, venn, file, portal, rain, arrows, curtain, board, reveal; iris, whip, through, tear). `scripts/variety.py projects/<slug>` must say VARIETY OK before a render.

**SCRIPT FIRST + MAXIMUM VARIETY, LOCKED (owner, 2026-12-24):** (1) Voice stays Jonathon (settings above), never another voice. (2) The script decides the editing: every device is chosen from the meaning of its sentence, timed on the spoken word. (3) Inside that rule use as many DIFFERENT devices, text looks, colours and transitions as possible, so that it is catchy and keeps people watching. The gate wants different devices for at least 70 % of the sentences (up to 45). A device without a reason in the sentence is still wrong.

**EDITOR'S CHECKLIST FIRST, LOCKED (owner, 2026-12-24):** right after the script, before voice, pictures and shots, run `scripts/edit_checklist.py projects/<slug>` (guide: `docs/EDIT_CHECKLIST.md`). It goes through ALL locked styles (300 cinema devices, 146 others: our own, the kits and the WHOLE old collection, 17 text looks, 11 transitions, camera, light, sound) and plans every sentence: which style, when, why. Read the script and decide like a professional editor; the program only proposes. Nothing repetitive: the gate blocks the voice, the shots and the render until it says CHECKLIST OK.

**GITHUB BY ITSELF, LOCKED (owner, 2026-12-24):** when a chat starts, the repo is checked and updated first; when Claude finishes, changes of rules and files are pushed. `scripts/sync.sh` does it, started by `.claude/settings.json` (SessionStart and Stop). (1) No studio folder on this PC? `git clone https://github.com/ravibadra9/Final-Bible-Animation-Studio.git`, then `NEW_PC.md`. (2) No hooks (another AI, or a chat opened in another folder)? Run `bash scripts/sync.sh start` first and `bash scripts/sync.sh end` last. (3) The message says NOT pushed? Read the reason and solve it, never go around it: the repo is public. (4) A commit by hand with a clear text is still better. Test: `bash tests/test_sync.sh`.

**OLD + NEW, CROSS-CHECK, TWO FORMATS (owner, 2026-12-24):** (1) The whole old collection (318 entries, 43 devices with their own drawing) is in the checklist: `docs/OLD_DEVICES.md`. At least 12 % of the sentences use an old device (they explain), at least half a cinema device (they make us feel). (2) A second filter checks every plan and every finished film: `docs/CROSS_CHECK.md`. (3) Every film can be 16:9 or a Short 9:16: `docs/SHORTS_9x16.md`.

**CINEMA KIT, LOCKED (owner, 2026-12-24): the leading look of every new film.** 300 devices with real motion (rain, thunderstorm, fire, water, light that falls on our people): `docs/CINEMA_KIT.md` (meanings + one working line each), code `engine/src/flat/CineGL*.ts`. The older devices were not good enough for the owner: use them only as support (trademarks `window`, `truth`, `step` stay). At least half of the sentences use a cinema device (gate in `scripts/analyse_script.py`), chosen by meaning. Nature sounds: `amb_*` in `library/sfx`. Model: `projects/cinema-demo`.

**RENDER ON THE GRAPHICS CARD, LOCKED (owner, 2026-12-24):** every render goes through `scripts/render_gpu.py` (new `render.sh` does it). NVIDIA = `--gl=vulkan`, Intel = `--gl=angle` (this was used before without knowing it). Owner wished both cards together (`CARDS=both`): measured on the RTX 4050 + Intel UHD PC, it is SLOWER (600 frames: flat 25 s against 49 s, cinema 33 s against 96 s), so NVIDIA alone is the normal way. Another PC: measure again. **Full power (owner, 2026-12-26):** charger in, Chrome closed; the tool checks both, chooses the number of windows by free memory and keeps the PC awake.

**FREE SPACE, STANDING YES (owner, 2027-01-02):** as soon as a video is saved in the owner's folder (`D:\Bible Finished Videos`), delete the studio's own copy. `package_film.py` does it by itself (`scripts/free_space.py`; for a Short: copy it, then run `scripts/free_space.py projects/<slug>`). Only after a byte by byte check; paid voices, scripts, shots and pictures stay. The files in the owner's folder are deleted only when the owner says so.

**GITHUB, STANDING RULE (owner, 2026-12-23):** after every piece of work commit and push to the studio repo by yourself (PUBLIC since 2026-12-24: never commit keys, emails or private things), and end the message to the owner with the repo link (and the link of the most useful changed page).
