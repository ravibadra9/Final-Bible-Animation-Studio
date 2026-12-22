"""Tests for app/elofficial.py — all offline (fake HTTP), no paid calls, the key never appears in any output.
run: .venv/Scripts/python -I -m unittest discover -s tests -v"""
import json, re, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "app"))
import requests  # noqa: E402
import elofficial as eo  # noqa: E402
from paidcache import PaidCache  # noqa: E402

KEY = "test_key_DO_NOT_LEAK_123"
ME = {"username": "u", "plan": "Pro", "credits": 7097839, "chars_per_generation": 50000, "concurrent_jobs": 4,
      "rate_limit_per_min": 600, "poll_limit_per_min": 600, "history_kept": 20,
      "engines": [{"engine": "el", "unlocked": True}, {"engine": "elpro", "unlocked": True},
                  {"engine": "hailuo", "unlocked": True}, {"engine": "cartesia", "unlocked": False}]}


class Resp:
    def __init__(self, status=200, body=None, text=None, headers=None):
        self.status_code = status
        self._body = body
        self.text = text if text is not None else json.dumps(body)
        self.headers = {"Content-Type": "application/json" if text is None else "text/plain", **(headers or {})}

    def json(self):
        if self._body is None:
            raise ValueError("not json")
        return self._body


class FakeSession:
    """Scripted answers per (method, path); records every call."""

    def __init__(self, routes):
        self.routes = {k: list(v) if isinstance(v, list) else [v] for k, v in routes.items()}
        self.calls, self.headers = [], {}

    def _answer(self, method, url, **kw):
        path = url.split("elevenlabsofficial.com", 1)[1]
        self.calls.append((method, path, kw))
        key = next(k for k in self.routes if k[0] == method and re.fullmatch(k[1], path))
        q = self.routes[key]
        a = q.pop(0) if len(q) > 1 else q[0]
        if isinstance(a, Exception):
            raise a
        return a

    def get(self, url, **kw):
        return self._answer("GET", url, **kw)

    def post(self, url, **kw):
        return self._answer("POST", url, **kw)


def client(routes):
    s = FakeSession({("GET", "/v1/me"): Resp(200, dict(ME)), **routes})
    return eo.ElevenOfficial(key=KEY, base="https://elevenlabsofficial.com", session=s, sleep=lambda x: None), s


class Headers(unittest.TestCase):
    def test_bearer_and_no_leak(self):
        c, s = client({})
        c.me()
        _, _, kw = s.calls[0]
        self.assertEqual(kw["headers"]["Authorization"], "Bearer " + KEY)
        self.assertFalse(kw["allow_redirects"])
        self.assertEqual(s.headers["User-Agent"], eo.USER_AGENT)
        self.assertEqual(s.headers["Accept"], "application/json")
        self.assertNotIn(KEY, repr(c))
        self.assertNotIn(KEY, kw.get("params", {}).values())

    def test_missing_key_is_safe(self):
        c = eo.ElevenOfficial(key="", base="https://elevenlabsofficial.com", session=FakeSession({}))
        with self.assertRaises(eo.EOError) as e:
            c.me()
        self.assertEqual(e.exception.status, 401)

    def test_error_text_never_has_key(self):
        c, _ = client({("GET", "/v1/voices"): Resp(401, {"error": "bad key " + KEY})})
        with self.assertRaises(eo.EOError) as e:
            c.my_voices()
        self.assertNotIn(KEY, str(e.exception))


class Account(unittest.TestCase):
    def test_credits_forms(self):
        for raw, want in ((123, 123), ("unlimited", "unlimited"), ("Unlimited", "unlimited"), ("12.0", 12)):
            c, _ = client({("GET", "/v1/me"): Resp(200, dict(ME, credits=raw))})
            self.assertEqual(c.me(fresh=True)["credits"], want)

    def test_unlocked_engines_and_limits(self):
        c, _ = client({})
        me = c.me()
        self.assertEqual(me["unlocked_engines"], ["el", "elpro", "hailuo"])
        self.assertEqual(c.calls.per_min, 600)

    def test_me_is_cached(self):
        c, s = client({})
        c.me(); c.me()
        self.assertEqual(sum(1 for m, p, _ in s.calls if p == "/v1/me"), 1)


