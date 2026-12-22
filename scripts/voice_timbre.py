"""Rank voice samples by how close they SOUND to a target (tone colour + pitch). Free, local.
usage: python voice_timbre.py <out.json> <target.mp3>[,<target2>] <file or folder> ..."""
import sys, json, subprocess, numpy as np
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
SR = 16000; N = 512; H = 160
def mel(n=30, lo=80, hi=5500):
    m = lambda f: 2595 * np.log10(1 + f / 700); p = 700 * (10 ** (np.linspace(m(lo), m(hi), n + 2) / 2595) - 1)
    b = np.fft.rfftfreq(N, 1 / SR); F = np.zeros((n, len(b)))
    for i in range(n): F[i] = np.clip(np.minimum((b - p[i]) / (p[i+1] - p[i]), (p[i+2] - b) / (p[i+2] - p[i+1])), 0, None)
    return F
MF = mel(); D = np.cos(np.pi / 30 * (np.arange(30) + .5)[None] * np.arange(1, 20)[:, None])
def load(f, a=0, d=60):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(d), "-i", str(f), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(r, np.float32)
def feats(x):
    if len(x) < SR * 3: return None
    fr = np.lib.stride_tricks.sliding_window_view(x, N)[::H] * np.hanning(N); P = np.abs(np.fft.rfft(fr)) ** 2
    e = 10 * np.log10(P.sum(1) + 1e-9); k = e > np.percentile(e, 95) - 22
    C = np.log(P @ MF.T + 1e-8) @ D.T
    L = np.lib.stride_tricks.sliding_window_view(x, 1024)[::H]; k2 = k[:len(L)]; L = L[k2] - L[k2].mean(1, keepdims=True)
    A = np.fft.irfft(np.abs(np.fft.rfft(L, 2048)) ** 2)[:, :400]; A = A / (A[:, :1] + 1e-9)
    lo, hi = SR // 300, SR // 65; q = A[:, lo:hi].argmax(1) + lo; v = A[np.arange(len(A)), q] > .5; f0 = SR / q[v]
    st = 12 * np.log2(f0 / np.median(f0)); 
    return dict(m=C[k].mean(0), s=C[k].std(0), f0=float(np.median(f0)), rng=float(np.percentile(st, 90) - np.percentile(st, 10)), n=int(k.sum()))
def dist(a, b, W):
    return float(np.sqrt((((a["m"] - b["m"]) / W) ** 2).mean()) + .5 * np.sqrt((((a["s"] - b["s"]) / W) ** 2).mean()) + .12 * abs(12 * np.log2(a["f0"] / b["f0"])))
if __name__ == "__main__":
    T = sys.argv[2].split(","); fs = []
    for a in sys.argv[3:]:
        p = Path(a); fs += sorted(p.glob("*.mp3")) if p.is_dir() else [p]
    with ThreadPoolExecutor(6) as ex: R = list(ex.map(lambda f: feats(load(f)), T + [str(f) for f in fs]))
    tg = R[:len(T)]; R = [(f, r) for f, r in zip(fs, R[len(T):]) if r]
    W = np.std([r["m"] for _, r in R], 0) + 1e-6
    if len(tg) > 1: print("targets among themselves", round(dist(tg[0], tg[1], W), 2))
    print("target pitch", [round(t["f0"]) for t in tg], "range", [round(t["rng"], 1) for t in tg])
    out = sorted(({"file": str(f), "d": round(float(np.mean([dist(r, t, W) for t in tg])), 3), "f0": round(r["f0"]), "rng": round(r["rng"], 1)} for f, r in R), key=lambda z: z["d"])
    json.dump(out, open(sys.argv[1], "w")); np.save(sys.argv[1] + ".npy", {str(f): r for f, r in R} | {"W": W, "T": tg}, allow_pickle=True)
