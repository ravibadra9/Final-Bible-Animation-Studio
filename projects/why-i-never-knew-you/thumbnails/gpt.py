"""Thumbnails with the ChatGPT image model in ElevenChime (0 credits, daily image limit). usage: gpt.py [names]. Ordered once: gpt/<name>.job"""
import sys, time; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor
H = Path(__file__).parent; sys.path.insert(0, str(H.parents[2] / "app")); from elevenchime import ElevenChime, ECError
from PIL import Image
O = H / "gpt"; O.mkdir(exist_ok=True); ec = ElevenChime(); MODEL = __import__("os").environ.get("IMG_MODEL", "gpt-image-2-5")
# the look the owner picked for film 5 (white paper figures, burning colours, white line + orange line in a black box)
STYLE = ("YouTube thumbnail, 16:9, premium polished flat cartoon illustration with thick bold black outlines, clean cel shading, rich saturated colours, strong golden glow, sharp, professional. All people are pure off-white paper-like figures (white skin, white hair and clothes, soft warm grey shadows, detailed folds); everything else has bright colour. Full picture, no empty areas, but clear and readable at phone size. No logo, no watermark, no other text than given. ")
def T(a, b, side="upper left"): return f' Text in the {side} in two lines, slightly tilted: "{a}" in huge white heavy sans-serif capitals with thick black outline, below it "{b}" in huge orange-gold gradient capitals inside a black rounded box. The text covers no face. The lower right corner stays free of important things.'
J = "Jesus with long hair, short beard and a plain robe"
P = {
 "1_neverknew": f'Scene: a huge ancient wooden door at night stands half open, golden light streams out. In the door, very big on the right half, {J} with a serious sad face and one hand up to stop. In the lower left a shocked young person in a hoodie with a big brown suitcase full of golden trophies looks up at him. Background deep blue night with stars.' + T("I NEVER", "KNEW YOU"),
 "2_shutout": 'Scene: a gigantic closed wooden door at night with golden light in the gaps, seen from below on the right half; in front of it a desperate crowd of well dressed people with suitcases knocks with raised fists, one shocked man very big in the front turns to the viewer. Background dark blue and orange.' + T("CHRISTIANS", "SHUT OUT?"),
 "3_isitme": f'Scene: extremely big shocked face of a young person in a hoodie on the right half, wide open eyes and a drop of sweat, both hands on the cheeks. Behind on the left a small open door with golden light and the figure of {J} in it. Background deep red and dark blue.' + T("WHAT IF", "IT'S ME?"),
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
