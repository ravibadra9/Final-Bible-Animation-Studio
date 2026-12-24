"""Draws only some shots of a finished film again and puts them in (no new full render). Same shot times and same sound needed.
usage: patch_film.py projects/<slug> 47,94,143   (shot numbers of build/film.json)   -> out/film_1080p.mp4, the old one stays as out/_before_patch.mp4"""
import json, subprocess, sys, shutil; from pathlib import Path
R = Path(__file__).resolve().parents[1]; P = Path(sys.argv[1]).resolve(); I = [int(x) for x in sys.argv[2].split(",")]; F = P / "out/film_1080p.mp4"; W = P / "out/_patch"; shutil.rmtree(W, ignore_errors=True); W.mkdir()
run = lambda *c: subprocess.run([str(x) for x in c], check=True, capture_output=True, text=True).stdout
v = json.loads((P / "build/film.json").read_text(encoding="utf8"))["video"]; fps = v["fps"]; S = v["scenes"]; st = json.loads((P / "build/film_sfx.json").read_text())["starts"]; total = round(sum(s["d"] for s in S) * fps)
K = [round(float(x.strip(",")) * fps) for x in run("ffprobe", "-v", "error", "-select_streams", "v", "-skip_frame", "nokey", "-show_entries", "frame=pts_time", "-of", "csv=p=0", F).split()] + [total]
G = []   # ranges from key picture to key picture; 20 frames more on both sides for the transitions
for i in sorted(I):
    a, b = round(st[i] * fps) - 20, round((st[i] + S[i]["d"]) * fps) + 20; a = max(k for k in K if k <= max(a, 0)); b = min(k for k in K if k >= min(b, total))
    if G and a <= G[-1][1]: G[-1][1] = max(b, G[-1][1])
    else: G.append([a, b])
cut = [x for x in sorted({y for g in G for y in g}) if 0 < x < total]; run("ffmpeg", "-v", "error", "-y", "-i", F, "-map", "0:v", "-c", "copy", "-f", "segment", "-segment_frames", ",".join(map(str, cut)), "-reset_timestamps", "1", W / "old%03d.mp4")
E = [0, *cut, total]; L = []
for k, (a, b) in enumerate(zip(E, E[1:])):
    f = W / f"old{k:03}.mp4"
    if [a, b] in G: f = W / f"new{k:03}.mp4"; subprocess.run([sys.executable, R / "scripts/render_gpu.py", P / "build/film.json", P / "build/public", f, "--frames", f"{a}-{b - 1}"], check=True)
    n = int(run("ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f).strip().strip(",")); assert n == b - a, (f.name, n, b - a); L.append(f"file '{f.name}'")
(W / "l.txt").write_text("\n".join(L)); O = P / "out/_new.mp4"
run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", W / "l.txt", "-i", F, "-map", "0:v:0", "-map", "1:a:0", "-c", "copy", "-movflags", "+faststart", O)
n = int(run("ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", O).strip().strip(",")); assert n == total, (n, total)
F.replace(P / "out/_before_patch.mp4"); O.replace(F); print("PATCHED", G, n, "frames")
