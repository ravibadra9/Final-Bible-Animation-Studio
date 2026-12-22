# Voice + pause rules — LOCKED (owner, 2026-12-09)

Measured on 18 test clips.

## 1. Voice
| Setting | Value | Why |
|---|---|---|
| Service | **ElevenLabsOfficial** (`tts_service: elevenlabsofficial`, `app/elofficial.py`) | owner: all voiceover from this service |
| Voice | **David — Engaging, Professional & Clear**, `EL:gSaBu1pZi4Eb56QGbOoS` (send this id unchanged) | closest to the competitor |
| Engine | **elpro** (Eleven Pro) | best match + fastest generation |
| Speed | **1.0** | 0.9 = 147 wpm (too slow); 1.0 = 177 wpm |
| Verses | same voice | |
| Music / SFX | existing library (`library/music`, `library/sfx`) — ElevenLabsOfficial has no music/SFX API | |

Result: **177 wpm, pauses 0.47 s, pitch 137 Hz, 13 semitones** vs competitor **176–186 wpm, 0.42–0.48 s, 139 Hz, 11–14 st**.

## 2. Pauses inside the voice (code: `app/voice.py` → `EO_PAUSE`, cannot be changed from Settings)
- Keep the natural pauses: median **0.45 s** (target), breaths **≤ 0.30 s untouched**, no pause longer than **0.9 s**.
- Never use the old 0.26-s tightening with this voice: it pushes David to 190 wpm and sounds rushed.

## 3. Held pauses in the plan (`pause_after`, checked by `app/planfile.py`, set by `app/director.py`)
| Moment | pause_after |
|---|---|
| Script cue `[[PAUSE]]` (a punch line, a shock) | **0.8 s** (planfile error if < 0.6) |
| The narrator asks the viewer to act ("comment…", "type 1 or 2", "tell me…", "pause the video", "lock in") | **≥ 1.0 s** (planfile note if less; the director adds it automatically) |
| A guess / quiz card | ≥ 1.0 s (director) |
| Any other scene | 0 (natural pause only) |
| Longest held pause (not the last scene) | **≤ 2.0 s** — more is dead air (planfile note) |
| Last scene (end card, choice, recap) | **≥ 3 s** (planfile error) |

## 4. Script
- Word budget = minutes × **175** (11 min ≈ 1,925 words).
- Punctuation drives the natural pauses: full stop = normal pause, comma = short breath, "…" or an em dash = slightly longer.
  Do not stack "..." to force long pauses — use `[[PAUSE]]` instead.
- No SSML / `<break>` tags: this API has no pause tags (only `speed`).

