"""Measures how bright every cinema device is (from its pictures in docs/kit) -> data/cine_light.json. The editor's checklist uses it: never four dark pictures in a row. Run again after make_doc.py."""
import json, sys, cv2; from pathlib import Path
R = Path(__file__).resolve().parents[1]; K = R / "projects/cinema-kit/build"; O = {}
for reel, name in (("reel100", "cinema"), ("reel200", "cinema2")):
    N = [s["dev"][0]["k"] for s in json.loads((K / f"{reel}.json").read_text())["video"]["scenes"]]
    for i, k in enumerate(N):
        im = cv2.imread(str(R / f"docs/kit/{name}_{i // 14 + 1}.jpg"), 0); j = i % 14; y, x = (j // 2) * 269, (j % 2) * 945; O[k] = round(float(im[y + 25:y + 235, x:x + 940].mean()), 1)
(R / "data").mkdir(exist_ok=True); (R / "data/cine_light.json").write_text(json.dumps(O, indent=0), encoding="utf8", newline="\n"); v = sorted(O.values()); print(len(O), "devices, dark", sum(x < 62 for x in v), "middle", sum(62 <= x <= 112 for x in v), "bright", sum(x > 112 for x in v))
