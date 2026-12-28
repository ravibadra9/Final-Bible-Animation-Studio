"""Voice of a film Short: sentences cut out of the film's paid voice + a few new sentences (ordered once, voice/new.wav). usage: voice_from_film.py  -> voice/act1.wav, build/lines.json"""
import difflib, hashlib, json, pickle, re, subprocess, sys, wave, numpy as np; from pathlib import Path
H = Path(__file__).parent; R = H.parents[1]; FILM = H.parent / "why-doesnt-god-destroy-satan"; ACT = 4; SR = 48000; V = H / "voice"; J = V / "jobs.json"; jobs = json.loads(J.read_text()) if J.exists() else {}
s = (H / "script.md").read_text(encoding="utf8"); b = "===" + s.split("===", 1)[1]; h, t = re.split(r"(?m)^=== ", b)[1].split("\n", 1); L = []
for l in t.splitlines():
    q = re.search(r"\[\[PILL: (.*?)\]\]", l); m = re.search(r"\[\[MOOD: (\w+)", l); x = re.sub(r"\s*\[\[.*?\]\]\s*", " ", l).strip()
    if x: L.append(dict(text=x, pause=False, mood=m and m[1], ref=q and q[1]))
(H / "build/lines.json").write_text(json.dumps([dict(title=h.strip("= "), lines=L)], ensure_ascii=False, indent=1), encoding="utf8")
NEW = [(0, "[curious] If Satan is free, why did he have to ask God for permission?"), (1, "Meet Job."), (6, "And then?"), (11, "[calm] So the enemy is real. But he's on a leash."), (12, "[warmly] If that gives you peace tonight, subscribe."), (13, "And the full answer is in the film. Tap the link.")]
if not (V / "new.wav").exists():
    if subprocess.run([sys.executable, "-X", "utf8", str(R / "scripts/edit_checklist.py"), str(H), "--check"]).returncode: sys.exit("STOP: first the editor's checklist")
    sys.path.insert(0, str(R / "app")); import elevenchime as e; a = e.ElevenChime(); txt = " ".join(x for _, x in NEW)
    if "new" not in jobs: jobs["new"] = "SENDING"; J.write_text(json.dumps(jobs)); jobs["new"] = a.submit_tts(txt, "oyxaSt75JW8l04MCJaSo", "eleven_v4", 1.0); J.write_text(json.dumps(jobs))
    r = a.wait(jobs["new"], poll=8, max_wait=1500); a.download(r["output_uri"], V / "new.part"); (V / "new.part").replace(V / "new.wav"); print("new voice", len(txt), "credits")
from faster_whisper import WhisperModel
nz = lambda w: re.sub(r"[^a-z0-9]", "", w.lower()); pcm = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32)
def words(f, cache=None):
    if cache: g = pickle.loads(cache.read_bytes()).get(hashlib.md5(f.read_bytes()).hexdigest())
    else: g = None
    g = g or list(WhisperModel("base.en", device="cpu", compute_type="int8").transcribe(str(f), word_timestamps=True, beam_size=5)[0]); return [(nz(w.word), w.start, w.end) for q in g for w in q.words if nz(w.word)]
def piece(x, W, text):  # cut one sentence, in the middle of the pauses around it
    T = [nz(w) for w in text.split() if nz(w)]; best = max(range(len(W) - len(T) + 1), key=lambda i: difflib.SequenceMatcher(None, T, [w[0] for w in W[i:i + len(T)]]).ratio()); i, j = best, best + len(T) - 1; r = difflib.SequenceMatcher(None, T, [w[0] for w in W[i:j + 1]]).ratio()
    a = max(W[i][1] - .12, (W[i - 1][2] + W[i][1]) / 2 if i else 0); z = min(W[j][2] + .18, (W[j][2] + W[j + 1][1]) / 2 if j + 1 < len(W) else W[j][2] + .3); print(round(r, 2), round(a, 2), round(z, 2), text[:60]); y = x[int(a * SR):int(z * SR)].copy(); f = int(.012 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); return y
fw = FILM / f"voice/act{ACT}.wav"; X, WX = pcm(fw), words(fw, FILM / "build/heard.pkl"); Y, WY = pcm(V / "new.wav"), words(V / "new.wav"); rms = lambda y: np.sqrt((y[np.abs(y) > .01] ** 2).mean()); Y = Y * rms(X) / rms(Y); D = dict(NEW); O = []
for i, l in enumerate(L):
    new = re.sub(r"\[.*?\]\s*", "", D[i]) if i in D else ""; old = l["text"].replace(new, "").strip() if new else l["text"]
    if new: O += [piece(Y, WY, new), np.zeros(int(.22 * SR), np.float32)]
    if old: O += [piece(X, WX, old), np.zeros(int(.22 * SR), np.float32)]
y = np.concatenate(O); y = y / max(1, np.abs(y).max() / .98); w = wave.open(str(V / "act1.wav"), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype(np.int16).tobytes()); w.close(); print("act1", round(len(y) / SR, 1), "s raw")
