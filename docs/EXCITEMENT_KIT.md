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

# PART 2: the next 10 videos (studied 2026-12-23)
Old Testament part everyone hates · Slavery was God's genius idea · 2+ hours of character analysis · Why Israel killed thousands · Powers behind false gods (778K) ·
Entire ancient world · Noah's flood · Nephilim (576K) · Humans before Adam and Eve (2.6M) · Age of the earth. ("Meet the BA team" was skipped: no animation.)
How: 45 to 48 frames spread over each video; the first 8 minutes every 10 s for four of them; close looks (a frame every 1.2 to 2.6 s) in False gods,
Character analysis and Nephilim. Sound was not studied.

| Idea | Where | Our tool |
|---|---|---|
| **Top ranks shown with the NAME PIXELATED, so you must stay** | False gods 1:45 "RANK #3 ▒▒▒" | text `rank` with `clear`, text `pixel` |
| Key words of a verse hidden in pixels, opened one by one | Nephilim 2:25 | text `pixel` |
| Photos thrown on each other, one per idea, while the voice lists them | Character 0:12 to 0:28 | `pile` |
| A hand with a pen writes on paper | Character 2:34 | `pen` (picture `pr-pen-hand-01`) |
| Black screen, tiny white words, sparks: "look..." | Character 0:31 | text `whisper` |
| Glowing sign | False gods 0:00 | text `neon` |
| Weighing scale for two views | Ancient world 2:50, Humans 22:40 | `scale` |
| Numbered panels 1 2 3, wrong ones die | Slavery 16:00, Ancient world 70:50 | `three` (`out` = crossed) |
| Crowd heads in front of us, arms up | Nephilim 0:37, False gods 0:18 | `heads` |
| White light lines through black, big mystery words | Nephilim 0:27 | `laser` |
| Slanted slices, one world in each, one word over all | Nephilim 0:16 | `slices` |
| Same person stands still, the PLACE behind changes | Nephilim 0:52 to 0:58 | `swap` |
| Old TV with star rating | Character 3:18 | `tv` |
| Family tree / who belongs to whom | Nephilim 17:20 | `web` |
| Battlefield from above, blocks of soldiers move | False gods 0:24 | `armies` |
| Wall of many scenes, one is picked | Character 3:16 | `wall` |
| Giant blurred figure behind a tiny person; black figure in front | False gods 0:14, Character 0:44 | layer `blur`, layer `sil` |

## How to use them for curiosity (the real lesson)
- **Hide something early, open it late.** One `pixel` / `rank` secret in the first 60 seconds, opened in the last third.
- **List = `pile` or `three`**, never a plain list. **Doubt = `scale`. History = `swap`. Everything at once = `wall`.**
- After 3 loud shots one quiet one (`whisper`, black), then a hit.

## See them
`projects/excitement-kit/reel2.py` makes the show reel; `reel.sh reel2` renders it.
![Lucifer opening 1](kit/lucifer_opening_1.jpg)
![Lucifer opening 2](kit/lucifer_opening_2.jpg)
![Part 1 tools](kit/part1_tools.jpg)
![Part 2, page 1](kit/part2_1.jpg)
![Part 2, page 2](kit/part2_2.jpg)
![Part 2, page 3](kit/part2_3.jpg)

# PART 3: videos 17 to 26 (studied 2026-12-23)
King David dilemma · Crazy Jesus theory (683K) · God created a super human (Samson) · Real reason God allows suffering · Jonah paradox · Darkest book in the Bible (Judges) ·
Most underrated story · Secret meaning of Solomon · **Entire Bible, every book (2.1M)** · Temptation (659K).
How: 48 frames spread over every video, and the first 8 minutes every 10 s for all except David and Underrated story (Suffering: complete, every 10 s). No frame-by-frame look this time (the
video player did not run), so entrances and speeds here are our own. Sound was not studied.

| Idea | Where | Our tool |
|---|---|---|
| Headline strips, black and orange, slide in from both sides around a person | Jonah 0:10, 5:40, Samson 26:40 | text `banner` |
| Letter blocks spell a word, every letter opens its own meaning | Suffering 8:30 S-A-F-E | text `tiles` |
| Dictionary entry | Samson 4:10 "Naz·i·rite" | text `dict` |
| Cut-corner info strip low left | Solomon 5:00 | text `third` |
| Power meter fills or empties | Jesus theory 1:10 | `meter` (`bad=1`: full is red) |
| Coloured bar of the whole story, the current part jumps up | Entire Bible 0:00 | `timeline` |
| Padlock on the secret | Jonah 1:00 | `lock` |
| Huge ball of tangled string = the problem | Suffering 9:40 | `tangle` (`pull` unwinds it) |
| Distance line, the person walks the wrong way, miles count | Jonah 4:20, 5:10 | `ruler` |
| #1 to #4 chips around the hero, opened one by one | Suffering 0:10 | `chips` |
| Two circles that belong together | Temptation 2:10 | `venn` |
| Picture left, facts right, one more per sentence | Jonah 7:00 to 7:30 | `file` (case file, stamp at the end) |
| Second world grows out of a circle | Temptation 1:00 to 1:20 | `portal` |
| Falling code behind "SECRET" | Judges 0:50 | `rain` (our words fall, not numbers) |
| Arrows attack from all sides | Suffering 12:20 | `arrows` |
| Theatre curtain opens | Solomon 5:10 | `curtain` |
| Four chapters as a board, dark until reached | Jonah 1:10 | `board` |
| **Black figure with "?" for every coming story, opened when it starts** | Judges 0:40, 1:30 | `reveal` |

## The lesson of part 3
- **Show the whole map early (board, timeline, road), keep the parts dark, light them one by one.** The viewer sees how much is still coming.
- **One picture = one problem** (knot, lock, distance). Bring it back at the end: the knot unwinds, the lock falls.
- Their words are short: 1 to 4 per strip.

![Part 3, page 1](kit/part3_1.jpg)
![Part 3, page 2](kit/part3_2.jpg)
![Part 3, page 3](kit/part3_3.jpg)
![Part 3, page 4](kit/part3_4.jpg)
