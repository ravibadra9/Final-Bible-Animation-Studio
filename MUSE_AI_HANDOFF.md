# HANDOFF: make videos with this studio (Claude Code on the Muse AI Linux system, or any other PC)

**First and last command of every chat (locked):** `bash scripts/sync.sh start` and `bash scripts/sync.sh end`. Claude Code does both by itself when the chat is opened in this folder.

**Repo:** https://github.com/ravibadra9/Final-Bible-Animation-Studio
**Owner:** a beginner who writes Hinglish. Answer in simple English, short steps, short messages. Be honest: say what you did not test.

## 0. The simple idea
The owner gives you this link and a topic. **You do everything yourself**, from the setup to the finished package. Do not stop to ask about small steps. Stop only when:
- the voice key is missing (the owner runs `bash scripts/set_key.sh` in a terminal; never in the chat),
- something from section 6 needs a yes,
- no topic was given: suggest 3 from `docs/TOPICS.md`.

Without the key you can still do the setup, script, analysis, SEO and Spanish text. New pictures, thumbnails and the voice need it. Never say "the video is ready" when nothing was rendered.

## 1. Read in this order
1. `CLAUDE.md` (locked rules) and `docs/OWNER_RULES.md`
2. `docs/LESSONS.md` (mistakes that must not come back)
3. `docs/SCRIPT_ANALYSIS.md` (the gate before any editing)
4. **`docs/CINEMA_KIT.md` (300 real-motion devices, use these first)**, then `docs/OUR_DEVICES.md`, `docs/SIGNATURE_KIT.md`, `docs/EXCITEMENT_KIT.md` (our own animation style)
5. `docs/DEVICE_EXAMPLES.md` (one working line of code for the devices and text looks)
6. `docs/CAST_LIST.md` (pictures we already have, with their names)
7. A finished film as the model: `projects/why-god-created-lucifer-v2/` (`script.md`, `ANALYSIS.md`, `film.py`)

If two texts disagree, the one with the newest date wins. In `docs/MAKE_A_VIDEO.md` use only "THE FLAT METHOD, Newest order".

## 2. Set up (once)
- **Linux:** `bash SETUP_LINUX.sh` (5 to 20 minutes, run it in the background). In every new terminal: `source .venv/bin/activate`.
- **Windows:** `NEW_PC.md`.

It must end with **THIS PC IS READY**. Test again at any time: `python -X utf8 scripts/selftest.py`.
On Linux `.venv/Scripts/python` works too (it is a link), so every command in our notes is the same.
Server without a graphics card: rendering is slow. Run it in the background and be patient. If the computer runs out of memory, render with fewer browsers: `CONC=2 bash $F/render.sh`.

## 3. Make a film
Commands run in bash (Windows: Git Bash) from the studio folder. `PY=.venv/Scripts/python` and `F=projects/<slug>`.

| # | Do | Command | Good when |
|---|---|---|---|
| 1 | Copy the template | `cp -r projects/_template $F` | |
| 2 | Write `script.md`. Hook in the first sentence, exact verses (World English Bible), one sentence per line. Send it to the owner and go on; change it if they answer. | `$PY -X utf8 scripts/check_script.py $F` | all verses exact |
| 3 | **Editor's checklist, first step after the script** (`docs/EDIT_CHECKLIST.md`), and the analysis of every sentence in `analysis.json` | `$PY -X utf8 scripts/edit_checklist.py $F`, decide every sentence, run it again, then `--check` | CHECKLIST OK |
| 4 | Voice (uses credits, order each act once) | `cd $F && ../../$PY -X utf8 make_voice.py --show`, then without `--show` | all acts are there |
| 5 | First look in `library/cast_sheets/`. New pictures only for what is missing there and in `CAST_LIST.md`: `newp.py` | `make_images.py`, then `prep.py`, then `../../scripts/shadow_foe.py build/public/art` | you looked at each one |
| 6 | Time of every word | `align.py`, then from the studio folder `scripts/voice_words.py $F` and `scripts/voice_check.py $F` | no word is missing |
| 7 | Animation in `film.py` | `film.py`, then `scripts/check_words.py $F` | no unknown word or picture |
| 8 | Look at every shot | `bash $F/sheet.sh`, open `build/check_*.jpg`; movement: `bash $F/look.sh` | nothing cut off, no text on faces |
| 9 | Sound | `sound.json`, then `film_sound.py` | music is one calm flow |
| 10 | Render (slow, run in the background) | `bash $F/render.sh` | analysis gate and VARIETY OK |
| 11 | Check the film | `bash $F/check.sh` and `$PY brain/measure_style.py $F/out/film_1080p.mp4` | no black or frozen parts, about -14 LUFS |
| 12 | Package | section 5 | |

Fix the film, never the check.

## 4. Rules that are locked
- **Voice:** Jonathon, Eleven v4 with emotion tags, speed 1.1. Already set in the template. Do not change it.
- **Sound:** voice clearly on top, music 22.5 dB under it, sounds go down while he speaks. At most 4 long music parts, soft blends.
- **Style:** our own devices. The Why Window and the Truth Stamp are in every film. Never the same text look or shot build again and again.
- **God is never a face:** only hands of light. Jesus only as Jesus. Satan is our violet shadow (use `foe-*` after `shadow_foe.py`; `foe-hand` is still red, avoid it).
- **No captions at the bottom.** Spanish subtitles are a separate file.
- **Never copy** characters, logo, music or names of another channel.
- **Honest Bible:** exact verses, and say it when the Bible does not tell us.
- **No Christmas things** (snow, tree, Mark and Anna) in other films.

## 5. Package for the owner
`scripts/package_film.py projects/<slug> "Folder name" File_Name thumb1.jpg,thumb2.jpg,thumb3.jpg` makes the folder and the ZIP in `D:\Bible Finished Videos` (owner, 2026-12-27: C is full; on a PC without that folder: `Videos/Bible Finished Videos`). Tell the owner the full path.
- 1080p film.
- 3 thumbnails (`thumbnails/gpt.py`, then `finish.py`). **The picture alone must show the topic:** Jesus or the main person + the thing it is about + the question in 2 to 4 words. Model: `projects/why-celebrate-christmas-v2/thumbnails/gpt2.py`, picture 1.
- SEO text: title, description, chapters (`scripts/chapters.py`), tags, pinned comment.
- Spanish: `subtitles/es.txt` (one line per spoken line), then `subtitles/make_srt.py`.

## 6. Ask first, always
Ask the owner before: deleting files, publishing or uploading anything, or paying for anything other than the voice. The owner uploads to YouTube.
Voice credits: no need to ask, but report what was used. If your own rules want a yes for payments, ask.

**One AI at a time.** Start with `git pull`. At the end: update `HANDOFF.md`, commit, push, give the link. No GitHub sign-in on this system? Do not ask for a token in the chat: keep the commit there and tell the owner. The repo is public: never commit keys, emails or private papers.

## 7. First message to the owner
"The studio is ready on this system. I start with: <topic>." Then work. Report short: script, voice, first look at the shots, finished.
