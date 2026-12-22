import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "app"))
import elevenchime as ec, voice  # noqa: E402


class R:
    def __init__(s, code, d): s.status_code, s.d, s.headers = code, d, {}
    def json(s): return s.d


class S:
    def __init__(s, *a): s.a, s.calls = list(a), []
    def request(s, m, u, **k): s.calls.append((m, u, k)); return s.a.pop(0)


class T(unittest.TestCase):
    def api(s, *a): x = S(*a); return ec.ElevenChime(key="ec-SECRET", session=x, sleep=lambda *_: None), x

    def test_voice(s):
        a, x = s.api(R(200, {"success": True, "log_id": 7}), R(200, {"status": "running"}), R(200, {"status": "ready", "audio_url": "https://x/a.wav"}))
        t = a.submit_tts("hi", "v"); s.assertEqual(t, "7"); s.assertEqual(a.wait(t)["output_uri"], "https://x/a.wav")
        s.assertTrue(all(c[1].startswith(ec.BASE) for c in x.calls))

    def test_paid_call_is_sent_once_and_key_hidden(s):
        a, x = s.api(R(500, {"error": "bad ec-SECRET"}), R(200, {}))
        with s.assertRaises(ec.ECError) as e: a.submit_tts("hi", "v")
        s.assertEqual(len(x.calls), 1); s.assertNotIn("SECRET", str(e.exception)); s.assertNotIn("SECRET", repr(a))

    def test_no_key(s):
        with s.assertRaises(ec.ECError): ec.ElevenChime(key="", session=S()).submit_tts("hi", "v")

    def test_pipeline(s):
        st = {"tts_service": "elevenchime", "ec_narrator": {"voice_id": "V", "name": "David"}, "ec_model": "m", "eo_speed": 1.0}
        p = voice.chunk_params({"text": "t", "voice_id": "V"}, st, None)
        s.assertEqual((p["service"], p["engine"], voice.voice_for("N", {}, st)["voice_id"]), ("elevenchime", "m", "V"))


if __name__ == "__main__":
    unittest.main()
