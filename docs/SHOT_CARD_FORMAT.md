# Shot card format — `projects/<slug>/brain/3_shots.json` (written by the AI, compiled by `app/brain_compile.py` in B2)

The AI makes every creative choice here. The compiler only translates: it never picks a device, an asset or a position.
Example: `brain/examples/3_shots_example.json` (shots 6–8 of "Why Did God Make Humans?").

## File
```json
{"video": {"title": "...", "minutes": 1.0,
           "symbol": {"asset": "pr-story-mirror", "draw": "an oval hand mirror with a gold frame", "meaning": "made in His image = reflect Him"},
           "anchors": [{"asset": "pr-spade-01", "meaning": "work it, keep it"}],
           "worlds": {"c01": "COSMOS", "c02": "EDEN"}},
 "shots": [ <card>, <card>, ... ]}
```

## Card
| Field | Meaning | Compiles to |
|---|---|---|
| `shot` | number, in order | — |
| `sentences` | the exact sentence(s) of the script this shot covers. The first opens the shot; the others continue it (`cont`). | plan scenes (one per sentence) |
| `idea` | the editor's thought in one line (M1). Not the sentence again. | `notes` |
| `world`, `grade` | colour world (EDEN, PAPER, COSMOS, CURSE, GLORY, DESERT, EXILE) and grade (dark, night, sepia, bw) | scene `world`, `grade` |
| `camera` | `{"move": "push_in", "amount": 1.08}` or a crop `{"frame": {"x":0.5,"y":0.4,"zoom":1.4}}` | scene `camera` |
| `layers` | everything drawn, back to front (below) | scene `layers` |
| `texts` | `{"style", "text", "at": word, "on": layer id, or "pos": top-left / top-right / top-centre / centre / left / right / bottom / bottom-left / bottom-right / [x, y], "anim"}` + any style field (`strike_to`, `item_words`, `ref`, `highlight`, `tone`, `size`, `edge`…). `on` = text sits inside that object (T12; layout allows it) | `text_blocks` |
| `beats` | `[{"at": "sixth", "do": "DAY 6 stamp"}]`, the list of what lands on which word. The gate checks one beat every ≤ 2 s. | checked, not drawn |
| `alive` | 2–3 motions (T9), e.g. `["camera push", "dust motes", "beam flicker"]` | camera / motion / fx layers |
| `links` | `["lion looks_at beam", "presenter holds mirror"]` (LK) | `face`, `parent`, connectors |
| `handover` | `{"type": "T1", "keep": ["beam"]}` or `{"type": "cut", "reason": "new rhetorical turn"}` | next scene's layers and `transition_in` |
| `transition_in` | cut, dissolve, flash, defocus, iris, dip_black, slide_down | scene `transition_in` |
| `sfx` | `["hit@sixth", "whoosh@0"]` | scene `sfx` |
| `devices` | catalog ids used: `["date_stamp", "LK1", "T10"]` (for variety checks) | `qc` |

## Lessons from the first compile (brain-test, 2026-12-13)
- Background presences (God's light, watching animals, a crowd) get `"role": "mid"`; only real props are `support` (max 2 per scene).
- Keep a top light (height ≤ 0.22, feet ≤ 0.3) clear of a standing hero (height ≤ 0.6) and of wide titles (`quote_badge` is half the screen wide).
- A world or object that returns on purpose needs a `reuse_reason` in `brain/4_assets.json`; the light of God / a recurring presence = an anchor.
- `video.opening` must be on the opening menu and differ from older REAL videos (test / demo projects are ignored).
- No text style twice in a row; ≥ 8 different main text styles per video (pro gate).

## Layer
```json
{"id": "lion", "asset": "ch-lion-01", "pos": "left", "height": 0.42, "face": "right",
 "enter": "slide_l@sixth", "exit": "@image", "motion": "idle_bob",
 "holds": null, "state": "fill@image", "from_shot": null, "keys": []}
```
| Field | Values |
|---|---|
| `id` | a short name, used by links, `holds`, `on` and `keep` |
| `asset` | library id (check `library/` first) or a NEW id listed in `4_assets.md` with its prompt; `bg-builtin-*` / `fx-builtin-*` allowed |
| `pos` | named spot: `left` (0.25) · `centre` · `right` (0.75) · `far-left` (0.15) · `far-right` (0.85) · `top-centre` · `top-left` · `top-right` · `low-centre`, or `[x, feet_y]` |
| `role` | optional: `bg`, `hero`, `support`, `fg`, `fx` (by default: bg for `bg-*`, hero for the first character, support for the rest) |
| `enter` | `type@word`: cut, pop, slide_l, slide_r, slide_up, rise, drop, peek, fade, ghost, draw, grow |
| `motion` | none, idle_bob, sway, float, pulse, drift, shake, spin, **tick** (B3: a beat every 1.4 s: clocks, hearts), boat, walk_r, walk_l, cloud |
| `state` | `fill@word` (silhouette → colour) · `tint:#7A1E16@word` · `aura` · `ghost` · `silhouette` · `flip:asset@word` · `cross@word` |
| `holds` | the id of the holder (LK3); the compiler puts it in the hand and sets `parent`. The held prop enters WITH its holder (its own `enter` is ignored until B3 keys) |
| `from_shot` | the shot number this layer comes from: same asset, same xy (T1 / T5 bridge) |
| `keys` | ✅ B3 keyframes: `[{"at": "word", "pos": [0.16, 0.42], "height": 0.3, "alpha": 0.45, "rot": 0, "clip": [0, 1], "dur": 0.8}]`. Eased; the word may be in any sentence of the shot. A held prop follows its holder's keys. The next shot's `from_shot` starts where the keys ended. Uses: T3 hero → backdrop, T6 carried influence, a walk-in, a settle. |
| bg `enter` | a SECOND background with `"enter": "fade@word"` crossfades in UNDER the layers that stay (T1 inside one shot) |
| bg `clip` + `skew` + `keys` clip | panel / split screen; T2 panel wipe = two backgrounds `clip: [0,0.5]` and `[0.5,1]`, keys `clip: [0,1]` and `[1,1]` at the word |
