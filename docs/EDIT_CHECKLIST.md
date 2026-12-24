# THE EDITOR'S CHECKLIST: the first step after every script (LOCKED by the owner, 2026-12-24)
Owner: "when the editing begins, first understand the script, then a checklist runs: which visual style at which moment, which text style, everything that is locked, used together with a plan. A repetitive style is boring; the editing must be like a professional editor's."

## The order (nobody can skip it)
script → **CHECKLIST** → voice → pictures → word times → shots → sound → render. `make_voice.py`, `film.py` and `render.sh` stop when the checklist is not OK.

## How
1. `python scripts/edit_checklist.py projects/<slug>` writes `CHECKLIST.md`: for every sentence 4 fitting devices (the least used first), a text look, a transition, a camera move, the light.
2. **Read the script twice, then decide every sentence.** The program knows words, not meanings: its first idea is often wrong ("fell apart" is not a broken pot when a brave man gets afraid). Write in `analysis.json`: `device`, `meaning`, `feeling`, `shows`, `why`, `moves`, `sound`, and the head of the film. Change `look`, `trans`, `cam` in `checklist.json`. `--fill` only helps to start.
3. Run it again, then `--check` until it says **CHECKLIST OK**.
4. After `film.py`: `--built` compares the film with the plan.
`--list` shows every locked style and how often we used it. Take the ones with zero.

## What it checks
| Point | Limit |
|---|---|
| Understood | every sentence has meaning, feeling and a reason for its device |
| Real look | at least half of the sentences with a cinema device, at least 5 of the 6 families |
| Not the same family | never three fires, three waters ... in a row |
| Light | never four dark pictures in a row |
| Hook | the first 3 pictures: two cinema devices of different families; no film opens like another one |
| Fresh | at most 40 % of the devices were in the film before |
| Text looks | never the same twice in a row, none above 18 %, up to 12 different ones, text in 20 to 70 % of the sentences |
| Transitions | 25 to 70 % special ones, never the same twice in a row, at least 6 kinds |
| Camera | never the same three times in a row; `shake` only on a hit |
| Our trademarks | `window` and `truth` in every film, `step` once |
| Voice, sound, render | Jonathon, Eleven v4, 1.1x, music 22.5 dB under the voice, at most 4 music parts, graphics card |

Films made before 2026-12-24 are not checked. **Fix the plan, never the check.**

## New (2026-12-24, late)
- The whole old collection is in it (`--old` lists all 318 entries). At least 12 % of the sentences use an old device.
- A second filter looks again: `docs/CROSS_CHECK.md`.
- 16:9 and Shorts 9:16: `docs/SHORTS_9x16.md`.
