# SHORTS: the same studio in 9:16 (owner, 2026-12-24)
**Switch it on:** in `script.md` under AUTO-SETTINGS: `- Format: 9:16`. Everything else is the same: script, checklist, voice, shots, render. The picture is 1080 x 1920.
Example with both formats from the same code: `projects/format-test/film.py` (`FORMAT=tall python film.py` builds the tall one, without it the wide one).

- **Devices:** 328 draw themselves tall (285 cinema + 43 old). The checklist offers only these. Wide only: bigfish, bookopen, breadbreak, cardflip, crashzoom, cubeturn, deepfall, filmstrip, fireeyes, liquidmorph, newsprint, polaroid, projector, starword, upsidedown. All other devices would stand on a small wide stage in the tall picture (`fit=` size, `fy=` middle): only if there is no better one.
- **Places in pixels:** x 0 to 1080, y 0 to 1920. Words between y 150 and 1500 and x 90 to 990: below and on the right are YouTube's buttons.
- **Cinema devices:** people get smaller by themselves (`vh=` sets the height in %), long words shrink or break into two lines (`vx`, `vy` = place).
- **Length:** up to 58 s. One idea, one question, one answer. First sentence at most 16 words.
- **Subscribe:** once, after the answer, with a reason. The last sentence leads back to the first one (loop).
- `window` and `truth` are not needed in a Short.
