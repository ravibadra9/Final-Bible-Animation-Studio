"""Does this PC have everything? Checks tools, packages, cast, voice key, and renders one real second with the engine. usage: selftest.py"""
import json, shutil, subprocess, sys, importlib; from pathlib import Path
R = Path(__file__).resolve().parents[1]; bad = []; LIN = sys.platform.startswith("linux"); SETUP = "bash SETUP_LINUX.sh" if LIN else "SETUP_NEW_PC.bat"
def ok(n, v, fix=""): print(("[OK] " if v else "[X]  ") + n + ("" if v else "   -> " + fix)); (v or bad.append(n))
for t, f in (("git", "winget install Git.Git"), ("node", "winget install OpenJS.NodeJS.LTS"), ("ffmpeg", "winget install Gyan.FFmpeg"), ("ffprobe", "winget install Gyan.FFmpeg"), ("bash", "comes with Git: C:\\Program Files\\Git\\bin")): ok(t, shutil.which(t) or (t == "bash" and Path("C:/Program Files/Git/bin/bash.exe").exists()), SETUP if LIN else f)
for m in ("cv2", "numpy", "scipy", "PIL", "requests", "keyring", "faster_whisper", "reportlab"):
    try: importlib.import_module(m); v = True
    except Exception: v = False
    ok("python package " + m, v, f"run {SETUP} again")
try:
    from faster_whisper import decode_audio; v = len(decode_audio(str(R / "library/sfx/ding.mp3"))) > 1000
except Exception: v = False
ok("reads sound (word timing)", v, f"run {SETUP} again"); ok("render engine", (R / "engine/node_modules/remotion").exists(), f"run {SETUP} again"); A = R / "projects/why-god-created-lucifer/build"; ok("our cast", (A / "art.json").exists() and len(list((A / "public/art").glob("*"))) > 150, "scripts/build_cast.py")
sys.path.insert(0, str(R / "app"))
try:
    import elevenchime; key = bool(elevenchime.get_key())
except Exception: key = False
print("[OK] voice key" if key else "[ ]  voice key is not saved yet: " + ("bash scripts/set_key.sh" if LIN else "scripts/save_ec_key.py") + " (only the owner types it)")
if not bad:
    T = R / "projects/_selftest"; T.mkdir(exist_ok=True); s = dict(d=1.0, layers=[], texts=[], fx=[], dev=[dict(k="window", at=0, x=960, y=590, s=.84, id="t", lit=[-9, -9, -9, -9], pic="art/bg-heaven-gate-01.jpg", you="art/ch-viewer-01.png")], cam=dict(z=[1, 1.05]), trans="cut", sfx=[], shake=[], color="#6a58c4")
    (T / "t.json").write_text(json.dumps(dict(video=dict(fps=30, scenes=[s], logo="logo.png")))); r = subprocess.run(f'npx remotion render src/flat/index.tsx Flat "{T / "test.mp4"}" --props="{T / "t.json"}" --public-dir="{A / "public"}" --muted --gl={"swangle" if LIN else "angle"} --log=error', cwd=R / "engine", shell=True, capture_output=True, text=True, encoding="utf8", errors="replace")
    ok("test video (projects/_selftest/test.mp4)", (T / "test.mp4").exists() and r.returncode == 0, (r.stderr or r.stdout)[-300:])
print("\nTHIS PC IS READY." if not bad else "\nNOT READY: " + ", ".join(bad)); sys.exit(bool(bad))
