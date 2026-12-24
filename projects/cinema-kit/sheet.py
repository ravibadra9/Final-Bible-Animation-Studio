"""Pictures of every device (two moments each) -> build/s_1.jpg ... usage: sheet.py [device names]   (FILM=cinema-demo: the shots of that film; REEL=reel200: the 200 newer devices)   Draws on the NVIDIA card (--gl=vulkan)."""
import json, subprocess, sys, cv2, numpy as np, shutil, os; from pathlib import Path
H = Path(__file__).parent; B = H / "build"; R = H.parents[1]; FILM = os.environ.get("FILM"); PUB = R / f"projects/{FILM or 'cinema-demo'}/build/public"; V = json.loads((R / f"projects/{FILM}/build/film.json" if FILM else B / (os.environ.get("REEL", "reel100") + ".json")).read_text()); S = V["video"]["scenes"]; V["video"].pop("audio", None)
if sys.argv[1:]: S = [s for s in S if s["dev"][0]["k"] in sys.argv[1:]]
V["video"]["scenes"] = S; (B / "sheet.json").write_text(json.dumps(V)); shutil.rmtree(B / "fr", ignore_errors=True)
r = subprocess.run(f'npx remotion render src/flat/index.tsx Sheet "{B / "fr"}" --sequence --image-format=jpeg --props="{B / "sheet.json"}" --public-dir="{PUB}" --scale=0.334 --muted --gl={os.environ.get("GL", "vulkan")} --concurrency=6 --log=error', cwd=R / "engine", shell=True, capture_output=True, text=True, encoding="utf8", errors="replace"); print((r.stdout + r.stderr)[-1500:])
F = sorted((B / "fr").glob("*.jpeg")); T = []
for i in range(0, len(F) - 1, 2):
    a, b = [cv2.resize(cv2.imread(str(q)), (470, 264), interpolation=cv2.INTER_AREA) for q in F[i:i + 2]]; t = np.hstack([a, b]); k = S[i // 2]["dev"][0]["k"]
    for c, w in ((0, 4), (255, 1)): cv2.putText(t, k, (8, 256), 0, .6, (c, c, c), w, cv2.LINE_AA)
    T.append(cv2.copyMakeBorder(t, 0, 5, 0, 5, cv2.BORDER_CONSTANT))
for q in B.glob("s_*.jpg"): q.unlink()
for n, k in enumerate(range(0, len(T), 14)):
    p = T[k:k + 14]; p += [np.zeros_like(T[0])] * (len(p) % 2); cv2.imwrite(str(B / f"s_{n+1}.jpg"), np.vstack([np.hstack(p[j:j + 2]) for j in range(0, len(p), 2)]), [1, 86])
print(len(T), "devices")
