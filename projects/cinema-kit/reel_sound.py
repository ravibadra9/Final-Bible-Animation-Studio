"""Sound of the reel: one calm music flow (3 parts, slow blends) + nature and hits exactly on the pictures -> build/reel100.wav"""
import json, subprocess, sys, wave, re, numpy as np; from pathlib import Path
H = Path(__file__).parent; NAME = sys.argv[1] if len(sys.argv) > 1 else "reel100"; L = H.parents[1] / "library"; SR = 48000; J = json.loads((H / f"build/{NAME}_sfx.json").read_text()); N = int(J["total"] * SR); C = {}
def pcm(f):
    f = str(f)
    if f not in C: C[f] = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
    return C[f]
MAP = {k: ("amb_" + k, v) for k, v in dict(rain=-9, rain_soft=-13, storm=-7, wind=-12, fire=-8, fire_soft=-11, deep=-9, quake=-5, stone=-7, swarm=-10, leaves=-13, flag=-10, wings=-10, scan=-14, film=-11, crowd=-13, pencil=-11, ice=-10).items()}
MAP |= dict(heart=("heartbeat", -5), ocean=("amb_sea", -8), water=("amb_sea", -11), whoosh=("curtain_whoosh", -9), boom=("boom_low", -3), choir=("choir_swell", -11), shimmer=("sparkle", -13), thunder=("thunder", -2), glass=("why_break", -5), hit=("hit", -6), dark=("why_shadow", -8), drop=("pop", -9), splash=("amb_sea", -4), page=("page_turn", -6), rip=("paper_snap", -5), shutter=("click", -5), glitch=("typing", -10), )
X = np.zeros((N, 2), np.float32); BUS = 10 ** (-16 / 20)
for i, (n, at, d) in enumerate(J["ev"]):
    f, lv = MAP[n]; x = pcm(L / "sfx" / f"{f}.mp3"); x = x[int(np.argmax(np.abs(x).max(1) > .03 * np.abs(x).max())):]; amb = f.startswith("amb_")
    if amb: o = (i * 7919) % (SR // 2); x = x[o:o + int((d or 2.0) * SR) + SR // 5]; y = x.copy(); k = int(.12 * SR) if d else 600; y[:k] *= np.linspace(0, 1, k)[:, None]; q = min(len(y), int(.35 * SR)); y[-q:] *= np.linspace(1, 0, q)[:, None]; r = np.sqrt((y ** 2).mean())
    else: y = x[:int(3.4 * SR)].copy(); q = min(len(y), int(.4 * SR)); y[-q:] *= np.linspace(1, 0, q)[:, None]; r = np.sqrt((y[:int(.4 * SR)] ** 2).mean())
    a = int(at * SR); b = min(N, a + len(y)); X[a:b] += np.clip(y[:b - a] / (r + 1e-9) * BUS * 10 ** ((lv + 7) / 20), -1.2, 1.2)
# music: the locked chain mystery -> somber -> warm, 10 s blends
T = J["total"]; cut = [0, T * .38, T * .68, T] if T > 180 else [0, T]; M = np.zeros((N, 2), np.float32); q = 10 * SR
for i, names in enumerate([["mystery-01", "mystery-02"], ["somber-02", "somber-01"], ["warm-01", "warm-02"]][:len(cut) - 1]):
    a, b = int(cut[i] * SR), min(N, int(cut[i + 1] * SR) + (q if i + 2 < len(cut) else 0)); y = np.zeros((0, 2), np.float32); k = 0
    while len(y) < b - a:
        x = pcm(L / "music" / f"{names[k % 2]}.mp3"); k += 1
        if len(y): w = np.sin(np.linspace(0, np.pi / 2, q))[:, None].astype(np.float32); y = np.concatenate([y[:-q], y[-q:] * w[::-1] + x[:q] * w, x[q:]])
        else: y = x.copy()
    y = y[:b - a].copy(); y /= np.sqrt((y ** 2).mean()) + 1e-9; w = np.sin(np.linspace(0, np.pi / 2, q if i else SR))[:, None]; y[:len(w)] *= w; e = q if i + 2 < len(cut) else 4 * SR; y[-e:] *= np.sin(np.linspace(np.pi / 2, 0, e))[:, None]; M[a:b] += y
raw = H / "build/raw.wav"; m = X + M * 10 ** (-25 / 20); m /= max(1, np.abs(m).max() / .98); w = wave.open(str(raw), "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32000).astype(np.int16).tobytes()); w.close()
I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(raw), "-af", "ebur128=framelog=quiet", "-f", "null", "-"], capture_output=True, text=True).stderr)[-1])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af", f"volume={-15 - I:.2f}dB,alimiter=limit=0.8:attack=4:release=90:level=0", "-ar", "48000", str(H / f"build/{NAME}.wav")], check=True); raw.unlink(); print("sounds", len(J["ev"]), "length", round(T, 1), "raw loudness", I)
