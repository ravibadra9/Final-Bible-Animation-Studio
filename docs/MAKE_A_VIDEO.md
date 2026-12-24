# Topic → video: the only pipeline

Python = `.venv\Scripts\python -X utf8 -I`. All files of a video live in `projects/<slug>/`. **ASK** = stop and wait for the owner.

## THE FLAT METHOD (owner's choice since 2026-12-23: use this one)
**Newest order (2026-12-23), wins over the older lines below:** copy `projects/_template/` to `projects/<slug>/` → `script.md` + `scripts/check_script.py` → **`scripts/edit_checklist.py` (`docs/EDIT_CHECKLIST.md`, FIRST step after the script, locked; the cross-check filter `docs/CROSS_CHECK.md` runs inside it; Short = `- Format: 9:16` in script.md, `docs/SHORTS_9x16.md`)** + **`docs/SCRIPT_ANALYSIS.md` (gate)** → `make_voice.py` (standing yes) → `newp.py` + `make_images.py` + `prep.py` → `align.py` (1.1x, pauses in `holds.json`) → `film.py` → `look.sh` / `sheet.sh`, look at every shot → `sound.json` + `film_sound.py` → `render.sh` → `check.sh`. For short tests put an empty file `demo` in the folder (skips the full-film variety gate).

Copy the folder `projects/why-celebrate-christmas` as the model (newest, best numbers). First change the project name inside `sheet.sh` and `render.sh`, or they work in the old folder. Steps 1 to 3 (blueprint, script, OK) stay as below, then:
1. `make_images.py`: people, things and backgrounds in our flat style (ElevenChime, 0 credits, 200 a day). The two style texts in it are the look. Then `prep.py sheet` and LOOK at `build/sheet.jpg`.
2. `make_voice.py`: Jonathon, one job per act (PAID, 1 credit per character: show the cost, wait for a yes). Never orders an act twice.
3. `align.py`: exact time of every word, a little slower (0.95), at least 0.5 s between lines, real silences (`HOLD`).
4. FIRST read `docs/EXCITEMENT_KIT.md` (locked: no repeating style; `scripts/variety.py` must pass). `film.py`: the film as shots. Times are words (`"24:bite"`). A new shot about every 3 seconds, a new thing inside it on the spoken word. Devices: calendar, check, count, map, photo, x, arrow, spot, flame, lights, clock, comment, qs, dawn, crack, line, panels, strings, verse pages.
5. `sheet.sh`: two moments of every shot on 7 pages. LOOK at all pages, fix, repeat. No text on faces.
6. `film_sound.py` (voice, ONE calm music flow in at most 4 long parts, see the locked music rule in `docs/OWNER_RULES.md`; sounds), then `render.sh` (1080p). No captions at the bottom (owner).
7. Spanish subtitles for YouTube (a separate file, not in the picture): write `subtitles/es.txt` (one natural Spanish line per spoken line), run `subtitles/make_srt.py`.

## The older pipeline (kept for its checks)
| # | Step | Result | Cost |
|---|---|---|---|
| 1 | **Read** `docs/STUDY_AND_BLUEPRINT.md`, `docs/OWNER_RULES.md`, `docs/LESSONS.md`. | | free |
| 2 | **Blueprint.** Fill Part C for the topic. Check every Bible verse. Example: `docs/blueprints/why-did-god-strike-uzzah.md`. **ASK:** show it short: main picture, person, colours, what returns, first 60 seconds. Also ask the length if it is not given. | `blueprint.md` | free |
| 3 | **Script.** One sentence per line, `=== ACT 1 — NAME ===`, cues `[[MOOD: warm]]`, `[[PILL: John 3:16]]`, `[[PAUSE]]`. About 165 words per minute. Format example: `brain/examples/script_example.md`. **ASK** for an OK. | `script.md` | free |
| 4 | **Meaning.** The real meaning of every sentence (`docs/MEANING_PASS.md`). | `meaning.json` | free |
| 5 | **Shot cards.** Turn the blueprint's beat table into cards (`docs/SHOT_CARD_FORMAT.md`). The idea comes from the blueprint; `docs/DEVICE_MENU.md` only tells how to draw it. Everything that returns gets a `reuse_reason`: what is different now. | `brain/3_shots.json`, `brain/4_assets.json` | free |
| 6 | **Compile and check:** `app/brain_compile.py projects/<slug>` → BRAIN GATE and PRO GATE pass. Then `app/planfile.py projects/<slug>/plan.json` → no ✗. Then `app/resolve.py projects/<slug> --settings app_settings.json` → layout 0 errors. Fix the cards, not the checks. | `plan.json` | free |
| 7 | **Images.** Use the library first. New ones: `docs/IMAGE_STYLE.md`, `docs/CAST.md`, then `app/prompt_pdf.py projects/<slug> 1`. **ASK** the owner to make them (give the PDF path). Then `app/assets_intake.py projects/<slug> <zip or folder>`, and set the facing of new people in `data/vg/facing.json`. | `assets/` | free |
| 8 | **Voice and sound.** `scripts/produce_paid.py projects/<slug>` only SHOWS the cost. **ASK.** After a yes run it again with `--yes`. Then step 6 `resolve` again. | `voice/`, mix | PAID |
| 9 | **Look at it yourself:** `app/brain_review.py projects/<slug>`. Look at every sheet. Do the final test in the blueprint (Step 9). List the faults, fix them. | `brain/review/` | free |
| 10 | **ASK to render.** `app/render.py projects/<slug> 720`, then `1080`. Then `scripts/render_qa.py <video>` (0 blanks) and `brain/measure_style.py <video>`. Never two renders at once. | `out/*.mp4` | free, slow |
| 11 | **Learn.** Owner's words → `docs/LESSONS.md`. Add the video to the list in `HANDOFF.md`. Commit and push. | | free |

**Numbers are a help, not the goal.** If a check passes but the picture has no reason, it is still wrong.
**Not in GitHub:** finished videos and the big voice file. Voice parts already paid for are kept in `cache/paid`, so they never cost twice.