class Validation(unittest.TestCase):
    def test_locked_engine(self):
        c, _ = client({})
        with self.assertRaises(eo.EOError) as e:
            c.tts("hello", "EL:x", engine="cartesia")
        self.assertEqual(e.exception.code, "engine_locked")

    def test_char_limit(self):
        c, _ = client({("GET", "/v1/me"): Resp(200, dict(ME, chars_per_generation=10))})
        with self.assertRaises(eo.EOError) as e:
            c.tts("x" * 11, "EL:x", engine="el")
        self.assertEqual(e.exception.code, "too_long")

    def test_cartesia_latin_only(self):
        unlocked = dict(ME, engines=[{"engine": "cartesia", "unlocked": True}])
        c, _ = client({("GET", "/v1/me"): Resp(200, unlocked)})
        with self.assertRaises(eo.EOError) as e:
            c.tts("नमस्ते", "EL:x", engine="cartesia")
        self.assertEqual(e.exception.code, "not_latin")

    def test_speed_range(self):
        c, _ = client({})
        with self.assertRaises(eo.EOError):
            c.tts("hi", "EL:x", engine="el", speed=2.5)


class Voices(unittest.TestCase):
    def test_library_pagination_and_ids(self):
        vid = "EL:21m00T/cm+4Tl=vD?q8 ik"  # odd characters must survive unchanged
        c, s = client({("GET", "/v1/library"): Resp(200, {"voices": [{"voice_id": vid, "name": "Rachel"}],
                                                          "total": 5120, "page": 2, "pages": 103})})
        voices, pg = c.library(q="rachel", page=2, per=500)
        self.assertEqual(voices[0]["voice_id"], vid)
        self.assertEqual(pg, {"page": 2, "pages": 103, "total": 5120})
        self.assertEqual(s.calls[-1][2]["params"]["per"], 100)

    def test_my_voices(self):
        c, _ = client({("GET", "/v1/voices"): Resp(200, {"voices": [{"voice_id": "HL:6f1…", "engine": "hailuo"}]})})
        self.assertEqual(c.my_voices()[0]["voice_id"], "HL:6f1…")


class TTS(unittest.TestCase):
    def test_sync(self):
        c, s = client({("POST", "/v1/tts"): Resp(200, {"task_id": "a1", "direct_url": "https://x/a1.mp3", "credits_left": "unlimited"})})
        d = c.tts("Hello world", "EL:x", engine="el", speed=0.92, async_=False)
        self.assertEqual(d["direct_url"], "https://x/a1.mp3")
        self.assertEqual(d["credits_left"], "unlimited")
        body = s.calls[-1][2]["json"]
        self.assertEqual(body, {"input": "Hello world", "voice_id": "EL:x", "engine": "el", "speed": 0.92})

    def test_async_flow(self):
        c, _ = client({("POST", "/v1/tts"): Resp(200, {"task_id": "t1", "queued": True, "credits_left": 5}),
                       ("GET", "/v1/tts/result/t1"): [Resp(200, {"status": "processing"}),
                                                      Resp(200, {"status": "completed", "audio_url": "https://x/t1.mp3", "credits_left": 1})]})
        tid = c.submit_tts("Hello", "EL:x", "elpro", 1.0)
        self.assertEqual(tid, "t1")
        r = c.wait(tid, poll=0)
        self.assertEqual(r["status"], "done")
        self.assertEqual(r["output_uri"], "https://x/t1.mp3")

    def test_async_failed(self):
        c, _ = client({("GET", "/v1/tts/result/t2"): Resp(200, {"status": "failed", "error": "why", "code": "generation_failed"})})
        with self.assertRaises(eo.EOError) as e:
            c.wait("t2", poll=0)
        self.assertEqual(e.exception.code, "generation_failed")

    def test_deadline_keeps_task(self):
        c, _ = client({("GET", "/v1/tts/result/t3"): Resp(200, {"status": "processing"})})
        with self.assertRaises(eo.EOStillProcessing):
            c.wait("t3", poll=0, max_wait=0.01)

    def test_unknown_state_is_not_success(self):
        c, _ = client({("GET", "/v1/tts/result/t4"): Resp(200, {"status": "weird"})})
        with self.assertRaises(eo.EOError) as e:
            c.wait("t4", poll=0)
        self.assertEqual(e.exception.code, "unknown_state")

    def test_resume_after_crash_does_not_resubmit(self):
        """PaidCache keeps the task id: a second run polls the same task and never sends the text again."""
        with tempfile.TemporaryDirectory() as d:
            cache = PaidCache(Path(d))
            params = {"service": "elevenlabsofficial", "text": "Hi", "voice_id": "EL:x", "engine": "el", "speed": 1.0}
            k = cache.key("tts", params)
            cache._set(k, kind="tts", status="sent", task_id="t5")  # first run crashed after sending
            c, s = client({("GET", "/v1/tts/result/t5"): Resp(200, {"status": "completed", "audio_url": "https://x/t5.mp3"})})
            c.download = lambda url, dst: Path(dst).write_bytes(b"ID3fake")
            out, _ = cache.run(c, "tts", params, lambda: self.fail("must not submit again"))
            self.assertTrue(out.exists())
            self.assertFalse(any(m == "POST" for m, _, _ in s.calls))


