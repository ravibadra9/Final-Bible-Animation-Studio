"""Voice step: plan -> voice chunks (ai33pro, through the never-pay-twice cache) -> local pause tightening ->
local word alignment (faster-whisper, free) -> one voice track with exact per-scene word times.

Writes  <project>/voice/voice.wav   and   <project>/voice/words.json  =
  {"scenes": {sid: [[word, start, end], ...] (seconds from the scene start)},
   "scene_start": {sid: s}, "scene_len": {sid: s}, "total": s}
Word lists use the same tokenizer as resolve.py, so word anchors in the plan resolve to the right word."""
import difflib, hashlib, json, re, sys, wave
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import voice_tools as vt  # noqa: E402
from resolve import words_of  # noqa: E402

CREDITS_PER_CHAR = 1.12   # measured 2026-12-03: 390 credits / 349 chars without ai33's transcript
EO_CREDITS_PER_CHAR = 1.0  # ElevenLabsOfficial: 1 credit per character, failed generations not charged
EO = "elevenlabsofficial"
EC = "elevenchime"  # owner 2026-12-23: app/elevenchime.py, 1 credit per character
EO_PAUSE = {"target_median": 0.45, "keep_short": 0.30, "max_pause": 0.90}
MAX_CHARS = 1200          # chunk size: small enough that one edit re-makes little, big enough for natural flow
SR = vt.SR


def norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def is_eo(st):
    """Settings "tts_service": "ai33" (default) or "elevenlabsofficial" (app/elofficial.py)."""
    return st.get("tts_service") in (EO, EC)


def is_ec(st):
    return st.get("tts_service") == EC


def svc(st):
    return EC if is_ec(st) else EO if is_eo(st) else "ai33"


def narrator(st):
    return st["ec_narrator"] if is_ec(st) else st["eo_narrator"] if is_eo(st) else st["narrator"]


def engine(st):
    return st.get("ec_model", "eleven_multilingual_v2") if is_ec(st) else st.get("eo_engine", "elpro")


def tts_api(st, api):
    """The service that makes the voice. Music and sound effects always stay on ai33pro (app/sound.py)."""
    if is_ec(st):
        from elevenchime import ElevenChime
        return ElevenChime()
    if is_eo(st):
        from elofficial import ElevenOfficial
        return ElevenOfficial()
    return api


def voice_for(speaker, plan, st):
    role = plan.get("cast", {}).get(speaker, {}).get("role", "narrator")
    if is_ec(st):
        return st["ec_narrator"]
    if is_eo(st):
        return st["eo_verse"] if role == "verse" and st.get("verse_separate") and st.get("eo_verse") else st["eo_narrator"]
    if role == "verse" and st.get("verse_separate"):
        return st["verse"]
    if role == "character":
        cv = st.get("character_voices", {}).get(speaker)
        if cv:
            return cv
    return st["narrator"]


def make_chunks(plan, st):
    """Consecutive scenes with the same voice and chapter, up to MAX_CHARS."""
    chunks, cur = [], None
    for s in plan["scenes"]:
        v = voice_for(s["speaker"], plan, st)["voice_id"]
        key = (v, s.get("chapter"))
        text = s["text"].strip()
        if cur and cur["key"] == key and len(cur["text"]) + len(text) + 1 <= MAX_CHARS:
            cur["scenes"].append(s["id"])
            cur["text"] += " " + text
        else:
            cur = {"key": key, "voice_id": v, "scenes": [s["id"]], "text": text}
            chunks.append(cur)
    return chunks


def chunk_params(ch, st, dict_id):
    if is_eo(st):  # its own cache keys: an ai33 take is never mistaken for an ElevenLabsOfficial one
        return {"service": svc(st), "text": ch["text"], "voice_id": ch["voice_id"], "engine": engine(st),
                "speed": st.get("eo_speed", 1.0)}
    return {"text": ch["text"], "voice_id": ch["voice_id"], "model_id": st["model"], "speed": st["speed"],
            "dict": dict_id}


def dictionary_id(api, plan, cache_dir: Path):
    rules = plan.get("pronunciations") or []
    if not rules or getattr(api, "make_dictionary", None) is None or type(api).__name__ in ("ElevenOfficial", "ElevenChime"):
        return None
    h = hashlib.sha1(json.dumps(rules, sort_keys=True).encode()).hexdigest()[:12]
    f = cache_dir / "dicts.json"
    known = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    if h not in known:
        known[h] = api.make_dictionary(f"studio-{h}", rules)  # free
        f.write_text(json.dumps(known, indent=1), encoding="utf-8")
    return known[h]


