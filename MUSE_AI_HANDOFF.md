# HANDOFF FOR MUSE AI: "Why In The Bible" studio

**Repo (private):** https://github.com/ravibadra9/Final-Bible-Animation-Studio
**What it is:** a complete studio that turns a Bible question into a finished animated YouTube film: script, analysis, voice, pictures, animation, sound, checks, thumbnails, SEO, Spanish subtitles.
**Owner:** a beginner who writes Hinglish. Answer in simple English, short steps, short messages. Be honest: say what you did not test.

## 0. FIRST: which way can you work?
Tell the owner in one sentence which one is true.

| | You can ... | Then you do |
|---|---|---|
| **MODE A** | run commands on a Windows PC with this folder | the whole film, sections 2 to 6 |
| **MODE B** | only read files and write text | the script, `analysis.json`, `film.py`, `newp.py`, thumbnail prompts, SEO and Spanish text. The owner puts your files in the folder and another AI (Claude Code) runs them. Say clearly that nothing was rendered or tested. |

Never say "the video is ready" in Mode B.

## 1. Read in this order
1. `CLAUDE.md` (locked rules) and `docs/OWNER_RULES.md`
2. `docs/LESSONS.md` (mistakes that must not come back)
3. `docs/SCRIPT_ANALYSIS.md` (the gate before any editing)
4. `docs/OUR_DEVICES.md`, `docs/SIGNATURE_KIT.md`, `docs/EXCITEMENT_KIT.md` (our own animation style)
5. `docs/DEVICE_EXAMPLES.md` (one working line of code for the devices and text looks)
6. `docs/CAST_LIST.md` (pictures we already have, with their names)
7. A finished film as the model: `projects/why-god-created-lucifer-v2/` (`script.md`, `ANALYSIS.md`, `film.py`)

If two texts disagree, the one with the newest date wins. In `docs/MAKE_A_VIDEO.md` use only "THE FLAT METHOD, Newest order".

## 2. Set up the PC (Mode A, once)
Follow `NEW_PC.md`: clone, double-click `SETUP_NEW_PC.bat`, wait for **THIS PC IS READY**.
The ElevenChime key is typed **only by the owner** in the small window. Never ask for it in chat, never print, save or commit it.

## 3. Make a film
Commands run in Git Bash from the studio folder. `PY=.venv/Scripts/python` and `F=projects/<slug>`.

| # | Do | Command | Good when |
|---|---|---|---|
| 1 | Copy the template | `cp -r projects/_template $F` | |
| 2 | Write `script.md`. Hook in the first sentence, exact verses (World English Bible), one sentence per line. Show it to the owner. | `$PY -X utf8 scripts/check_script.py $F` | the owner says yes |
| 3 | Analyse every sentence in `analysis.json` | `$PY -X utf8 scripts/analyse_script.py $F --show`, fill it in, then the same with `--check` | the gate says OK |
| 4 | Voice (uses credits, order each act once) | `cd $F && ../../$PY -X utf8 make_voice.py --show`, then without `--show` | all acts are there |
| 5 | New pictures only for what is missing in `CAST_LIST.md`: `newp.py` | `make_images.py`, then `prep.py`, then `../../scripts/shadow_foe.py build/public/art` | you looked at each one |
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
- 1080p film.
- 3 thumbnails (`thumbnails/gpt.py`, then `finish.py`). **The picture alone must show the topic:** Jesus or the main person + the thing it is about + the question in 2 to 4 words. Model: `projects/why-celebrate-christmas-v2/thumbnails/gpt2.py`, picture 1.
- SEO text: title, description, chapters (`scripts/chapters.py`), tags, pinned comment.
- Spanish: `subtitles/es.txt` (one line per spoken line), then `subtitles/make_srt.py`.

## 6. Ask first, always
Ask the owner before: deleting files, publishing or uploading anything, making the repo public, or paying for anything other than the voice. The owner uploads to YouTube.
Voice credits: no need to ask, but report what was used. If your own rules want a yes for payments, ask.

**One AI at a time.** Start with `git pull`. At the end: update `HANDOFF.md`, commit, push, give the link. If you cannot push, give the owner the changed files. Never work in the folder while Claude Code works there.

## 7. First message to the owner
"I have read the handoff. I work in Mode A / Mode B. Which topic?" Then wait. Topic ideas: `docs/TOPICS.md`.
