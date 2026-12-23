"""Which music tracks belong together: energy, steadiness, brightness, beat strength, key. Free. usage: music_match.py"""
import subprocess, numpy as np; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor
SR = 22050; N = 4096; H = 1024; K = "C C# D D# E F F# G G# A A# B".split(); D = Path(__file__).parents[1] / "library/music"
maj = np.array([6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88]); mi = np.array([6.33,2.68,3.52,5.38,2.6,3.53,2.54,4.75,3.98,2.69,3.34,3.17])
def one(f):
    x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",str(f),"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout, np.float32)
    P = np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x, N)[::H] * np.hanning(N))); b = np.fft.rfftfreq(N, 1/SR); ok = (b > 60) & (b < 2000); pc = (np.round(12*np.log2(b[ok]/440)) + 9).astype(int) % 12
    c = np.array([(P[:, ok][:, pc == i] ** 2).sum() for i in range(12)]) ** .5; s = [(np.corrcoef(np.roll(t, k), c)[0, 1], K[k] + n) for t, n in ((maj, ""), (mi, "m")) for k in range(12)]
    s4 = SR * 4; e = 20*np.log10(np.sqrt((x[:len(x)//s4*s4].reshape(-1, s4) ** 2).mean(1)) + 1e-6); fl = np.maximum(0, np.diff(np.log(P + 1e-3), axis=0)).mean(1)
    return f.stem, len(x)/SR, e.mean(), e.max() - np.percentile(e, 10), (P*b).sum()/P.sum(), fl.std()*100, max(s), " ".join("%d" % (v - e.mean()) for v in e[::max(1, len(e)//14)])
if __name__ == "__main__":
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(one, sorted(D.glob("*.mp3"))): print(f"{r[0]:12s} {r[1]:5.0f}s  loud {r[2]:.0f}  swing {r[3]:4.1f} dB  bright {r[4]:5.0f}  beat {r[5]:4.1f}  key {r[6][1]:3s} ({r[6][0]:.2f})  shape {r[7]}")