def estimate(project: Path, st, cache):
    if _custom_voice_file(project / "voice") is not None:
        return {"chunks": 0, "to_make": 0, "chars": 0, "credits": 0, "total_chars": 0}
    plan = json.loads((project / "plan.json").read_text(encoding="utf-8"))
    chunks = make_chunks(plan, st)
    dict_known = None
    if plan.get("pronunciations") and not is_eo(st):
        f = cache.root / "dicts.json"
        h = hashlib.sha1(json.dumps(plan["pronunciations"], sort_keys=True).encode()).hexdigest()[:12]
        dict_known = (json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}).get(h, "pending")
    todo = [c for c in chunks if not cache.cached("tts", chunk_params(c, st, dict_known), ".mp3")]
    chars = sum(len(c["text"]) for c in todo)
    rate = EO_CREDITS_PER_CHAR if is_eo(st) else CREDITS_PER_CHAR
    return {"chunks": len(chunks), "to_make": len(todo), "chars": chars, "service": svc(st),
            "credits": int(chars * rate + 0.5), "total_chars": sum(len(c["text"]) for c in chunks)}


_model = None


def whisper_words(wav_path):
    global _model
    from faster_whisper import WhisperModel
    if _model is None:
        _model = WhisperModel("base.en", device="cpu", compute_type="int8")
    segs, _ = _model.transcribe(str(wav_path), word_timestamps=True, vad_filter=False)
    return [(w.word.strip(), w.start, w.end) for s in segs for w in (s.words or []) if w.word.strip()]


def align(script_words, heard):
    """Give every script word a (start, end) from the transcriber's words; fill gaps by interpolation."""
    a = [norm(w) for w in script_words]
    b = [norm(w) for w, _, _ in heard]
    times = [None] * len(a)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            times[blk.a + k] = (heard[blk.b + k][1], heard[blk.b + k][2])
    # interpolate unmatched words between known neighbours
    known = [i for i, t in enumerate(times) if t]
    if not known:
        total = heard[-1][2] if heard else len(a) * 0.33
        return [(i * total / len(a), (i + 1) * total / len(a)) for i in range(len(a))], 0.0
    for i in range(len(a)):
        if times[i]:
            continue
        lo = max([k for k in known if k < i], default=None)
        hi = min([k for k in known if k > i], default=None)
        t0 = times[lo][1] if lo is not None else max(0.0, times[hi][0] - 0.3 * (hi - i))
        t1 = times[hi][0] if hi is not None else times[lo][1] + 0.3 * (i - lo)
        n = (hi if hi is not None else i + 1) - (lo if lo is not None else i - 1) - 1
        k = i - (lo if lo is not None else i - 1) - 1
        step = (t1 - t0) / max(1, n)
        times[i] = (t0 + k * step, t0 + (k + 1) * step)
    return times, len(known) / len(a)


def read_wav(p):
    with wave.open(str(p)) as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768


def prefetch(project: Path, st, api, cache, workers=4, progress=None):
    """Send all voice chunks at the same time (up to `workers`), so make_voice() then finds them in the cache.
    Same inputs -> same cache keys as make_voice(), so nothing is paid twice. Returns the number of chunks."""
    from concurrent.futures import ThreadPoolExecutor, as_completed
    plan = json.loads((project / "plan.json").read_text(encoding="utf-8"))
    api = tts_api(st, api)
    dict_id = dictionary_id(api, plan, cache.root)
    chunks = make_chunks(plan, st)

    def one(ch):
        import time
        p = chunk_params(ch, st, dict_id)
        for attempt in range(40):  # ai33pro allows 10 queued tasks per account: wait and retry when it is full (HTTP 429)
            try:
                return cache.run(api, "tts", p, lambda: api.submit_tts(ch["text"], p["voice_id"], p.get("engine") or p.get("model_id"), p["speed"], dict_id),
                                 label=ch["text"][:60])
            except Exception as e:  # noqa: BLE001
                if "HTTP 429" not in str(e) or attempt == 39:
                    raise
                if progress:
                    progress(done, len(chunks), "ai33pro queue is full, waiting 20 s")
                time.sleep(20)
    done = 0
    with ThreadPoolExecutor(max_workers=max(1, workers)) as ex:
        futs = [ex.submit(one, ch) for ch in chunks]
        for f in as_completed(futs):
            f.result()  # re-raise the first error
            done += 1
            if progress:
                progress(done, len(chunks), f"voice part {done} of {len(chunks)} ready")
    return len(chunks)


