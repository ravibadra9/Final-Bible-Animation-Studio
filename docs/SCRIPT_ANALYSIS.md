# SCRIPT ANALYSIS: before any editing (LOCKED by the owner, 2026-12-23)
Owner: "read the script, analyse which visual style is needed, which one on which sentence ... only after the detailed analysis the editing starts."

0. **Run `scripts/edit_checklist.py` first** (`docs/EDIT_CHECKLIST.md`): it proposes devices, text looks, transitions and camera for every sentence.
1. **Read the whole script twice.** First as a viewer, then as an editor. Decide the film: one line, master picture, the secret (hidden where, opened where), feeling curve, colours, speed.
2. `python scripts/analyse_script.py projects/<slug> --show` finds signals in every sentence (question, quote, contrast, number, storm, prayer ...) and gives 6 device ideas each.
3. **The AI decides, not the program.** In `analysis.json` every sentence gets: `meaning` · `feeling` · `shows` (what we see) · `device` ("=" when the shot before goes on, "a + b" for two) · `why` (why this device for this sentence) · `moves` (how it moves, when) · `sound`.
   Take the idea that shows the MEANING with the sound off. The first idea of the list is often not the best one.
4. `python scripts/analyse_script.py projects/<slug>` writes `ANALYSIS.md` (the table for the owner). `--check` is the gate.
5. Only then `film.py`. `render.sh` refuses a film whose analysis is missing, empty, repetitive, or not really built.

Questions for every sentence: What must the viewer FEEL? What is the one thing to see? Would I understand it without sound? Did we show it like this before? Does it move at the exact word?
Example: `projects/jonah-demo/ANALYSIS.md`.
