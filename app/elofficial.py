"""ElevenLabsOfficial API client (https://elevenlabsofficial.com, spec: tests/fixtures/elevenlabsofficial_openapi.json).

This app is a single-owner desktop tool: the key lives on this PC only (Windows Credential Manager, or the
ELEVENLABSOFFICIAL_API_KEY environment variable / .env line on a headless machine). It is sent only in the
Authorization header, never printed, logged, put in a URL or shown in an error.

The class also speaks the small interface the voice pipeline expects from a TTS service (submit_tts / wait / download /
make_dictionary), so app/voice.py and app/paidcache.py work with it unchanged. Paid calls (tts, upload, clone) are never
retried automatically: a lost answer is reconciled through the task id kept in cache/ledger.json, or by the user."""
import json, os, random, re, threading, time
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_BASE = "https://elevenlabsofficial.com"
KEYRING = ("bible-explainer-studio", "elevenlabsofficial")
ENV_KEY, ENV_BASE = "ELEVENLABSOFFICIAL_API_KEY", "ELEVENLABSOFFICIAL_BASE_URL"
USER_AGENT = "BibleExplainerStudio/1.0"
ENGINES = ("el", "elpro", "hailuo", "cartesia")
AUDIO_EXT = {".mp3", ".wav", ".m4a", ".ogg", ".opus", ".flac", ".aac"}
MAX_UPLOAD = 100 * 1024 * 1024
TIMEOUT = (10, 120)          # connect, read (seconds); long sync TTS uses its own read timeout
GET_RETRIES = 3              # attempts for idempotent GETs (429 / 502 / 503 / network / edge)
EDGE_RETRIES = 2


# ---------------------------------------------------------------- key / base URL (server side only)
def _env_file(name):
    f = ROOT / ".env"
    if f.exists():
        for line in f.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith(name + "="):
                return line.split("=", 1)[1].strip()
    return ""


def get_key():
    try:
        import keyring
        k = keyring.get_password(*KEYRING) or ""
    except Exception:  # noqa: BLE001  (no keyring on headless machines)
        k = ""
    return k or os.environ.get(ENV_KEY, "") or _env_file(ENV_KEY)


def set_key(k):
    import keyring
    keyring.set_password(*KEYRING, (k or "").strip())


def base_url():
    return (os.environ.get(ENV_BASE) or _env_file(ENV_BASE) or DEFAULT_BASE).rstrip("/")


# ---------------------------------------------------------------- errors
class EOError(Exception):
    """Safe error: status, code, message, retryable. str() never contains the key or request headers."""

    def __init__(self, status, message, code=None, retryable=False, retry_after=None, cf_ray=None):
        self.status, self.code, self.message = status, code, message
        self.retryable, self.retry_after, self.cf_ray = retryable, retry_after, cf_ray
        # "HTTP <status>" is kept in the text: app/voice.py and app/paidcache.py look for "HTTP 4" / "HTTP 429"
        super().__init__(f"HTTP {status}: {message}" if status else message)


class EOStillProcessing(EOError):
    """Our local waiting time ran out; the upstream task may still finish. Keep the task id and check again later."""


SAFE_MSG = {
    400: "The request was refused (invalid or missing input).",
    401: "The ElevenLabsOfficial key is missing, wrong or revoked. Set it in Settings.",
    402: "Not enough ElevenLabsOfficial credits for this text.",
    403: "Not allowed on this plan (engine locked, plan expired, account suspended or a team member's key).",
    404: "Not found (voice or task unavailable).",
    409: "The clone's original sample is gone, so it cannot be carried to another engine.",
    413: "The upload is over 100 MB.",
    429: "Rate or concurrency limit reached; wait and try again.",
    502: "The voice engine failed on this request (nothing was charged).",
    503: "The voice engine is temporarily unavailable.",
}
EDGE_MSG = "API temporarily unreachable from this computer (blocked at the network edge, not a key or plan problem)."


def _parse_credits(v):
    """credits / credits_left: an integer, or the string "unlimited" in any case. Returns int or "unlimited"."""
    if isinstance(v, str) and v.strip().lower() == "unlimited":
        return "unlimited"
    try:
        return int(float(v))
    except (TypeError, ValueError):
        return None


