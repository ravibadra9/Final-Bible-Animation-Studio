"""Pictures of the shots, 3 moments each, 24 shots a page. usage: sheets.py [first last | 3,17,40 = only these, page 900]  -> build/pg_*.jpg"""
import json, subprocess, sys, shutil, cv2, numpy as np; from pathlib import Path
H = Path(__file__).parent; R = H.parents[1]; V = json.loads((H / "build/film.json").read_text(encoding="utf8")); S = V["video"]["scenes"]; a, b = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (0, len(S) - 1); I = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) == 2 else list(range(a, min(b + 1, len(S)))); a = 900 if len(sys.argv) == 2 else a; S = [S[i] for i in I]; N = [f"{i}" for i in I]
import re; st = json.loads((H / "build/film_sfx.json").read_text())["starts"]; st = [st[i] for i in I]; W = json.loads((H / "build/words.json").read_text(encoding="utf8"))["lines"]
V["video"].update(scenes=S); V["video"].pop("audio", None); t = f"p{a}"; (H / f"build/{t}.json").write_text(json.dumps(V), encoding="utf8"); tot = sum(s["d"] for s in S); fps = 30; F = []; c = 0
for s in S: F += [round((c + s["d"] * k) * fps) for k in (.22, .55, .93)]; c += s["d"]
fr = H / f"build/{t}_fr"; shutil.rmtree(fr, ignore_errors=True); V["video"]["scenes"] = S
r = subprocess.run(f'npx remotion render src/flat/index.tsx Sheet3 "{fr}" --sequence --image-format=jpeg --props="{H / f"build/{t}.json"}" --public-dir="{H / "build/public"}" --scale=0.167 --muted --gl=vulkan --concurrency=4 --log=error', cwd=R / "engine", shell=True, capture_output=True, text=True, encoding="utf8", errors="replace"); print((r.stdout + r.stderr)[-600:])
P = sorted(fr.glob("*.jpeg")); T = []
for i in range(len(S)):
    im = np.hstack([cv2.imread(str(q)) for q in P[i * 3:i * 3 + 3]]); n = next((l["n"] for l in reversed(W) if l["s"] - .3 <= st[i]), 0); im = cv2.copyMakeBorder(im, 0, 17, 0, 5, cv2.BORDER_CONSTANT, value=(255,) * 3); cv2.putText(im, f"#{N[i]} L{n} {'+'.join(d['k'] for d in S[i]['dev'])[:26]} {S[i]['d']:.1f}s", (3, im.shape[0] - 5), 0, .42, (0, 0, 0), 1, cv2.LINE_AA); T.append(im)
for k in range(0, len(T), 24):
    p = T[k:k + 24]; p += [np.full_like(T[0], 255)] * (-len(p) % 2); cv2.imwrite(str(H / f"build/pg_{a + k:03}.jpg"), np.vstack([np.hstack(p[j:j + 2]) for j in range(0, len(p), 2)]), [1, 84])
print(len(T), "shots")
