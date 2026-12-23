"""Thumbnails with the ChatGPT image model in ElevenChime (0 credits, daily image limit). usage: gpt.py [names]. Ordered once: gpt/<name>.job"""
import sys, time; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor
H = Path(__file__).parent; sys.path.insert(0, str(H.parents[2] / "app")); from elevenchime import ElevenChime, ECError
from PIL import Image
O = H / "gpt"; O.mkdir(exist_ok=True); ec = ElevenChime(); MODEL = __import__("os").environ.get("IMG_MODEL", "gpt-image-2-5")
STYLE = ("YouTube thumbnail, 16:9, premium 2D cartoon illustration with thick clean black outlines, rich cel shading, very saturated colours, strong contrast, dramatic light, sharp and polished, readable at a tiny phone size, one clear focal point, few elements, no clutter. "
 "Keep the bottom right corner free of anything important. The ONLY text in the picture is the words given below, spelled exactly, in huge heavy bold sans-serif capitals with a thick black outline. No other letters, no logo, no watermark. ")
SH = "a terrifying living shadow figure: a deep dark violet, almost black hooded cloak with torn edges, no face at all inside the hood, only two glowing white slanted eyes, a thin glowing violet rim light around him"
P = {
 "A_he_knew": f'Scene: two giant glowing hands of pure white and golden light reach down from the top and hold a tall beautiful white-robed angel with huge white wings and long pale hair, his eyes closed, noble and calm. On the wall behind him his shadow has come alive: {SH}, with claws. Left half golden heavenly light, right half deep violet and midnight blue. Nothing red. No face of God, only the hands of light. Text at the top: "GOD KNEW?" in huge bright yellow.',
 "B_mistake": f'Scene: close view of an angel split exactly in the middle of his body: the left half is a beautiful holy angel with white feathers, white robe and golden light; the right half is {SH}, with a torn black violet wing and violet smoke. White feathers turn into dark violet ash in the middle. Background left gold, right deep violet. Nothing red except the text. Text at the top: "GOD\'S MISTAKE?" in white with the word MISTAKE in bright red.',
}
def one(k):
    j, f = O / f"{k}.job", O / f"{k}.png"
    if f.exists(): return k, "have"
    try:
        if not j.exists():
            for t in range(3):
                try: d = ec._call("POST", "/api/generate-deepai", json={"prompt": STYLE + P[k], "style_id": MODEL, "aspect_ratio": "16:9", "resolution": "2k"}); break
                except ECError as e:
                    if "429" not in str(e) or t == 2: raise
                    time.sleep(35)
            j.write_text(str(d["log_id"]))
        u, left = ec.wait_image(j.read_text(), max_wait=520); ec.download(u[0], f); return k, Image.open(f).size, "images left today", left
    except Exception as e: return k, "ERR", str(e)[:300]
if __name__ == "__main__":
    ks = sys.argv[1:] or list(P)
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(one, ks): print(*r, flush=True)
    print("DONE")
