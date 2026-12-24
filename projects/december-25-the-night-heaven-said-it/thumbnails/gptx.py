"""Thumbnails with the ChatGPT image model in ElevenChime (0 credits, daily image limit). usage: gpt.py [names]. Ordered once: gpt/<name>.job"""
import sys, time; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor
H = Path(__file__).parent; sys.path.insert(0, str(H.parents[2] / "app")); from elevenchime import ElevenChime, ECError
from PIL import Image
O = H / "gptx"; O.mkdir(exist_ok=True); ec = ElevenChime(); MODEL = __import__("os").environ.get("IMG_MODEL", "gpt-image-2-5")
# OWNER 2026-12-24: the picked design "NOT HIS BIRTHDAY?" drawn by the ChatGPT model
STYLE = ("YouTube thumbnail, 16:9, premium polished flat cartoon illustration with thick bold black outlines, clean cel shading, rich saturated colours, strong golden glow, sharp, professional. Mary, Joseph and the baby are pure off-white paper-like figures (white skin, white hair and clothes, soft warm grey shadows, detailed folds); everything else has bright colour. Full picture, no empty areas, but clear and readable at phone size. No logo, no watermark, no other text than given. ")
L = ('a big tear-off calendar page on the lower left with a red top with the white word "DEC" and the huge black number "25", fully readable, a red Santa hat hanging on its top right corner and a small thick red X at its lower right corner; a decorated green Christmas tree with red and gold baubles and a glowing yellow star; wrapped presents in the snow; a string of glowing colourful Christmas lights along the very top edge; soft falling snow; snowy ground. '
 'Text in the upper left in two lines, slightly tilted: "NOT HIS" in huge white heavy sans-serif capitals with thick black outline, below it "BIRTHDAY?" in huge orange-gold gradient capitals inside a black rounded box. The text covers no face. ')
P = {
 "1_family": 'Scene: on the right half, very big, Mary with a head veil and Joseph with a headcloth and short beard kneel and lean over the wrapped baby Jesus in a wooden manger with golden straw, worried surprised faces, strong golden light from the baby, one bright star above. Background deep red with golden glow and light rays. ' + L,
 "2_shocked": 'Scene: on the right half, very big, Mary and Joseph kneel beside the wooden manger with the glowing wrapped baby Jesus and both look with wide open shocked eyes and open mouths at the calendar page on the left. Background deep red with golden glow and light rays. ' + L,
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