def _custom_voice_file(vdir: Path):
    """If the user recorded their own voiceover (user_voice.* or raw_voice.*), align it instead of calling TTS."""
    for stem in ("user_voice", "raw_voice", "voiceover"):
        for ext in (".wav", ".mp3", ".m4a", ".ogg", ".flac", ".aac"):
            p = vdir / f"{stem}{ext}"
            if p.exists():
                return p
    return None


def make_voice_from_file(project: Path, src_audio: Path, progress=None):
    """Use a user-recorded voiceover file (0 TTS credits): decode -> whisper word-level align -> voice.wav + words.json."""
    plan = json.loads((project / "plan.json").read_text(encoding="utf-8"))
    vdir = project / "voice"
    vdir.mkdir(parents=True, exist_ok=True)
    if progress:
        progress(0, 1, f"aligning user voiceover: {src_audio.name}")
    decoded = vdir / "user_voice_44k.wav"
    x = vt.decode(src_audio)
    vt.write_wav(decoded, x)
    wj = vdir / "user_voice.words.json"
    if wj.exists():
        heard = [tuple(item) for item in json.loads(wj.read_text(encoding="utf-8"))]
    else:
        heard = whisper_words(decoded)
        wj.write_text(json.dumps(heard), encoding="utf-8")
    per_scene = [(s["id"], words_of(s["text"])) for s in plan["scenes"]]
    flat = [w for _, ws in per_scene for w in ws]
    times, rate = align(flat, heard)
    bounds, k = [], 0
    for sid, ws in per_scene:
        bounds.append((k, k + len(ws)))
        k += len(ws)
    cuts = [0.0]
    for j in range(len(bounds) - 1):
        end_prev = times[bounds[j][1] - 1][1] if bounds[j][1] > bounds[j][0] else cuts[-1]
        start_next = times[bounds[j + 1][0]][0] if bounds[j + 1][1] > bounds[j + 1][0] else end_prev
        cuts.append(max(cuts[-1], (end_prev + start_next) / 2))
    cuts.append(len(x) / SR)
    seg_words, starts, lens = {}, {}, {}
    for j, (sid, ws) in enumerate(per_scene):
        a, b = cuts[j], cuts[j + 1]
        starts[sid] = round(a, 3)
        lens[sid] = round(max(0.5, b - a), 3)
        seg_words[sid] = [[w, round(max(0.0, times[bounds[j][0] + n][0] - a), 3),
                           round(max(0.05, times[bounds[j][0] + n][1] - a), 3)]
                          for n, w in enumerate(ws)]
    vt.write_wav(vdir / "voice.wav", x)
    info = {"scenes": seg_words, "scene_start": starts, "scene_len": lens, "total": round(len(x) / SR, 3),
            "voice": f"user:{src_audio.name}", "speed": 1.0, "model": "user-vo", "word_match": round(rate, 3)}
    (vdir / "words.json").write_text(json.dumps(info, indent=1), encoding="utf-8")
    if progress:
        progress(1, 1, f"user voice aligned ({rate:.1%} match, {info['total']}s)")
    return info


