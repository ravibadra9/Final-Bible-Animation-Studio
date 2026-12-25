# What the owner wants (collected 2 to 23 December 2026)

**Story and picture**
- A visual outline first, with the reason for every picture. Not decoration, not "the same flow" in every video.
- The first 3 minutes must be so strong that people subscribe. Three open questions in the first 3 minutes.
- Understand the sentence, not its words ("this cup" = suffering, never a clay cup).
- Many meaningful objects that relate to each other. No stickers. No single object alone for 20–30 seconds.
- Never more than about 15 seconds on one painting without a real change.
- Verses always complete, never cut with "…". Quotes checked against the Bible text.
- No two videos open the same way. About one viewer question every 2 minutes, never in the first 30 seconds, never crammed.

**Excited, catchy editing (2026-12-23):** never the same text look or the same build again and again. Rules and tools: `docs/EXCITEMENT_KIT.md`, checked by `scripts/variety.py`.

**GITHUB, STANDING RULE (owner, 2026-12-23):** after every piece of work commit and push to the studio repo by yourself (PUBLIC since 2026-12-24), and end the message to the owner with the repo link (and the link of the most useful changed page).

**Clean frame**
- Nothing outside the frame. No overlaps. No text on faces. People look at the thing they talk about.
- Default: hero left, text right, but change it. Top text at y 0.21 or lower. The hero is on screen from the first frame of a shot.
- Titles in Lilita One, quiet text in Baloo 2. Cross-out = bold red X.
- Logo: top right only, 16 % wide, 65 % visible.

**Sound**
- Voice: Jonathon, ElevenChime (since 2026-12-23), natural pauses. Loud and clear.
- **MUSIC, LOCKED (owner, 2026-12-23):** one calm flow. The same music for minutes, never a jump from sad to energetic. At most 4 parts in a film, each at least 1 minute, from soft tracks that belong together (tested chain: mystery → somber → warm; never epic or tension as a bed). 10-second blends, only at quiet story turns. Music about 19 dB under the voice; ducking gentle (3 dB, slow). No hard music stops; one soft dip at most. Model: `projects/why-satan-stop-christmas/film_sound.py` (it refuses a mix that breaks this). `scripts/music_match.py` shows which tracks fit together.
- (older wording) One soft warm music bed, far under the voice. Every sound has a meaning. No repeated "bomb" on cuts. Deep boom at most 3 times.
- The owner's last chosen mix is saved in `app_settings.json`.

**Never again:** shofar logo · echo trails · black blob silhouettes · rows of objects with label boxes · generic pops · childish cartoon people ·
rendering without asking.

**VOICE COST, STANDING YES (owner, by voice, 2026-12-23):** use as many ElevenChime voice credits as a script needs; do NOT ask each time. Order every act once only, and report what was used afterwards. Do not stop for step-by-step permissions while making a video. Still ask before: deleting the owner's files, publishing anything, paying for anything other than voice.

**Working style:** simple English, short · report the voice cost afterwards · find your own mistakes first.

**2026-12-24, LOCKED:** at the start of a chat first check GitHub and update (or clone); at the end changes are pushed. Both automatic: `scripts/sync.sh`.

**2026-12-24, LOCKED:** after the script the editor's checklist runs first: which visual style, text style, everything that is locked, at which moment, all planned together. A repetitive style is boring; edit like a professional (`docs/EDIT_CHECKLIST.md`).

**2026-12-24, LOCKED:** the picture must feel REAL: rain, thunderstorm, fire, water, light, always in motion (`docs/CINEMA_KIT.md`, 300 devices, the leading look). The flat look alone is "nothing special". · Always render on the graphics card (`scripts/render_gpu.py`). · A demo needs voice and music too, silent reels are no fun to watch.

**2026-12-24, LOCKED:** voice = Jonathon, always · the script decides the editing (meaning first, timed on the word) · as many different devices and variations as possible, catchy and engaging. Gate: different devices for at least 70 % of the sentences (up to 45).

**2026-12-23, LOCKED:** (1) our own style: trademark devices + our 50. (2) First a detailed script analysis, then editing. (3) Narration 1.1x (final), voice louder than everything, sounds duck under the voice. (4) Always more variation.

- **Thumbnails (owner, 2026-12-24, newest word):** SHOCKING, in the colourful look with real skin colours, 10 ideas in 10 different art styles, plus a shocking title and SEO pack. Shocking, but true to the film. Model: `projects/_template/thumbnails/shock.py`. The white film look (`gpt.py`) stays as a second choice.
- **Thumbnails in the reference channel's look (owner, 2026-12-24, newest word):** one strong colour world, something giant against something tiny, our pale line figures, white words + orange words in a black box, a curved arrow. Always about the film's own topic, Christmas visible, shocking but true. Model: `projects/_template/thumbnails/epic_html.py` (our own art, 0 credits, no daily image limit). Never their mascot or characters.
- **Controversial titles and thumbnails (owner, 2026-12-24):** every title has its own thumbnail; a question that people argue about (pagan? banned? should we celebrate?), which the film really answers. Never a claim the film does not prove.
- **No empty thumbnails (owner, 2026-12-24):** fill the picture, and the theme (Christmas: tree, lights, snow, gifts) must be seen at once. Keep numbers readable: a small red X beside the number, not across it.
- **Pictures are made once (owner, 2026-12-25):** every finished cut-out and background is in `library/cast` on GitHub. Look there first: `scripts/cast_library.py find <word>`, sheets in `library/cast_sheets/`. Order a new picture only when nothing fits. New ones are saved by themselves (`sync.sh`). 4K versions (transparent + green screen): release `pictures-4k`, made by `scripts/cast_4k.py` and `scripts/release_4k.py`; run both after new pictures.
