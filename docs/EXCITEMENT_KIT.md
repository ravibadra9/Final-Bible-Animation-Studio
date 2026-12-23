# THE EXCITEMENT KIT (locked by the owner's wish, 2026-12-23)

Owner: "tumhare style kaafi repeating hai, I want excited catchy editing". Studied: the 5 newest videos of Bible Animations (Christmas from Satan's
Perspective, Ocean's Perspective, Case Against God, Every Tree, God Came 8 Times): one frame every 10 s over the first 8 to 17 minutes of each, samples of the
rest, and 9 close looks (a frame every 0.7 to 2.4 s). Sound was not studied. We take the IDEA and draw our own version. Never their crown, their characters, logo or music.

## What they do that we did not
| Idea | Where | Our version |
|---|---|---|
| Text grows word by word in a stack; every line has another size, colour and entrance | Case 0:18 to 0:24 | `ST(...)` stack |
| A giant word slides in BEHIND people and text | Case 0:29 "TRUE?" | `GI(...)` giant |
| Real tick boxes, each ticked on the spoken word | Case 0:14, 0:45 | `D("boxes")` |
| Round picture medals; later they sit small in the corner as "where are we" | Case 0:33, God 0:13 | `D("medal", hud=time)` |
| A living scene flashes, loses colour, lies on a desk as a photo; notes and maps fall on top | Case 2:50 to 3:00, Ocean 23:35 | `D("desk", notes=[...])` |
| The scene was a film: audience heads in front | God 0:26 | `D("cinema")` |
| A map with stops, the camera flies from stop to stop | Ocean 0:33 | `D("journey", fly=[...])` |
| We look through someone's eyes, blinking | Christmas 0:00 | `D("lids")` |
| A glowing slanted line pushes one world away | Christmas 0:24 | `D("wipe")` |
| Squared paper world for explaining | Case 4:34, God 0:29 | fx `grid` |
| Word meaning between books | God 2:56 | text `define` |
| Wooden sign, handwriting | God 3:02, Case 2:52 | `sign`, `HA(...)`, `D("note")` |
| Crowd that fills the place behind one person | Case 4:37 | `D("crowd")` |
| The same place turns red / grey when the feeling changes | Ocean 5:00, God 18:00 | fx `grade` |
| Big blurred person in front, focus moves | God 1:52, Christmas 9:18 | layer `blur` + `kf` blur |
| Chapter card: dark figure, light behind, number comes last | Christmas 4:27 | text `chapter` |
Our own additions: `SL(...)` slam (one huge word at a time), `HO(...)` hollow word that fills with colour on the spoken word, typewriter, red hand-drawn ring,
transitions iris, whip, through, tear.

## Locked rules (checked by `scripts/variety.py`, `render.sh` refuses a film that fails)
1. The old look (orange title, red title, black box, quiet white) = at most 35 % of all texts. No single text look above 25 %. At least 7 looks per film.
2. A plain shot (one figure + one old title) at most 15 % of the shots.
3. Never 3 shots in a row built the same way. Never the same place + same build twice in a row.
4. One place at most 12 % of the shots.
5. Kit devices in at least 25 % of the shots.
6. The scene CHANGES into something (photo, film, medal, colour) more often than it is just cut.
7. Every device still needs a reason in the sentence. Variety is not decoration.
Model: `projects/why-god-created-lucifer/film.py`.
