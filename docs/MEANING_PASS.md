# AI MEANING PASS — read every sentence like the Bible Animations editor (MANDATORY before the director)

Owner (2026-12-10): *"meaning ko samjhe ki sentence ki buniyaad kya hai"* — understand what each sentence is really
built on. A word often means something else than it looks: "let this **cup** pass" = the suffering of the cross, not a
clay cup; "one person wearing three **masks**" = the false idea of one actor playing three roles; "calling his own
**phone number**" = the absurdity of talking to yourself. Word rules cannot see this. **You (the AI agent) can.**

You write `projects/<slug>/meaning.json`. The director (`app/director.py`) follows it: the sentence type, the title
words, the device fields and EVERY prop come from your entry. `app/pro_gate.py` FAILS the plan if the file is missing,
a sentence has no entry, or the plan shows something you put in `avoid`.

## How to do it
1. Run the director once without the file, or read `projects/<slug>/plan.json` scenes: the sentence ids are `s001…`
   in script order (long lines are split; use the plan's `scenes[].text` to see the exact sentences).
2. Read the WHOLE script first (the argument, the story, the turns). Then, sentence by sentence, ask:
   - **What is this sentence really saying?** (its buniyaad — one short line in `core`)
   - **What kind of sentence is it?** (`type`, table below)
   - **Is a word figurative?** Write it in `fig` ("cup = the suffering of the cross") and put the literal thing in `avoid`.
   - **What picture carries THAT meaning?** 1–2 things in `show` (each will be a new image prompt; draw them so the
     meaning reads: "Jesus' hands gripping a rock, shadow of a cross on the ground" — not "a cup").
   - **Which words should the viewer read?** `title` (2–4 words, the idea), or `pair` / `items` for the device.
3. Save, run `python -I app/director.py projects/<slug>`, check the PRO GATE (it lists any `avoid` thing that leaked).

## Entry format
```json
{"version": 1, "by": "<agent name>", "sentences": [
  {"id": "s102", "starts": "\"My Father, if it is possible",
   "core": "Jesus asks to be spared the cross, then submits his will to the Father",
   "type": "VERSE", "fig": "cup = the suffering of the cross (God's judgement he will drink)",
   "avoid": ["cup"],
   "show": [{"thing": "cross shadow", "draw": "the long shadow of a wooden cross falling across a garden rock", "at": "cup"}],
   "title": "NOT MY WILL"}
]}
```
| field | meaning |
|---|---|
| `id`, `starts` | the sentence (`starts` = its first words, checked against the script) |
| `core` | what the sentence really says, ≤ 15 words |
| `type` | one of the types below |
| `fig` | figurative words and what they really mean (optional) |
| `avoid` | literal things that must NOT be drawn or written (checked by the gate) |
| `show` | 0–2 things to draw: `thing` (short name → prop id), `draw` (the image prompt idea), `at` (word it pops on), `label` (only if a caption helps) |
| `who` | optional: who stands on screen — a cast / Bible name, `presenter` or `none` (when a name in the line is NOT the speaker: Paul quoting "the Lord Jesus" → `"who": "Paul"`) |
| `title` | the words on screen (the idea, never a random word); for VERDICT / ASK the stamp word |
| `pair` | [A, B] for CAUSE (cause → effect), CORRECTION (wrong → right), CONTRAST (A vs B), DEFINE (term = meaning; add `"neg": true` for ≠) |
| `items` | 2–5 short items for LIST / OPTIONS / PARALLEL |
| `number` | for POINT (clue / reason number) and ASK ("type 1") |

## Story set (LK5, owner 2026-12-13) — one line for the whole video
Add at the top level: `"story": {"metaphor": "chess", "draw": "a carved ivory chess king piece on a checkered square"}`.
Pick ONE object that carries the whole video's idea (Satan's plan = chess, judgment = scales, slavery to sin = chain,
truth hidden = lamp, growth of faith = seed, choice = door, time running out = hourglass, or your own). The linker
(`app/linker.py`) shows it 3-6 times across the chapters, each time changed. See `docs/DEVICE_MENU.md §2`.

## Types and what the director shows
| type | when | screen |
|---|---|---|
| STORY | a story moment the picture tells | character pose + `show` props, **no title** |
| ANALOGY | a comparison picture ("like a man calling his own phone number") | the analogy drawn (`show`), title optional |
| CLAIM | a plain statement | `title` (the idea) + `show` symbol |
| QUESTION | a question to the viewer | question title (`title`) |
| CAUSE | because / so / that's why | branch: `pair[0]` → `pair[1]` |
| CORRECTION | "not X but Y", "wasn't X, it was Y" | word swap: `pair[0]` struck → `pair[1]` |
| CONTRAST | two sides held together | two lines: `pair` |
| DEFINE | X means Y / X is not Y | equation `pair[0]` = (≠) `pair[1]` |
| VERSE | a Bible quotation (speaker VERSE) | verse card (+ `show`, `avoid` for its figures) |
| QUOTE | someone's words inside a narrator line | quote badge: `title` = the quoted words |
| EMOTION | a feeling beat | quiet line `title` + mood |
| LIST / OPTIONS | 2–5 things / A, B, C choices | checklist: `items` |
| PARALLEL | short parallel lines ("Same God. Real relationship.") | lines built one by one: `items` |
| POINT | "Clue number one…" | number card: `number` + `title` |
| YEAR / WHEN | a year / a time or place jump | year slam / date stamp: `title` |
| PERSON / PLACE | introduces someone / somewhere | name card / painting (+ `title`) |
| NUMBER | an amount that matters | number device (the director reads the number) |
| VERDICT | a short judgement ("That's not acting.") | stamp: `title` |
| ASK | "type one / type Amen / comment" | what to type: `number` + `title`, or stamp `title` |
| DIAL | a character speaks (DANIEL: "…") | speech bubble / voice halo (`title` = the words to show) |
| CTA / HOOK / SUMMARY / GOD | subscribe ask / cold open / recap line / God speaks or acts | the director's own branches (+ `title`, `show`) |
| EVIDENCE | a claim backed by a reference | evidence card: `title` |

## Rules
- God never has a face: show light, a throne in light, a hand of light, words — never a man for the Father.
- Our presenter (teal robe) and cast keep their designs; `show` is for props and symbols, max 2 per sentence.
- **The director draws ONLY what you list** (it adds no props of its own: word guesses brought back misreadings like
  "lawyer" → stone tablets). Owner wants maximum props, so give **2 meaningful things for most sentences** — the gate
  fails when fewer than 50 % of shots carry 2 props. Each must carry the MEANING ("weaker than God" → a bent, cracked
  reed; "God came down" → a stairway of light coming down), never a random object from the words.
- Never a person-shaped prop (silhouette, figure, crowd member) next to the character who is already on screen: it reads
  as a second person. Show an object or a symbol instead.
- A vote / ask line still gets pictures of what is voted on. Only truly empty beats get `"show": []`.
- Never put a literal reading of a figure of speech in `show` ("heart" in "by heart", "cup" in "this cup").
