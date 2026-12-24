"""Voice on top + one calm music flow (locked rule: 22.5 dB under the voice, few long parts, 10 s blends) + nature sounds that go down while he speaks -> build/public/film_mix.wav"""
import json, re, subprocess, wave, numpy as np; from pathlib import Path
H = Path(__file__).parent; L = H.parents[1] / "library"; SR = 48000; J = json.loads((H / "build/film_sfx.json").read_text()); C = {}
def pcm(f):
    f = str(f)
    if f not in C: C[f] = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
    return C[f]
v = pcm(H / "build/voice.wav"); N = int(J["total"] * SR); v = np.concatenate([v, np.zeros((max(0, N - len(v)), 2), np.float32)])[:N]; act = np.abs(v).max(1) > .03; vr = np.sqrt((v[act] ** 2).mean())
def env(x, s): k = int(s * SR); c = np.cumsum(np.insert(x.astype(np.float64), 0, 0)); o = (c[k:] - c[:-k]) / k; return np.concatenate([np.full(k // 2, o[0]), o, np.full(len(x) - len(o) - k // 2, o[-1])])
import importlib.util; src = (H.parent / "cinema-kit/reel_sound.py").read_text(encoding="utf8"); exec("MAP = " + re.search(r"(?m)^MAP = (.*)$", src)[1]); exec("MAP |= " + re.search(r"(?m)^MAP \|= (.*)$", src)[1])
X = np.zeros((N, 2), np.float32)
for i, (n, at, d) in enumerate(J["ev"]):
    f, lv = MAP[n]; x = pcm(L / "sfx" / f"{f}.mp3"); x = x[int(np.argmax(np.abs(x).max(1) > .03 * np.abs(x).max())):]
    if f.startswith("amb_"):
        o = (i * 7919) % (SR // 2); y = x[o:o + int((d or 2.0) * SR) + SR // 4].copy(); k = int(.12 * SR) if d else 600; y[:k] *= np.linspace(0, 1, k)[:, None]; q = min(len(y), int(.4 * SR)); y[-q:] *= np.linspace(1, 0, q)[:, None]; r = np.sqrt((y ** 2).mean()); lv -= 1
    else: y = x[:int(3.4 * SR)].copy(); q = min(len(y), int(.4 * SR)); y[-q:] *= np.linspace(1, 0, q)[:, None]; r = np.sqrt((y[:int(.4 * SR)] ** 2).mean())
    a = int(at * SR); b = min(N, a + len(y)); X[a:b] += np.clip(y[:b - a] / (r + 1e-9) * vr * 10 ** (lv / 20), -.95, .95)
on = (env(act.astype(np.float32), .10) > .25).astype(np.float32); hop = 480; g = on[::hop]; r = np.zeros(len(g)); v0 = 0.0
for i in range(len(g)): t = g[min(len(g) - 1, i + 6)]; v0 += (t - v0) * (.35 if t > v0 else .035); r[i] = v0
X *= (10 ** (-6 * np.interp(np.arange(N), np.arange(len(r)) * hop, r) / 20)).astype(np.float32)[:, None]
# music: mystery -> somber -> warm, changes at quiet turns of the story (the child is born; the morning)
S = json.loads((H / "build/words.json").read_text(encoding="utf8"))["lines"]; at = lambda t: next(l["s"] for l in S if l["text"].startswith(t)); cut = [0, at("And then, one star"), at("But on the third day"), N / SR]; Q = 10 * SR; M = np.zeros((N, 2), np.float32)
def ride(x, sec=8): e = (x.astype(np.float64) ** 2).mean(1); k = int(sec * SR); c = np.cumsum(np.insert(e, 0, 0)); o = np.sqrt(np.maximum(0, c[k:] - c[:-k]) / k); o = np.concatenate([np.full(k // 2, o[0]), o, np.full(len(e) - len(o) - k // 2, o[-1])]); return (x / np.maximum(o, o.max() * .12)[:, None]).astype(np.float32)
fade = lambda n: np.sin(np.linspace(0, np.pi / 2, n))[:, None].astype(np.float32)
for i, names in enumerate([["mystery-01", "mystery-02"], ["somber-02", "somber-01"], ["warm-01", "warm-02"]]):
    a, b = int(cut[i] * SR), min(N, int(cut[i + 1] * SR) + (Q if i < 2 else 0)); y = None; k = 0
    while y is None or len(y) < b - a:
        x = ride(pcm(L / "music" / f"{names[k % 2]}.mp3")); k += 1; y = x if y is None else np.concatenate([y[:-Q], y[-Q:] * fade(Q)[::-1] + x[:Q] * fade(Q), x[Q:]])
    y = y[:b - a].copy(); n = Q if i else SR; y[:n] *= fade(n); e = Q if i < 2 else 4 * SR; y[-e:] *= fade(e)[::-1]; M[a:b] += y
talk = np.clip(env(act.astype(np.float32), 1.6) * 1.6, 0, 1); M *= (vr * 10 ** (env(-22.5 + 3.5 - 3.5 * talk, 3.0) / 20)).astype(np.float32)[:, None]
raw = H / "build/raw.wav"
def wav(x, p): w = wave.open(str(p), "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32000).astype(np.int16).tobytes()); w.close()
f = v + X; wav(f / max(1, np.abs(f).max() / .98), raw); f = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(raw), "-af", "acompressor=threshold=-16dB:ratio=2.2:attack=8:release=160", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)[:N]
k = np.sqrt((f[act[:len(f)]] ** 2).mean()) / vr; m = f + M[:len(f)] * k; wav(m / max(1, np.abs(m).max() / .98), raw); I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(raw), "-af", "ebur128=framelog=quiet", "-f", "null", "-"], capture_output=True, text=True).stderr)[-1])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af", f"volume={-14 - I:.2f}dB,alimiter=limit=0.75:attack=4:release=80:level=0", "-ar", str(SR), str(H / "build/public/film_mix.wav")], check=True); raw.unlink()
db = lambda x: round(20 * np.log10(vr / np.sqrt((x ** 2).mean())), 1); print("under the voice: music", db(M[act]), "dB, sounds", db(X[act]), "dB; in the gaps: sounds", db(X[~act]), "dB; music parts at", [round(c) for c in cut])