def make_voice(project: Path, st, api, cache, progress=None):
    custom = _custom_voice_file(project / "voice")
    if custom is not None:
        return make_voice_from_file(project, custom, progress=progress)
    plan = json.loads((project / "plan.json").read_text(encoding="utf-8"))
    scenes = {s["id"]: s for s in plan["scenes"]}
    vdir = project / "voice"
    (vdir / "chunks").mkdir(parents=True, exist_ok=True)
    api = tts_api(st, api)
    dict_id = dictionary_id(api, plan, cache.root)
    chunks = make_chunks(plan, st)
    seg_audio, seg_words = {}, {}
    match_rates = []
    # Stage 1: Generate/fetch up to 4 TTS chunks in parallel (cache.lock guards ledger writes cleanly)
    mp3s = [None] * len(chunks)
    if chunks:
        def _fetch_tts(idx, ch):
            params = chunk_params(ch, st, dict_id)
            mp3, _ = cache.run(
                api, "tts", params,
                lambda ch=ch, p=params: api.submit_tts(ch["text"], p["voice_id"], p.get("engine") or p.get("model_id"), p["speed"], dict_id),
                label=ch["text"][:60],
            )
            return idx, mp3

        done_tts = 0
        with ThreadPoolExecutor(max_workers=min(4, len(chunks))) as pool:
            futs = [pool.submit(_fetch_tts, i, ch) for i, ch in enumerate(chunks)]
            for fut in as_completed(futs):
                idx, mp3 = fut.result()
                mp3s[idx] = mp3
                done_tts += 1
                if progress:
                    progress(done_tts, len(chunks), f"voice TTS {done_tts} of {len(chunks)} ready (4x parallel)")

    # Stage 2: Local pause tightening + Whisper alignment in order
    for i, ch in enumerate(chunks):
        if progress:
            progress(i, len(chunks), f"aligning voice part {i + 1} of {len(chunks)}")
        mp3 = mp3s[i]
        key = mp3.stem
        pt = EO_PAUSE["target_median"] if is_eo(st) else max(0.45, float(st.get("pause_target", 0.45)))
        ks = EO_PAUSE["keep_short"] if is_eo(st) else max(0.30, float(st.get("pause_keep_short", 0.30)))
        mp = EO_PAUSE["max_pause"] if is_eo(st) else float(st.get("pause_max", 0.90))
        tight = vdir / "chunks" / f"{key}-p{pt}-k{ks}.wav"
        if not tight.exists():
            vt.tighten_pauses(mp3, tight, target_median=pt, keep_short=ks, max_pause=mp)
        wj = tight.with_suffix(".words.json")
        if wj.exists():
            heard = [tuple(x) for x in json.loads(wj.read_text(encoding="utf-8"))]
        else:
            heard = whisper_words(tight)
            wj.write_text(json.dumps(heard), encoding="utf-8")
        x = read_wav(tight)
        # script words per scene, in order
        per_scene = [(sid, words_of(scenes[sid]["text"])) for sid in ch["scenes"]]
        flat = [w for _, ws in per_scene for w in ws]
        times, rate = align(flat, heard)
        match_rates.append(rate)
        # cut points: halfway between one scene's last word and the next scene's first word
        bounds, k = [], 0
        for sid, ws in per_scene:
            bounds.append((k, k + len(ws)))
            k += len(ws)
        cuts = [0.0]
        for j in range(len(bounds) - 1):
            end_prev = times[bounds[j][1] - 1][1]
            start_next = times[bounds[j + 1][0]][0]
            cuts.append((end_prev + start_next) / 2)
        cuts.append(len(x) / SR)
        for j, (sid, ws) in enumerate(per_scene):
            a, b = cuts[j], cuts[j + 1]
            seg_audio[sid] = x[int(a * SR):int(b * SR)]
            seg_words[sid] = [[w, round(times[bounds[j][0] + n][0] - a, 3), round(times[bounds[j][0] + n][1] - a, 3)]
                              for n, w in enumerate(ws)]
    # the references start speaking on frame 1: trim lead-in silence of the first scene to 0.05 s
    first = plan["scenes"][0]["id"]
    if seg_words.get(first):
        lead = seg_words[first][0][1] - 0.05
        if lead > 0:
            seg_audio[first] = seg_audio[first][int(lead * SR):]
            seg_words[first] = [[w, round(a - lead, 3), round(b - lead, 3)] for w, a, b in seg_words[first]]
    # assemble in plan order, adding the plan's held pauses
    out, starts, lens, t = [], {}, {}, 0.0
    for s in plan["scenes"]:
        sid = s["id"]
        seg = seg_audio[sid]
        pad = np.zeros(int(float(s.get("pause_after", 0)) * SR), np.float32)
        starts[sid] = round(t, 3)
        out += [seg, pad]
        L = (len(seg) + len(pad)) / SR
        lens[sid] = round(L, 3)
        t += L
    y = np.concatenate(out) if out else np.zeros(1, np.float32)
    vt.write_wav(vdir / "voice.wav", y)
    info = {"scenes": seg_words, "scene_start": starts, "scene_len": lens, "total": round(t, 3),
            "voice": narrator(st)["name"],
            "speed": st.get("eo_speed", st["speed"]) if is_eo(st) else st["speed"],
            "model": (svc(st) + ":" + engine(st)) if is_eo(st) else st["model"],
            "word_match": round(float(np.mean(match_rates)), 3) if match_rates else None}
    (vdir / "words.json").write_text(json.dumps(info, indent=1), encoding="utf-8")
    if progress:
        progress(len(chunks), len(chunks), "voice done")
    return info
