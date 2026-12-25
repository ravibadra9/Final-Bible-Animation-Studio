"""THE RENDER, LOCKED (owner, 2026-12-24): always on the graphics card, on both cards when that is faster. The film is cut into pieces; every card takes the next piece when it is free; then the pieces are joined (nothing is encoded twice) and the sound is added.
  python scripts/render_gpu.py <film.json> <public folder> <out.mp4> [--cards both|nvidia|intel] [--frames a-b] [--crf 18] [--scale 1]
NVIDIA = Chrome with Vulkan, Intel = Chrome with Direct3D (--gl=angle). Without an NVIDIA card (or on Linux) only the normal way is used."""
import argparse, json, os, shutil, subprocess, sys, threading, time; from pathlib import Path
R = Path(__file__).resolve().parents[1]; A = argparse.ArgumentParser(); [A.add_argument(x) for x in ("json", "public", "out")]; A.add_argument("--cards", default="nvidia"); A.add_argument("--frames"); A.add_argument("--crf", default="18"); A.add_argument("--scale", default="1"); A.add_argument("--piece", type=int, default=0); A.add_argument("--conc", type=int, default=0); a = A.parse_args()
V = json.loads(Path(a.json).read_text(encoding="utf8")); v = V["video"]; fps = v["fps"]; audio = v.pop("audio", None); total = round(sum(s["d"] for s in v["scenes"]) * fps); f0, f1 = map(int, a.frames.split("-")) if a.frames else (0, total - 1)
out = Path(a.out).resolve(); out.parent.mkdir(parents=True, exist_ok=True); W = out.parent / f"_{out.stem}_pieces"; shutil.rmtree(W, ignore_errors=True); W.mkdir(); (W / "v.json").write_text(json.dumps(V), encoding="utf8")
try: nv = "NVIDIA" in subprocess.run(["nvidia-smi", "-L"], capture_output=True, text=True).stdout or bool(shutil.which("nvidia-smi"))
except OSError: nv = False
# FULL POWER, LOCKED (owner, 2026-12-26). Measured on the RTX 4050 laptop: on battery Windows holds the card at 780 MHz and 10 watt, and MORE windows are slower (300 frames: 6 windows 35 s, 10 windows 85 s).
def on_battery():
    try:
        import ctypes; b = (ctypes.c_ubyte * 12)(); return bool(ctypes.windll.kernel32.GetSystemPowerStatus(b)) and b[0] == 0
    except (AttributeError, OSError): return False
BAT = on_battery(); print("POWER: " + ("BATTERY! The graphics card runs at half speed. Plug in the charger." if BAT else "plugged in, the graphics card may use its full power"), flush=True)
try: import ctypes; ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)  # the PC does not fall asleep during a render
except (AttributeError, OSError): pass
# memory decides too (2026-12-26, charger in, 2.5 GB free: 6 windows 37 s, 10 windows 59 s for the same 300 frames). Close Chrome before a long render.
def free_ram():
    try: import psutil; return psutil.virtual_memory().available / 1e9
    except ImportError: return 8.0
RAM = free_ram(); print(f"FREE MEMORY: {RAM:.1f} GB" + (" is little: close Chrome and other programs, the render gets faster" if RAM < 4 else ""), flush=True)
linux = sys.platform.startswith("linux"); cpu = os.cpu_count() or 8; C = [("linux", "swangle", max(2, cpu // 2))] if linux else [c for c in [("nvidia", "vulkan", a.conc or min(10, cpu // 2, 6 if BAT else 99, max(3, int(RAM * 2.4)))), ("intel", "angle", 4)] if (a.cards == "both" or c[0] == a.cards) and (c[0] != "nvidia" or nv)] or [("graphics card", "angle", min(8, cpu // 2))]
n = f1 - f0 + 1; size = a.piece or (n if len(C) == 1 else max(90, n // 12)); P = [(k, min(f1, k + size - 1)) for k in range(f0, f1 + 1, size)]; P = P[:-1] if len(P) > 1 and P[-1][1] - P[-1][0] < 30 and not P.__setitem__(-2, (P[-2][0], P[-1][1])) else P
todo = list(enumerate(P)); lock = threading.Lock(); bad = []; did = {}
def card(name, gl, conc):
    while not bad:
        with lock:
            if not todo: return
            i, (x, y) = todo.pop(0)
        t = time.time(); r = subprocess.run(f'npx remotion render src/flat/index.tsx Flat "{W / f"p{i:03}.mp4"}" --props="{W / "v.json"}" --public-dir="{Path(a.public).resolve()}" --frames={x}-{y} --muted --gl={gl} --concurrency={conc} --crf={a.crf} --scale={a.scale} --timeout=180000 --log=error', cwd=R / "engine", shell=True, capture_output=True, text=True, encoding="utf8", errors="replace")
        if (r.returncode or not (W / f"p{i:03}.mp4").exists()) and conc > 3:  # the card was full (seen on a GTX 1660 SUPER with 10 windows): the same piece again with half the windows
            conc = max(3, conc // 2); print(f"{name}: the card was full, again with {conc} windows", flush=True); (W / f"p{i:03}.mp4").unlink(missing_ok=True)
            with lock: todo.insert(0, (i, (x, y)))
            continue
        if r.returncode or not (W / f"p{i:03}.mp4").exists(): bad.append(f"{name}: {(r.stderr or r.stdout)[-900:]}"); return
        d = time.time() - t; q = did.setdefault(name, [0, 0.0]); q[0] += y - x + 1; q[1] += d; print(f"{name}: frames {x}-{y} in {d:.0f} s ({(y - x + 1) / d:.1f} per second)", flush=True)
t0 = time.time(); T = [threading.Thread(target=card, args=c) for c in C]; [t.start() for t in T]; [t.join() for t in T]
if bad: sys.exit("RENDER FAILED " + bad[0])
(W / "l.txt").write_text("".join(f"file 'p{i:03}.mp4'\n" for i in range(len(P)))); snd = ["-ss", str(f0 / fps), "-i", str(Path(a.public) / audio)] if audio and (Path(a.public) / audio).exists() else []
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(W / "l.txt"), *snd, "-map", "0:v", *(["-map", "1:a", "-c:a", "aac", "-b:a", "256k"] if snd else []), "-c:v", "copy", "-t", str(n / fps), "-movflags", "+faststart", str(out)], check=True); shutil.rmtree(W)
print(f"FINISHED {out.name}: {n} frames in {time.time() - t0:.0f} s, " + ", ".join(f"{k} {q[0]} frames" for k, q in did.items()))
