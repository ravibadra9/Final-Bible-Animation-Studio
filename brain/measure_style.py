"""Measure a rendered video the SAME way the 4 latest Bible Animations videos were measured (2026-12-13).

    python -X utf8 -I brain/measure_style.py <video.mp4> [mix.wav]

Picture: every 0.2 s a 64x36 grey frame; the mean pixel change between neighbours. A change > 18 = a cut.
Sound (optional mix.wav): 2048-sample blocks; onsets (+8 dB jumps), low hits (<150 Hz +10 dB), high hits (>5 kHz +10 dB),
and the bed: how far the quiet 10 % sits under the median (their videos ~12 dB; silent gaps = ~17 dB+).
Targets = the 4 latest videos (lT9lah3n8wk, lmWp8x2bJgw, f8WkeH61qsA, gnxFB8lU7fk), first 2 minutes each.
"""
import sys
import wave

import cv2
import numpy as np

REF = {  # measured in the browser on the real videos (first 120 s), 2026-12-13
    "motion_in_shot": (5.35, 6.13),   # Ocean 5.35 · Case 6.13 · Christmas 5.55 · Trees 5.41
    "median_step": (4.25, 5.43),
    "still_share": (0.0, 0.01),
    "median_shot_s": (2.6, 5.0),
    "brightness": (122, 147),
    "cut_hit_pct": 92,
    "bed_gap_db": 12.0,
}


def picture(path):
    v = cv2.VideoCapture(path)
    fps, n = v.get(cv2.CAP_PROP_FPS), int(v.get(cv2.CAP_PROP_FRAME_COUNT))
    prev, rows = None, []
    for t in np.arange(0.05, min(120, n / fps - 0.1), 0.2):
        v.set(cv2.CAP_PROP_POS_FRAMES, int(t * fps))
        ok, im = v.read()
        if not ok:
            break
        g = cv2.cvtColor(cv2.resize(im, (64, 36), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.float32)
        rows.append((t, float(np.mean(np.abs(g - prev))) if prev is not None else 0.0, float(g.mean())))
        prev = g
    d = np.array([r[1] for r in rows[1:]])
    cuts = [rows[i + 1][0] for i in np.where(d > 18)[0]]
    shots, last = [], 0.0
    for c in cuts:
        if c - last > 0.45:
            shots.append(c - last)
        last = c
    ins = d[(d <= 18) & (d > 0)]
    return {"motion_in_shot": round(float(ins.mean()), 2), "median_step": round(float(np.median(d)), 2),
            "still_share": round(float((ins < 0.3).mean()), 2), "median_shot_s": round(float(np.median(shots)), 1) if shots else None,
            "brightness": round(float(np.mean([r[2] for r in rows])), 0)}, cuts


def sound(path, cuts):
    from scipy.signal import butter, sosfilt
    w = wave.open(path)
    sr, ch = w.getframerate(), w.getnchannels()
    a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    if ch > 1:
        a = a.reshape(-1, ch).mean(1)
    a = a[: int(120 * sr)]
    lo = sosfilt(butter(2, 150, "low", fs=sr, output="sos"), a)
    hi = sosfilt(butter(2, 5000, "high", fs=sr, output="sos"), a)
    B = 2048
    db = lambda x: 10 * np.log10(np.mean(x ** 2) + 1e-12)  # noqa: E731
    R = np.array([(i / sr, db(a[i:i + B]), db(lo[i:i + B]), db(hi[i:i + B])) for i in range(0, len(a) - B, B)])
    W = max(1, round(0.25 / (B / sr)))
    on = []
    for i in range(W, len(R)):
        m = R[i - W:i].mean(0)
        if R[i, 1] - m[1] >= 8 or (R[i, 2] - m[2] >= 10 and R[i, 2] > -40) or (R[i, 3] - m[3] >= 10 and R[i, 3] > -45):
            if not on or R[i, 0] - on[-1] > 0.3:
                on.append(R[i, 0])
    hit = sum(1 for c in cuts if any(abs(t - c) <= 0.25 for t in on))
    return {"onsets_per_min": round(len(on) / (R[-1, 0] / 60), 1), "cut_hit_pct": round(100 * hit / max(1, len(cuts))),
            "bed_gap_db": round(float(np.median(R[:, 1]) - np.percentile(R[:, 1], 10)), 1)}


def main():
    pic, cuts = picture(sys.argv[1])
    out = dict(pic)
    if len(sys.argv) > 2:
        out.update(sound(sys.argv[2], cuts))
    print("ours vs the 4 latest Bible Animations videos")
    for k, v in out.items():
        ref = REF.get(k, "-")
        ok = ""
        if k == "motion_in_shot":
            ok = "✓" if v >= 5.0 else "✗ too still"
        elif k == "still_share":
            ok = "✓" if v <= 0.02 else "✗"
        elif k == "cut_hit_pct":
            ok = "✓" if v >= 85 else "✗"
        elif k == "bed_gap_db":
            ok = "✓" if v <= 14 else "✗ gaps too silent"
        print(f"  {k:16} ours {v!s:8} theirs {ref!s:14} {ok}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