class Upload(unittest.TestCase):
    def test_type_and_size(self):
        c, _ = client({})
        with tempfile.TemporaryDirectory() as d:
            bad = Path(d) / "x.txt"
            bad.write_text("no")
            with self.assertRaises(eo.EOError):
                c.upload(bad)
            big = Path(d) / "x.mp3"
            with open(big, "wb") as f:
                f.seek(eo.MAX_UPLOAD + 1)
                f.write(b"\0")
            with self.assertRaises(eo.EOError) as e:
                c.upload(big)
            self.assertEqual(e.exception.status, 413)

    def test_upload_then_clone(self):
        c, s = client({("POST", "/v1/upload"): Resp(200, {"r2_url": "https://r2/u.mp3"}),
                       ("POST", "/v1/clone"): Resp(202, {"task_id": "c1", "status": "processing"}),
                       ("GET", "/v1/clone/status/c1"): [Resp(200, {"status": "queued"}), Resp(200, {"status": "processing"}),
                                                        Resp(200, {"status": "completed", "voice_id": "HL:6f1…"})]})
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "s.mp3"
            f.write_bytes(b"ID3")
            url = c.upload(f)
        tid = c.clone(url, "My voice", engine="hailuo", gender="Male", junk="x")
        self.assertEqual(tid, "c1")
        self.assertNotIn("junk", s.calls[-1][2]["json"])
        self.assertEqual([c.clone_status("c1")["status"] for _ in range(3)], ["queued", "processing", "completed"])

    def test_clone_terminal_and_unknown(self):
        c, _ = client({("GET", "/v1/clone/status/c2"): [Resp(200, {"status": "failed"}), Resp(200, {"status": "cancelled"}),
                                                        Resp(200, {"status": "???"})]})
        self.assertEqual([c.clone_status("c2")["status"] for _ in range(3)], ["failed", "cancelled", "unknown"])


