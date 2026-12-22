# ElevenLabsOfficial voice service (added 2026-12-09)

A second voice service next to ai33pro. Music and sound effects always stay on ai33pro.
Client: `app/elofficial.py` · tests: `tests/test_elofficial.py` (offline) · pinned spec: `tests/fixtures/elevenlabsofficial_openapi.json`.

## Architecture
- **Single-owner desktop tool.** The Python app on this PC is the "server": the key never reaches a browser or a file
  that is shared. There is no web proxy and no other user, so no per-user ownership tables are needed.
- Endpoints used: `GET /v1/me`, `GET /v1/library`, `GET /v1/voices`, `GET /v1/history`, `POST /v1/tts` (always
  `async: true` in the pipeline), `GET /v1/tts/result/{task_id}`, and (client only, no button yet) `POST /v1/upload`,
  `POST /v1/clone`, `GET /v1/clone/status/{task_id}`. Carry / rename / delete are not used.
- The pipeline's never-pay-twice cache (`app/paidcache.py`) stores every task id before waiting, so a crash or a
  "still processing" timeout resumes polling the same task; paid POSTs are never retried automatically.
- Cache keys include `"service": "elevenlabsofficial"` + engine, so ai33 takes and these takes never mix, and all old
  ai33 voice caches stay valid.

## Where the key goes (private)
1. **Desktop:** Studio → Settings → *Voice service* → "ElevenLabsOfficial key" → paste → **Save & test**. It is stored in
   Windows Credential Manager (service `bible-explainer-studio`, name `elevenlabsofficial`), never in a file.
2. **Headless / other agent:** environment variable `ELEVENLABSOFFICIAL_API_KEY`, or that line in the git-ignored `.env`.
3. Optional `ELEVENLABSOFFICIAL_BASE_URL` (default `https://elevenlabsofficial.com`; keep it exactly like that).
Rotation: regenerate the key on the website, then paste the new one with Save & test. The old one stops working at once.

## Settings (app_settings.json)
`tts_service`: `ai33` | `elevenlabsofficial` · `eo_engine`: `el` | `elpro` | `hailuo` | `cartesia` (only engines that
`/v1/me` reports unlocked are offered) · `eo_speed`: 0.5–2.0 · `eo_narrator` / `eo_verse`: `{voice_id, name}` (voice_id
kept byte for byte, e.g. `EL:…`, `HL:…`).

## Limits and errors (handled in the client)
- Credits: integer or "unlimited" (any case) — never calculated locally; shown as the shared account balance.
- 1 credit per character, failed generations are not charged. Up to `chars_per_generation` characters per request
  (the pipeline sends ≤ 1,200-character chunks). Cartesia: Latin script only.
- GETs are retried on network errors, 429 (Retry-After), 502, 503 and edge blocks, capped at 3 tries / 90 s.
- A non-JSON error (e.g. "error code: 1010", Cloudflare) is an **edge block**, not a key/plan problem: the cf-ray is
  logged to `cache/elevenlabsofficial.log` (no secrets) and shown so it can be sent to support.
- No pronunciation dictionary in this API: hard names must be spelled for sound in the script if needed.

## Checks
- Offline: `.venv\Scripts\python -I -m unittest discover -s tests -v` (29 tests, no network, no paid calls).
- Live (free GETs only): `set EO_LIVE=1` then `.venv\Scripts\python -I -m unittest discover -s tests -p test_elofficial_live.py -v`.

## Manual check list
1. Settings → Save & test shows plan, credits, unlocked engines.
2. Voice service = ElevenLabsOfficial → Search → voices list (clones marked ★) → ▶ plays a preview → Use.
3. Studio step 3 shows the voice cost at 1 credit / character before anything is paid; after the voice, credits refresh.
4. Switch back to ai33pro: old cached voices are reused (0 credits).
