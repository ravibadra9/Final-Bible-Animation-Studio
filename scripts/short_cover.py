"""Covers for Shorts, 9:16, with the ChatGPT image model (0 credits, daily picture limit). Ideas in projects/<slug>/covers.json: {"a_name": ["scene", "WORDS 1", "WORDS 2"]}. usage: short_cover.py projects/<slug> ...  -> thumbnails/cover_<name>.jpg (2160 x 3840, owner 2026-12-29). Ordered once: thumbnails/gpt/<name>.job"""
import json, sys, time; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "app")); from elevenchime import ElevenChime, ECError; from PIL import Image
STYLE = ("Vertical cover picture for a YouTube Short, 9:16 portrait, premium polished flat cartoon illustration with thick bold black outlines, clean cel shading, rich saturated colours, strong glow, sharp, professional. All people are pure off-white paper-like figures (white skin, white hair and clothes, soft warm grey shadows, detailed folds); everything else has bright colour. Full picture, no empty areas, one clear idea, readable at phone size. No logo, no watermark, no other text than given. ")
TEXT = ' Text in the upper third, centred, in two lines, slightly tilted: "{a}" in huge white heavy sans-serif capitals with thick black outline, below it "{b}" in huge orange-gold gradient capitals inside a black rounded box. The text covers no face and keeps a clear distance to all edges. The lowest quarter of the picture has only background.'
def big(im):  # 2160 x 3840 with sharp edges (the same way as cast_4k.py)
    import cv2, numpy as np; y = cv2.resize(np.array(im).astype(np.float32), (2160, 3840), interpolation=cv2.INTER_CUBIC); s = 2160 / im.size[0]; y = cv2.GaussianBlur(y, (0, 0), .35 * s); q = 2 * round(.9 * s) + 1; k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (q, q))
    lo, hi = cv2.erode(y, k), cv2.dilate(y, k); d = hi - lo; t = np.clip((y - lo) / np.maximum(d, 1e-3), 0, 1); t = np.clip((t - .5) * 2.2 + .5, 0, 1); t = t * t * (3 - 2 * t); m = cv2.GaussianBlur(np.clip((d - 24) / 40, 0, 1), (0, 0), s); return Image.fromarray(np.clip(y * (1 - m) + (lo + d * t) * m, 0, 255).astype(np.uint8))
def one(x):
    p, k, (s, a, b) = x; ec = ElevenChime(); O = p / "thumbnails/gpt"; O.mkdir(parents=True, exist_ok=True); j, f = O / f"{k}.job", O / f"{k}.png"
    try:
        if not f.exists():
            if not j.exists():
                for t in range(3):
                    try: d = ec._call("POST", "/api/generate-deepai", json={"prompt": STYLE + "Scene: " + s + TEXT.format(a=a, b=b), "style_id": "gpt-image-2-5", "aspect_ratio": "9:16", "resolution": "2k"}); break
                    except ECError as e:
                        if "429" not in str(e) or t == 2: raise
                        time.sleep(35)
                j.write_text(str(d["log_id"]))
            u, left = ec.wait_image(j.read_text(), max_wait=520); ec.download(u[0], f)
        im = Image.open(f).convert("RGB"); w, h = im.size; nw = min(w, round(h * 9 / 16)); nh = min(h, round(nw * 16 / 9)); im = im.crop(((w - nw) // 2, (h - nh) // 2, (w + nw) // 2, (h + nh) // 2)); big(im).save(p / "thumbnails" / f"cover_{k}.jpg", quality=90, optimize=True); return p.name, k, "ok", (w, h)
    except Exception as e: return p.name, k, "ERR", str(e)[:250]
if __name__ == "__main__":
    L = [(Path(q).resolve(), k, v) for q in sys.argv[1:] for k, v in json.loads((Path(q) / "covers.json").read_text(encoding="utf8")).items()]
    with ThreadPoolExecutor(3) as ex: [print(*r, flush=True) for r in ex.map(one, L)]