class Errors(unittest.TestCase):
    def test_status_mapping(self):
        for st in (400, 401, 402, 403, 404, 409, 413):
            c, s = client({("GET", "/v1/voices"): Resp(st, {"error": "x"})})
            with self.assertRaises(eo.EOError) as e:
                c.my_voices()
            self.assertEqual(e.exception.status, st)
            self.assertFalse(e.exception.retryable)
            self.assertEqual(sum(1 for m, p, _ in s.calls if p == "/v1/voices"), 1)  # not retried

    def test_get_retries_429_502_503_with_retry_after(self):
        waits = []
        s = FakeSession({("GET", "/v1/me"): Resp(200, dict(ME)),
                         ("GET", "/v1/history"): [Resp(429, {"error": "slow", "code": "rate_limit"}, headers={"Retry-After": "7"}),
                                                  Resp(503, {"error": "x"}), Resp(200, {"history": []})]})
        c = eo.ElevenOfficial(key=KEY, base="https://elevenlabsofficial.com", session=s, sleep=waits.append)
        self.assertEqual(c.history(), [])
        self.assertGreaterEqual(waits[0], 7)
        self.assertEqual(len(waits), 2)

    def test_retry_cap(self):
        c, s = client({("GET", "/v1/history"): Resp(502, {"error": "x"})})
        with self.assertRaises(eo.EOError):
            c.history()
        self.assertEqual(sum(1 for m, p, _ in s.calls if p == "/v1/history"), eo.GET_RETRIES)

    def test_json_403_vs_edge_403(self):
        c, _ = client({("GET", "/v1/voices"): Resp(403, {"error": "engine locked"})})
        with self.assertRaises(eo.EOError) as e:
            c.my_voices()
        self.assertNotEqual(e.exception.code, "edge")
        c, s = client({("GET", "/v1/voices"): Resp(403, text="error code: 1010", headers={"cf-ray": "abc123-SIN", "Server": "cloudflare"})})
        with self.assertRaises(eo.EOError) as e:
            c.my_voices()
        self.assertEqual(e.exception.code, "edge")
        self.assertEqual(e.exception.cf_ray, "abc123-SIN")
        self.assertIn("abc123-SIN", str(e.exception))
        self.assertLessEqual(sum(1 for m, p, _ in s.calls if p == "/v1/voices"), eo.EDGE_RETRIES + 1)

    def test_no_retry_after_uncertain_post(self):
        c, s = client({("POST", "/v1/tts"): requests.Timeout()})
        with self.assertRaises(eo.EOError) as e:
            c.tts("hello", "EL:x", engine="el")
        self.assertEqual(e.exception.code, "uncertain")
        self.assertEqual(sum(1 for m, p, _ in s.calls if p == "/v1/tts"), 1)

    def test_post_429_is_not_retried(self):
        c, s = client({("POST", "/v1/tts"): Resp(429, {"error": "busy", "code": "concurrent_limit", "retry_after": 25})})
        with self.assertRaises(eo.EOError) as e:
            c.tts("hello", "EL:x", engine="el")
        self.assertEqual(e.exception.retry_after, 25)
        self.assertIn("HTTP 429", str(e.exception))  # app/voice.py waits and resends on this text
        self.assertEqual(sum(1 for m, p, _ in s.calls if p == "/v1/tts"), 1)


class Pipeline(unittest.TestCase):
    def test_cache_keys_separate_services(self):
        import voice
        ch = {"text": "Hi", "voice_id": "v"}
        a = voice.chunk_params(ch, {"model": "m", "speed": 0.92}, None)
        b = voice.chunk_params(ch, {"model": "m", "speed": 0.92, "tts_service": "elevenlabsofficial", "eo_engine": "elpro", "eo_speed": 0.9}, None)
        self.assertEqual(a, {"text": "Hi", "voice_id": "v", "model_id": "m", "speed": 0.92, "dict": None})  # old caches stay valid
        self.assertEqual(b["service"], "elevenlabsofficial")
        self.assertNotEqual(PaidCache.key("tts", a), PaidCache.key("tts", b))


class Contract(unittest.TestCase):
    def test_paths_exist_in_pinned_spec(self):
        spec = json.loads((ROOT / "tests" / "fixtures" / "elevenlabsofficial_openapi.json").read_text(encoding="utf-8"))
        src = (ROOT / "app" / "elofficial.py").read_text(encoding="utf-8")
        used = set(re.findall(r'"(/v1/[a-z/_]+)', src))
        paths = set(spec["paths"])
        for u in used:
            ok = u in paths or any(p.startswith(u) and "{" in p for p in paths)
            self.assertTrue(ok, f"{u} is not in the OpenAPI spec")


if __name__ == "__main__":
    unittest.main()
