"""One picture (or two) of every device in a film json. usage: sheet.py <json> <public folder> <out prefix> [moment 0..1, default .92]"""
import json, subprocess, sys, shutil, cv2, numpy as np; from pathlib import Path
R = Path(__file__).resolve().parents[2]; J, PUB, OUT = [Path(x).resolve() for x in sys.argv[1:4]]; V = json.loads(J.read_text(encoding="utf8")); S = V["video"]["scenes"]; V["video"].pop("audio", None); tall = V["video"].get("format") == "9:16"; fr = OUT.parent / (OUT.name + "_fr"); shutil.rmtree(fr, ignore_errors=True); (OUT.parent / (OUT.name + "_v.json")).write_text(json.dumps(V), encoding="utf8")
r = subprocess.run(f'npx remotion render src/flat/index.tsx Sheet "{fr}" --sequence --image-format=jpeg --every-nth-frame=2 --frames=1-{len(S)*2-1} --props="{OUT.parent / (OUT.name + "_v.json")}" --public-dir="{PUB}" --scale={.25 if tall else .25} --muted --gl=vulkan --concurrency=6 --log=error', cwd=R / "engine", shell=True, capture_output=True, text=True, encoding="utf8", errors="replace"); print((r.stdout + r.stderr)[-900:])
F = sorted(fr.glob("*.jpeg")); T = []
for i, q in enumerate(F[:len(S)]):
    im = cv2.imread(str(q)); im = cv2.copyMakeBorder(im, 0, 24, 0, 6, cv2.BORDER_CONSTANT, value=(255, 255, 255)); n = (S[i].get("dev") or [{}])[0].get("k", ""); cv2.putText(im, n, (6, im.shape[0] - 7), 0, .55, (0, 0, 0), 1, cv2.LINE_AA); T.append(im)
c, per = (8, 24) if tall else (4, 24)
for n, k in enumerate(range(0, len(T), per)):
    p = T[k:k + per]; p += [np.full_like(T[0], 255)] * (-len(p) % c); cv2.imwrite(f"{OUT}_{n+1}.jpg", np.vstack([np.hstack(p[j:j + c]) for j in range(0, len(p), c)]), [1, 82])
print(len(T), "pictures")
