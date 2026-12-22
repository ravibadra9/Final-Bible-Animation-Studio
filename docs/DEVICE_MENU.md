# DEVICE MENU: how the engine can draw an idea

**First the blueprint, then this menu.** The blueprint says WHAT to show and WHY. This page only says which move can draw it.
Descriptions of every ID: `docs/reference/DEVICE_CATALOG.md`. Engine fields: `docs/PLAN_FORMAT.md`. ⏳ = the engine cannot draw it yet.

**A shot is never just one device.** Every shot card combines:
**1 intent device** (what the sentence means) + **1 link** (LK: who looks at or holds what) + **2–3 motions** (T9) + **1 handover** into the next shot (T).

## 1. Intent → first choices
| Intent (the sentence is…) | First choices | Use when | Never when |
|---|---|---|---|
| **Hook** (first 5 s) | J2 word-by-word title · I28 flash→silhouette→colour · E2 keyhole open · C9 foreground silhouette | image + text inside 0.5 s; a mystery person or object | a still title on a plain background |
| **Mystery / question** | B8 question keyword · L58 line-blur checklist tease · L118 black silhouette inversion · J18 quiet thin question · I33 background darkens | a question the video will answer later (open loop) | the answer comes in the same sentence |
| **Reveal / twist** | B3 word swap in place · C7 object swap in place · B10 word shatters into its opposite · I6 big word slam · T4 same-spot flash morph | "but actually…", "not X but Y" | nothing was set up before it |
| **Contrast / debate** | L49 hemisphere split · E7 split + curved arrow · L112 centre-line duel · F7 two circles + labels · LK2 face-off | two sides, myth vs Bible, then vs now | three or more things (use a list) |
| **Choice / branch** | L86 lit stone archway (doors) · C8 branches grow · G10 dotted path from YOU | "either… or", a decision, two roads | no real choice is in the text |
| **List / steps** | G1 checklist · L48 hex trio · I15 list build · L103 stepped staircase · L93 proof pill waterfall | 3+ items, "first… then…" | 1–2 items (use contrast or a stack) |
| **Number / scale** | G3 counter · I10 count-up digits · J7 number ladder · L57 gauge meter · L94 threat scale lineup | a number that should hit hard; big vs small | an approximate or unimportant number |
| **Time / timeline** | L60 timeline rails · L61 aging tally · I10 count-up · clock (built-in) · L121 mirror wipe then↔now | years, eras, "before / after", waiting | no time idea in the sentence |
| **Place / journey** | J15 map card + route · L107 dotted map walk · F1 stop header · E4 travel transition | a city, a journey, "went to" | place names only mentioned in passing |
| **Verse / quote** | B15 verse card + yellow highlight · L72 halo + pill verse bar · F3 full-screen Bible page · L78 speech-pointer bubble · LK3 verse on a held scroll | the exact words matter | paraphrase (use a keyword) |
| **Define a word** | B16 dictionary card · F2 library word study · L120 word→symbol morph · L116 Hebrew parchment | Hebrew / Greek, "means…" | an English word anyone knows |
| **Cause → effect** | I21 curved arrow draws · L125 domino chain · J12 converging arrows · L76 phase-loop arrow | "because", "so", "leads to" | two unrelated facts |
| **Emotion / personal** | B14 YOU tag · L73 YOU head-hat pills · B19 emote icons · D1 orange-red wash · D5 sepia world · LK10 focus pick | speaking to the viewer, grief, fear, shame | doctrine explanation |
| **God's presence** | C5 crown peeking in from the edge · C6 aura · L66 light-beam pillar · L126 voice-synced aura halo · LK8 God high, people low | God acts or speaks (**God never a face**: light, crown symbol, hands) | every sentence that names God |
| **Villain / danger / judgment** | F9 red glow behind evil · B7 red keyword · LK1 watcher in foreground · T7 persistent dim watcher · L125 domino | Satan, sin, a threat building | a comedy beat |
| **Story action** | C1 slide in from the edge · H6 walking with step bounce · I18 pose change ghost dissolve · I30 blurred foreground layer · K12 fixed hero, background swaps | someone does something | a pure idea (use a symbol) |
| **Callback / answer / recap** | L71 hexagon bookend callback · LK6 anchor returns changed · J10 pictures swap in a fixed card · T5 match cut to the opening | answering an open loop, the ending | a first mention |
| **Engagement / CTA** | J19 subscribe UI mock · B14 YOU tag · J29 presenter holds up a card | about every 2 min, never in the first 30 s | an emotional peak |
| **Chapter / structure** | I32 big orange chapter number · L84 radial spotlight numeral · F1 stop header · chapter card + villain silhouette (Ref 11) | a new act | more than once per 60 s |

## 2. Links inside a shot (choose ≥ 1 for every shot with 2+ things)
LK1 watcher looks in · LK2 face-off · LK3 hands hold (prop or TEXT) · LK5 story symbol returns changed · LK6 anchor prop ·
LK7 same people, new world · LK8 high / low hierarchy · LK10 focus pick + text beside · arrow connector · set on one ground line.
⏳ LK4 figurines on a pedestal, LK9 hand only from the edge (art missing).

## 3. Handovers into the next shot (choose 1 per cut, or write why a clean cut is better)
| Handover | When the next shot… |
|---|---|
| **T1 layer bridge** (same layer, same xy, dissolve) | keeps the same subject in a new situation |
| **T5 graphic match cut** (same geometry, hard cut) | turns a symbol into reality, or reality into a symbol |
| **T4 same-spot flash morph** | replaces one person or thing with its answer or opposite |
| **T8 shape dissolve** (similar shape, same spot) | grows an idea into a thing (scroll → basin, clock → head) |
| **T7 dim watcher stays** | still has the same watcher (villain or presenter) |
| **T3 hero → backdrop** (`keys`) | keeps the last idea present behind the new one |
| **T2 panel wipe** (two bg with `clip` + `keys` clip) | one side wins or replaces the other |
| **clean hard cut** | starts a new rhetorical turn: change the colour world too (M6) |

## 4. Living hold (T9): pick 2–3 for every shot
camera push / pan / tilt · breathing scale on the hero (built in) · ambient particles (dust, embers, leaves, stars) ·
moving parts (clock hands, flowing light, waves, flames) · `tilt3d` wobble on a card · `float` on a symbol ·
a new beat every 1–2 s (T10 edge entrance, a text word, a pose swap).

## 5. Recipes that combine well (from the refs)
- **Debate turn:** L49 hemisphere split + LK2 face-off + B3 word swap, then a T4 flash into the answer.
- **Divine act:** LK8 light high + people looking up (LK1) + C6 aura + L126 halo, then a T1 bridge to the result.
- **Villain plan:** LK1 watcher back-view + LK5 metaphor board + F9 red glow + T7 watcher stays across 2–3 shots.
- **Word study:** B16 dictionary card + LK3 presenter holds the scroll + L120 word→symbol morph, then a T8 symbol → scene.
- **Ending:** LK6 all anchors return in a row + G1 ticks + T5 match cut to the opening shot's layout.
