"""OUR OWN NATURE SOUNDS, made from numbers (free, no licence): rain, storm, sea, fire ... -> library/sfx/amb_*.mp3. In films: sfx=["amb_rain", "thunder@5:storm"]"""
import numpy as np, subprocess, wave; from pathlib import Path
O = Path(__file__).resolve().parents[2] / "library/sfx"; SR = 48000; R = np.random.default_rng(7); N = SR * 5; t = np.arange(N) / SR
def nz(lo, hi, tilt=0.0, n=N):
    f = np.fft.rfftfreq(n, 1 / SR); s = np.exp(2j * np.pi * R.random(len(f))); g = 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4) * np.maximum(f, 20) ** tilt; x = np.fft.irfft(s * g, n); return x / (np.abs(x).std() + 1e-9) / 3
def slow(lo, hi, rate):  # a level that moves gently
    k = int(5 * rate) + 3; return np.interp(t, np.linspace(0, 5, k), R.uniform(lo, hi, k))
def dots(rate, lo, hi, dec, amp=1.0):  # many small clicks: drops, crackle
    x = np.zeros(N + SR)
    for p in R.integers(0, N, int(rate * 5)):
        m = int(dec * R.uniform(.5, 2) * SR) + 40; q = np.arange(m) / SR; f = R.uniform(lo, hi); x[p:p + m] += amp * R.uniform(.15, 1) ** 2 * np.sin(2 * np.pi * f * q) * np.exp(-q / dec * 2.2)
    return x[:N]
def st(f): return np.stack([f(), f()], 1)
def whoo(c, w):  # wind that sings
    f = c + w * np.interp(t, np.linspace(0, 5, 12), R.uniform(-1, 1, 12)); return np.sin(2 * np.pi * np.cumsum(f) / SR) * nz(1, 9)
S = dict(
    amb_rain=lambda: nz(900, 9000, -.25) * .55 + dots(420, 1800, 7000, .004, .5) + nz(120, 500) * .12,
    amb_rain_soft=lambda: nz(2200, 9000, -.3) * .28 + dots(120, 2200, 6000, .006, .5),
    amb_storm=lambda: nz(500, 6000, -.3) * .5 * slow(.6, 1.2, 2) + nz(60, 420, -.4) * slow(.3, 1.2, 1.6) * .8 + whoo(420, 160) * .3,
    amb_wind=lambda: nz(90, 700, -.4) * slow(.25, 1.1, 1.4) * .8 + whoo(520, 200) * .32 * slow(.2, 1, 1.5),
    amb_sea=lambda: nz(120, 3200, -.55) * (.35 + .65 * np.clip(np.sin(2 * np.pi * (t / 3.4 + .05)), 0, 1) ** 1.5) + nz(40, 180, -.3) * .4 + nz(2500, 9000, -.3) * .22 * np.clip(np.sin(2 * np.pi * (t / 3.4 - .06)), 0, 1) ** 2,
    amb_fire=lambda: nz(60, 420, -.5) * slow(.5, 1.1, 9) * .75 + nz(1200, 6000, -.3) * .10 + dots(34, 900, 4200, .006, 1.5) + dots(9, 300, 900, .02, 1.2),
    amb_fire_soft=lambda: nz(60, 300, -.5) * slow(.4, 1, 7) * .3 + dots(16, 900, 3600, .006, 1.1),
    amb_deep=lambda: nz(30, 170, -.6) * .9 + dots(7, 260, 620, .05, .5) + np.sin(2 * np.pi * 52 * t) * .12 * slow(.3, 1, 1),
    amb_quake=lambda: nz(22, 110, -.3) * slow(.5, 1.3, 7) * 1.2 + dots(22, 90, 420, .03, .9),
    amb_stone=lambda: nz(70, 900, -.55) * slow(.2, 1.3, 11) + dots(40, 200, 1300, .012, .8),
    amb_swarm=lambda: sum(np.sign(np.sin(2 * np.pi * np.cumsum(v + 9 * np.interp(t, np.linspace(0, 5, 20), R.uniform(-1, 1, 20))) / SR)) for v in np.full((1, N), 1.0) * 0 + R.uniform(120, 260, (9, 1))) * .045 * slow(.5, 1.2, 4) + nz(2600, 7000) * .16 * slow(.5, 1.2, 6),
    amb_leaves=lambda: nz(2400, 9000, -.1) * slow(.05, .8, 5) * .4 + dots(60, 2600, 7000, .004, .35),
    amb_flag=lambda: nz(120, 1400, -.5) * (.25 + .9 * np.abs(np.sin(2 * np.pi * 2.3 * t + 1.2 * np.sin(5 * t))) ** 3),
    amb_wings=lambda: nz(300, 2600, -.4) * np.clip(np.sin(2 * np.pi * 7.5 * t + np.sin(3 * t)), 0, 1) ** 2 * slow(.4, 1, 3),
    amb_scan=lambda: (np.sin(2 * np.pi * 440 * t + 3 * np.sin(2 * np.pi * 6 * t)) * .12 + np.sin(2 * np.pi * 880 * t) * .05 * (np.sin(2 * np.pi * 11 * t) > 0) + nz(3000, 8000) * .05),
    amb_film=lambda: nz(700, 5000, -.2) * .12 + dots(24, 700, 2400, .008, .5) * 1.0 + np.clip(np.sin(2 * np.pi * 12 * t), .8, 1) * nz(400, 3000) * .5,
    amb_crowd=lambda: sum(nz(c, c * 1.6) * slow(.05, 1, 9) for c in (220, 340, 480, 700, 1100)) * .3,
    amb_pencil=lambda: nz(1800, 7000, -.2) * np.clip(np.sin(2 * np.pi * 3.1 * t + 2 * np.sin(4 * t)), 0, 1) ** .7 * .5,
    amb_ice=lambda: dots(26, 1800, 6800, .03, .9) + nz(3000, 9000) * .08 * slow(.2, 1, 8),
)
def save(n, x):
    x = x / np.abs(x).max() * .85; k = int(.06 * SR); x[:k] *= np.linspace(0, 1, k)[:, None]; x[-SR // 2:] *= np.linspace(1, 0, SR // 2)[:, None]; w = O / f"{n}.wav"
    f = wave.open(str(w), "wb"); f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((x * 32767).astype(np.int16).tobytes()); f.close()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(w), "-b:a", "160k", str(O / f"{n}.mp3")], check=True); w.unlink()
if __name__ == "__main__":
    for n, g in S.items(): save(n, st(g))
    print(len(S), "nature sounds in library/sfx")
