"""ElevenChime Studio client (https://elevenchimetts.com): voice AND images. Owner's choice, 2026-12-23.

The key is kept in Windows Credential Manager (the owner pastes it with scripts/save_ec_key.py) or in the environment variable
ELEVENCHIME_API_KEY on a headless machine. It is only sent as a header to elevenchimetts.com and never printed or logged.
Paid calls are never repeated automatically. Speaks the same small interface as app/elofficial.py (submit_tts / wait / download)."""
import os, time
import requests

BASE = "https://elevenchimetts.com"
KEYRING, ENV_KEY = ("bible-explainer-studio", "elevenchime"), "ELEVENCHIME_API_KEY"
SAFE = {400: "the request was refused (missing or wrong input)", 401: "the key is missing or wrong: run scripts/save_ec_key.py",
        402: "not enough credits", 403: "your plan does not include this (voice needs Starter, Pro or Enterprise)",
        404: "not found", 429: "too many requests or the daily limit is reached", 503: "this service is in maintenance"}


class ECError(RuntimeError):
    pass


def get_key():
    try:
        import keyring
        k = keyring.get_password(*KEYRING) or ""
    except Exception:  # noqa: BLE001
        k = ""
    if not k:
        k = os.environ.get(ENV_KEY, "")
    if not k:  # Linux: private file made by the owner with scripts/set_key.sh
        f = os.path.join(os.environ.get("XDG_CONFIG_HOME") or os.path.expanduser("~/.config"), "why-in-the-bible", "elevenchime.key")
        if os.path.isfile(f):
            with open(f, encoding="utf8") as h:
                k = h.read()
    return k.strip()


def set_key(k):
    import keyring
    keyring.set_password(*KEYRING, (k or "").strip())


class ElevenChime:
    def __init__(self, key=None, session=None, sleep=time.sleep):
        self._key = (key if key is not None else get_key()).strip()
        self.s, self._sleep = session or requests.Session(), sleep

    def __repr__(self):
        return f"ElevenChime(key={'set' if self._key else 'missing'})"

    def _call(self, method, path, tries=1, **kw):
        if not self._key:
            raise ECError("HTTP 401: " + SAFE[401])
        for k in range(tries):
            try:
                r = self.s.request(method, BASE + path, headers={"x-api-key": self._key, "Accept": "application/json"},
                                   timeout=(10, 180), allow_redirects=False, **kw)
            except requests.RequestException as e:
                if k + 1 < tries:
                    self._sleep(3)
                    continue
                raise ECError(f"no answer from ElevenChime ({type(e).__name__})") from None
            if r.status_code in (429, 500, 502, 503) and k + 1 < tries:
                try:
                    pause = float(r.headers.get("Retry-After") or 5)
                except ValueError:
                    pause = 5
                self._sleep(min(60, pause))
                continue
            break
        try:
            d = r.json()
        except ValueError:
            d = {}
        if not isinstance(d, dict):
            d = {"data": d}
        if r.status_code != 200 or d.get("success") is False:
            code = r.status_code if r.status_code != 200 else 400
            why = str(d.get("error") or d.get("message") or "").replace(self._key, "***")[:160]
            raise ECError(f"HTTP {code}: {SAFE.get(code, 'the service had a problem')}" + (f" ({why})" if why else ""))
        return d

    # ---------- voice ----------
    def voices(self, search="", size=36):
        d = self._call("GET", "/api/elevenlabs-library", tries=3, params={"search_query": search, "page": 1, "size": size})
        x = d.get("data") or d.get("voices") or []
        return (x.get("list") or []) if isinstance(x, dict) else x

    def submit_tts(self, text, voice_id, model_id=None, speed=1.0, dictionary_id=None):
        """PAID, 1 credit per character. Sent once, never repeated."""
        d = self._call("POST", "/api/tts", json={"provider": "elevenlabs", "text": text, "voice_id": voice_id, "async": True,
                                                 "model_id": model_id or "eleven_multilingual_v2", "speed": float(speed or 1.0)})
        if not d.get("log_id"):
            raise ECError("the service gave no job number; check the history on their website before trying again")
        return str(d["log_id"])

    def wait(self, task_id, poll=3, max_wait=900, on_progress=None):
        t0 = time.time()
        while time.time() - t0 < max_wait:
            d = self._call("POST", "/api/check-tts-job", tries=4, json={"log_id": int(task_id)})
            if on_progress:
                on_progress(d.get("status"), None)
            link = d.get("audio_url") or d.get("url")  # the live service says "url", its manual says "audio_url"
            if d.get("status") == "ready" and link:
                return {"status": "done", "output_uri": link, "task_id": task_id, "credit_cost": d.get("cost")}
            if d.get("status") == "failed":
                raise ECError("the voice could not be made for this text")
            self._sleep(poll)
        raise ECError("still working; run the step again later (the job number is kept, nothing is paid twice)")

    # ---------- images (daily limit of the plan, no credits) ----------
    def submit_image(self, prompt, model="seedream-4-5", ratio="16:9", refs=None):
        body = {"prompt": prompt, "style_id": model, "aspect_ratio": ratio, "resolution": "2k"}
        if refs:
            body["reference_asset_ids"] = list(refs)
        return str(self._call("POST", "/api/generate-deepai", json=body)["log_id"])

    def wait_image(self, task_id, poll=4, max_wait=600):
        t0 = time.time()
        while time.time() - t0 < max_wait:
            d = self._call("POST", "/api/check-image-job", tries=4, json={"log_id": int(task_id)})
            if d.get("status") == "ready" and d.get("urls"):
                return d["urls"], d.get("image_remaining")
            if d.get("status") == "failed":
                raise ECError("the image could not be made for this prompt")
            self._sleep(poll)
        raise ECError("the image is still not ready")

    def download(self, url, dst):
        """Result links are plain https files; the key is NOT sent to them."""
        url = str(url)
        if url.startswith("/") and not url.startswith("//"):  # their own storage
            url = BASE + url
        if not url.startswith("https://"):
            raise ECError("unsafe download link")
        with requests.get(url, stream=True, timeout=(10, 180)) as r:
            r.raise_for_status()
            with open(dst, "wb") as f:
                for c in r.iter_content(1 << 16):
                    f.write(c)
