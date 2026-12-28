# SHORTS: the same studio in 9:16 (owner, 2026-12-24)
**Switch it on:** in `script.md` under AUTO-SETTINGS: `- Format: 9:16`. Everything else is the same: script, checklist, voice, shots, render. The picture is 1080 x 1920.
Example with both formats from the same code: `projects/format-test/film.py` (`FORMAT=tall python film.py` builds the tall one, without it the wide one).

- **Devices:** 328 draw themselves tall (285 cinema + 43 old). The checklist offers only these. Wide only: bigfish, bookopen, breadbreak, cardflip, crashzoom, cubeturn, deepfall, filmstrip, fireeyes, liquidmorph, newsprint, polaroid, projector, starword, upsidedown. All other devices would stand on a small wide stage in the tall picture (`fit=` size, `fy=` middle): only if there is no better one.
- **Places in pixels:** x 0 to 1080, y 0 to 1920. Words between y 150 and 1500 and x 90 to 990: below and on the right are YouTube's buttons.
- **Cinema devices:** people get smaller by themselves (`vh=` sets the height in %), long words shrink or break into two lines (`vx`, `vy` = place).
- **Length:** 35 to 50 s (owner's plan, 2026-12-28). One idea, one question, one answer. First sentence at most 16 words.
- **Subscribe:** once, after the answer, with a reason. The last sentence leads back to the first one (loop).
- `window` and `truth` are not needed in a Short.

- **Before the script: look into the plan** which Short comes next. Promise only a next Short that is really planned.
- **Too long after the voice is made?** Cut whole sentences out of `voice/act1.wav` with the word times (no new credits), then change `script.md`, `build/lines.json`, `decide.py` and `film.py` in the same way.
- Groups of people need `h` 33 or less, or the outer ones are cut off. "Three" must show three.
- Title: search words first, 40 to 55 letters, one hashtag. Finished Shorts go to `D:\Bible Finished Videos\SHORTS\<name>`.
- **Every Short gets a 9:16 cover (owner, 2026-12-28):** `covers.json` + `scripts/short_cover.py projects/<slug>` -> into the upload folder as `COVER_9x16.jpg`, always 1080 x 1920 (owner). The words on it must be true.
- **Short out of a film:** `voice_from_film.py` (model: `projects/short-satan-permission`) cuts the sentences out of the paid film voice and orders only the new beginning and end.
- Bible page: `y` 600 or more, or the logo lies on the first line. Text `GI` (giant) stands BEHIND: the cinema device needs `z="back"`.