def latin_only(text):
    return not re.search(r"[^\u0000-ɏḀ-ỿ -⁯₠-⃏℀-⅏]", text or "")


class _Bucket:
    """Requests per minute budget (one per process; this desktop app runs one producer at a time)."""

    def __init__(self, per_min):
        self.per_min, self.times, self.lock = max(1, int(per_min)), [], threading.Lock()

    def take(self):
        while True:
            with self.lock:
                now = time.time()
                self.times = [t for t in self.times if now - t < 60]
                if len(self.times) < self.per_min:
                    self.times.append(now)
                    return
                wait = 60 - (now - self.times[0]) + 0.05
            time.sleep(min(wait, 5))


# ---------------------------------------------------------------- client
class ElevenOfficial:
    me_ttl = 60  # seconds the account info is reused

    def __init__(self, key=None, base=None, session=None, sleep=time.sleep):
        self._key = (key if key is not None else get_key()).strip()
        self.base = (base or base_url()).rstrip("/")
        self.s = session or requests.Session()
        self.s.headers.update({"User-Agent": USER_AGENT, "Accept": "application/json"})
        self._sleep = sleep
        self._me, self._me_t = None, 0.0
        self.calls = _Bucket(600)   # replaced by the real limits after the first /v1/me
        self.polls = _Bucket(600)

    def __repr__(self):  # never show the key
        return f"ElevenOfficial(base={self.base!r}, key={'set' if self._key else 'missing'})"

    # ---------- low level ----------
    def _headers(self, json_body=False):
        if not self._key:
            raise EOError(401, SAFE_MSG[401], code="no_key")
        h = {"Authorization": "Bearer " + self._key}
        if json_body:
            h["Content-Type"] = "application/json"
        return h

    def _error(self, r):
        ctype = r.headers.get("Content-Type", "")
        try:
            body = r.json()
            is_json = isinstance(body, dict)
        except ValueError:
            body, is_json = None, False
        ra = r.headers.get("Retry-After")
        retry_after = float(ra) if ra and ra.replace(".", "", 1).isdigit() else None
        if not is_json:  # did not reach the API: network edge (often Cloudflare, "error code: 1010")
            ray = r.headers.get("cf-ray")
            # operator log: status, content type, cf-ray and the first 200 characters of the body — never the key
            _log(f"edge block HTTP {r.status_code} {ctype} cf-ray={ray} body={r.text[:200]!r}")
            return EOError(r.status_code, EDGE_MSG + (f" Send this cf-ray to support: {ray}" if ray else ""),
                           code="edge", retryable=True, cf_ray=ray)
        code = body.get("code")
        retry_after = retry_after or (float(body["retry_after"]) if str(body.get("retry_after", "")).replace(".", "", 1).isdigit() else None)
        up = str(body.get("error") or "")[:200]
        msg = SAFE_MSG.get(r.status_code, f"Request failed (HTTP {r.status_code}).")
        if up and r.status_code in (400, 403, 404, 429, 502, 503):
            msg = f"{msg} {up}"
        retryable = r.status_code in (429, 502, 503)
        return EOError(r.status_code, msg, code=code, retryable=retryable, retry_after=retry_after)

    def _get(self, path, params=None, poll=False):
        """Idempotent GET: retried on network errors, 429, 502, 503 and edge blocks, with backoff + jitter, capped."""
        params = {k: v for k, v in (params or {}).items() if v not in (None, "")}
        last, t0 = None, time.time()
        for attempt in range(GET_RETRIES):
            (self.polls if poll else self.calls).take()
            try:
                r = self.s.get(self.base + path, params=params, headers=self._headers(), timeout=TIMEOUT, allow_redirects=False)
            except requests.RequestException:
                last = EOError(0, "Could not reach ElevenLabsOfficial (network error).", code="network", retryable=True)
            else:
                if 200 <= r.status_code < 300:
                    try:
                        return r.json()
                    except ValueError:
                        last = self._error(r)  # a 2xx without JSON did not come from the API
                else:
                    last = self._error(r)
                    if not last.retryable or (last.code == "edge" and attempt >= EDGE_RETRIES):
                        raise last
            if attempt == GET_RETRIES - 1 or time.time() - t0 > 90:
                break
            wait = last.retry_after if last.retry_after is not None else min(20, 1.5 * 2 ** attempt)
            self._sleep(min(60, wait) + random.uniform(0, 0.5))
        raise last

    def _post(self, path, body=None, files=None, read_timeout=None):
        """State-changing POST: never retried automatically (it may already have succeeded)."""
        self.calls.take()
        try:
            r = self.s.post(self.base + path, json=body if files is None else None, files=files,
                            headers=self._headers(json_body=files is None), allow_redirects=False,
                            timeout=(TIMEOUT[0], read_timeout or TIMEOUT[1]))
        except requests.Timeout:
            raise EOError(0, "No answer in time: the request may still have been accepted. Check the task list "
                             "before sending it again.", code="uncertain", retryable=False)
        except requests.RequestException:
            raise EOError(0, "Could not reach ElevenLabsOfficial (network error); nothing was sent.", code="network")
        if 200 <= r.status_code < 300:
            try:
                return r.json()
            except ValueError:
                raise self._error(r)
        raise self._error(r)

    # ---------- account ----------
    def me(self, fresh=False):
        if self._me and not fresh and time.time() - self._me_t < self.me_ttl:
            return self._me
        d = self._get("/v1/me", poll=True)
        d["credits"] = _parse_credits(d.get("credits"))
        d["unlocked_engines"] = [e["engine"] for e in d.get("engines", []) if e.get("unlocked") is True]
        if d.get("rate_limit_per_min"):
            self.calls.per_min = int(d["rate_limit_per_min"])
        if d.get("poll_limit_per_min"):
            self.polls.per_min = int(d["poll_limit_per_min"])
        self._me, self._me_t = d, time.time()
        return d

    def credits(self):
        return self.me(fresh=True)["credits"]

    # ---------- voices ----------
    def library(self, q=None, lang=None, gender=None, age=None, category=None, page=1, per=50):
        d = self._get("/v1/library", {"q": q, "lang": lang, "gender": gender, "age": age, "category": category,
                                      "page": page, "per": min(100, max(1, int(per)))})
        return d.get("voices", []), {"page": d.get("page"), "pages": d.get("pages"), "total": d.get("total")}

    def my_voices(self, type_="my_all"):
        return self._get("/v1/voices", {"type": type_}).get("voices", [])

    def history(self):
        return self._get("/v1/history").get("history", [])

    # ---------- text to speech ----------
    def validate_tts(self, text, voice_id, engine, speed):
        if not text or not text.strip():
            raise EOError(400, "There is no text to read.", code="empty")
        if not voice_id:
            raise EOError(400, "Choose a voice first.", code="no_voice")
        if engine not in ENGINES:
            raise EOError(400, f"Unknown engine {engine!r}.", code="engine")
        me = self.me()
        if engine not in me.get("unlocked_engines", []):
            raise EOError(403, f"The engine {engine!r} is locked on your plan ({me.get('plan')}).", code="engine_locked")
        lim = me.get("chars_per_generation")
        if lim and len(text) > int(lim):
            raise EOError(400, f"The text is {len(text):,} characters; your plan allows {int(lim):,} per request.", code="too_long")
        if engine == "cartesia" and not latin_only(text):
            raise EOError(400, "Cartesia reads Latin-script text only; use Eleven Pro or Hailuo for this text.", code="not_latin")
        if speed is not None and not 0.5 <= float(speed) <= 2.0:
            raise EOError(400, "Speed must be between 0.5 and 2.0.", code="speed")

    def tts(self, text, voice_id, engine="el", speed=None, async_=True, advanced=None):
        """Paid. async_=True returns {"task_id", "queued", "credits_left"}; False waits and returns direct_url too.
        advanced = {"stability", "similarity", "style", "model"} (Eleven Pro / Hailuo / Cartesia only)."""
        self.validate_tts(text, voice_id, engine, speed)
        body = {"input": text, "voice_id": voice_id, "engine": engine}
        if speed is not None:
            body["speed"] = round(float(speed), 2)
        if advanced and engine in ("elpro", "hailuo", "cartesia"):
            body["advanced"] = 1
            body.update({k: v for k, v in advanced.items() if k in ("stability", "similarity", "style")
                         or (k == "model" and engine == "elpro")})
        if async_:
            body["async"] = True
        d = self._post("/v1/tts", body, read_timeout=None if async_ else 600)
        d["credits_left"] = _parse_credits(d.get("credits_left"))
        return d

    def tts_result(self, task_id):
        d = self._get("/v1/tts/result/" + requests.utils.quote(str(task_id), safe=""), poll=True)
        if "credits_left" in d:
            d["credits_left"] = _parse_credits(d.get("credits_left"))
        return d

    # ---------- the voice pipeline's interface (app/voice.py, app/paidcache.py) ----------
    def submit_tts(self, text, voice_id, model_id=None, speed=1.0, dictionary_id=None):
        """model_id carries the engine name here. Pronunciation dictionaries are not part of this API."""
        return self.tts(text, voice_id, engine=model_id or "el", speed=speed, async_=True)["task_id"]

    def wait(self, task_id, poll=2.5, max_wait=900, on_progress=None):
        t0 = time.time()
        while time.time() - t0 < max_wait:
            d = self.tts_result(task_id)
            st = d.get("status")
            if on_progress:
                on_progress(st, None)
            if st == "completed":
                if not d.get("audio_url"):
                    raise EOError(0, "The finished task has no audio link.", code="no_audio")
                return {"status": "done", "output_uri": d["audio_url"], "credits_left": d.get("credits_left"), "task_id": task_id}
            if st == "failed":
                raise EOError(0, f"The voice engine could not make this text (credits returned). {str(d.get('error') or '')[:150]}",
                              code=d.get("code") or "generation_failed")
            if st not in ("processing", "queued", None):
                raise EOError(0, f"Unknown task state {st!r}; not treated as finished.", code="unknown_state")
            self._sleep(poll)
        raise EOStillProcessing(0, "Still processing after the local waiting time; the task id is kept — run the "
                                   "voice step again to check it (nothing will be paid twice).", code="still_processing")

    def download(self, url, dst):
        """Result files are plain HTTPS links; the key is NOT sent to them."""
        with requests.get(url, stream=True, timeout=(10, 180), headers={"User-Agent": USER_AGENT}) as r:
            r.raise_for_status()
            with open(dst, "wb") as f:
                for c in r.iter_content(1 << 16):
                    f.write(c)

    def make_dictionary(self, name, rules):
        return None  # no pronunciation dictionaries in this API: spell hard names in the script instead

    # ---------- cloning (paid / uses voice slots — only on the owner's explicit request) ----------
    def upload(self, path):
        p = Path(path)
        if p.suffix.lower() not in AUDIO_EXT:
            raise EOError(400, f"Only audio files can be uploaded ({', '.join(sorted(AUDIO_EXT))}).", code="type")
        if p.stat().st_size > MAX_UPLOAD:
            raise EOError(413, SAFE_MSG[413], code="too_big")
        with open(p, "rb") as f:
            return self._post("/v1/upload", files={"file": (p.name, f)})["r2_url"]

    def clone(self, r2_url, name, engine="el", **tags):
        if engine not in ENGINES:
            raise EOError(400, f"Unknown engine {engine!r}.", code="engine")
        body = {"source_voice_file": r2_url, "name": name, "engine": engine}
        body.update({k: v for k, v in tags.items() if k in ("gender", "age", "style", "scenario") and v})
        return self._post("/v1/clone", body)["task_id"]

    def clone_status(self, task_id):
        d = self._get("/v1/clone/status/" + requests.utils.quote(str(task_id), safe=""), poll=True)
        st = d.get("status")
        if st not in ("queued", "processing", "completed", "failed", "cancelled"):
            d["status"] = "unknown"  # never treated as success
        return d


def _log(line):
    """Operator log for edge blocks (no secrets): cache/elevenlabsofficial.log."""
    try:
        f = ROOT / "cache" / "elevenlabsofficial.log"
        f.parent.mkdir(exist_ok=True)
        with open(f, "a", encoding="utf-8") as fh:
            fh.write(time.strftime("%Y-%m-%d %H:%M:%S ") + line.replace("\n", " ") + "\n")
    except OSError:
        pass
