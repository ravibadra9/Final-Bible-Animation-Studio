"""Black disclaimer page in front of a finished film, read very fast (owner, 2026-12-26). Nothing of the film is drawn again.
usage: disclaimer.py projects/<slug> [--in out/film.mp4]   text: projects/<slug>/disclaimer.txt (one line = one line on the page; # = the title)
1 voice (Jonathon, ordered once, voice/disclaimer.wav)  2 page as long as the fast voice  3 joined: picture copied, sound encoded once from the wav files.
Result: out/film_1080p.mp4, the film before stays as out/_without_page.mp4. Prints the length of the page: chapters and subtitles move by that."""
import json, subprocess, sys, wave; from pathlib import Path
R = Path(__file__).resolve().parents[1]; P = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(R / "app")); SPEED = 3.0; B = P / "build"; SR = 48000  # owner: 3x (4x was too fast)
F = P / (sys.argv[sys.argv.index("--in") + 1] if "--in" in sys.argv else "out/film_1080p.mp4"); run = lambda *c: subprocess.run([str(x) for x in c], check=True, capture_output=True, text=True, encoding="utf8").stdout
L = [l.strip() for l in (P / "disclaimer.txt").read_text(encoding="utf8").splitlines() if l.strip()]; title = next((l[1:].strip() for l in L if l[0] == "#"), "DISCLAIMER"); L = [l for l in L if l[0] != "#"]; say = title.capitalize() + ". " + " ".join(L)
V, J = P / "voice/disclaimer.wav", P / "voice/disclaimer.json"
if not V.exists():
    import elevenchime as e; a = e.ElevenChime()
    if not J.exists(): J.write_text(json.dumps(dict(job=a.submit_tts(say, "oyxaSt75JW8l04MCJaSo", "eleven_v4", 1.0), text=say)), encoding="utf8"); print("voice ordered:", len(say), "credits")
    r = a.wait(json.loads(J.read_text(encoding="utf8"))["job"], poll=5, max_wait=600); t = V.with_suffix(".part"); a.download(r["output_uri"], t); t.replace(V)
f = B / "disc_voice.wav"; run("ffmpeg", "-v", "error", "-y", "-i", V, "-af", f"silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,atempo=2,atempo={SPEED / 2},loudnorm=I=-15:TP=-1.5", "-ar", SR, "-ac", 2, "-c:a", "pcm_s16le", f)
with wave.open(str(f)) as w: sec = w.getnframes() / SR
from PIL import Image; Image.new("RGB", (1920, 1080), (0, 0, 0)).save(B / "public/art/_black.png")   # a plain colour would get rays
n = round((sec + .75) * 30); d = n / 30; y0 = 540 - 80 * (len(L) - 1) / 2 + 70
X = [dict(k="quiet", text=title, x=960, y=y0 - 170, s=100, at=-1)] + [dict(k="quiet", text=l, x=960, y=y0 + 80 * i, s=46, at=-1) for i, l in enumerate(L)]
(B / "disc.json").write_text(json.dumps(dict(video=dict(fps=30, scenes=[dict(d=d, bg="art/_black.png", layers=[], texts=X, fx=[], dev=[], cam=dict(z=[1, 1]), trans="cut", shake=[])]))), encoding="utf8")
subprocess.run([sys.executable, "-X", "utf8", R / "scripts/render_gpu.py", B / "disc.json", B / "public", B / "disc.mp4"], check=True)
wav = B / "disc_all.wav"; run("ffmpeg", "-v", "error", "-y", "-i", f, "-i", B / "public/film_mix.wav", "-filter_complex", f"[0]adelay=250:all=1,apad,atrim=0:{d}[a];[1]aformat=sample_rates={SR}:channel_layouts=stereo[b];[a][b]concat=n=2:v=0:a=1", "-c:a", "pcm_s16le", wav)
(B / "disc.txt").write_text(f"file '{(B / 'disc.mp4').as_posix()}'\nfile '{F.as_posix()}'\n", encoding="utf8"); frames = lambda q: int(run("ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", q).strip().strip(",")); old = frames(F); O = P / "out/_new.mp4"
run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", B / "disc.txt", "-i", wav, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-t", (n + old) / 30, "-movflags", "+faststart", O); assert frames(O) == n + old, (frames(O), n, old)
print(f"PAGE {d:.3f} s, voice {sec:.2f} s at {SPEED:g}x, film {(n + old) / 30:.2f} s -> {O.name} (look at it, then rename)")
