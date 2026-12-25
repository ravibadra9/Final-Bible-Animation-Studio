"""Thumbnails with the ChatGPT image model in ElevenChime (0 credits, daily image limit). usage: gpt.py [names]. Ordered once: gpt/<name>.job"""
import sys, time; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor
H = Path(__file__).parent; sys.path.insert(0, str(H.parents[2] / "app")); from elevenchime import ElevenChime, ECError
from PIL import Image
O = H / "gpt"; O.mkdir(exist_ok=True); ec = ElevenChime(); MODEL = __import__("os").environ.get("IMG_MODEL", "gpt-image-2-5")
# the look the owner picked for film 5 (white paper figures, burning colours, white line + orange line in a black box)
STYLE = ("YouTube thumbnail, 16:9, premium polished flat cartoon illustration with thick bold black outlines, clean cel shading, rich saturated colours, strong golden glow, sharp, professional. All people are pure off-white paper-like figures (white skin, white hair and clothes, soft warm grey shadows, detailed folds); everything else has bright colour. Full picture, no empty areas, but clear and readable at phone size. No logo, no watermark, no other text than given. ")
def T(a, b, side="upper left"): return f' Text in the {side} in two lines, slightly tilted: "{a}" in huge white heavy sans-serif capitals with thick black outline, below it "{b}" in huge orange-gold gradient capitals inside a black rounded box. The text covers no face. The lower right corner stays free of important things.'
P = {
 "1_idol": 'Scene: on the right half, very big, a young modern woman holds a big shiny golden cross pendant on a golden chain up in front of her with two fingers and stares at it with wide open shocked eyes and open mouth. Behind her a giant dark shadow of a golden idol statue with glowing red eyes. The golden cross burns at the edges with fire. Background deep violet and red with golden glow and light rays.' + T("SYMBOL", "OR IDOL?"),
 "2_notbible": 'Scene: on the right half, very big, Jesus with long hair, short beard and a plain robe looks sad and serious at the viewer and points with one hand down to a big open Bible with glowing empty pages in the lower left. Between them a huge shiny golden cross pendant on a golden chain hangs from the top, with a thick red X beside it. Background deep blue with golden glow and light rays.' + T("NOT IN", "THE BIBLE?"),
 "3_takeoff": 'Scene: on the right half, very big, a frightened young person in a hoodie grabs the golden chain around the neck with both hands to tear it off, eyes wide open, mouth open; the shiny golden cross pendant on the chest glows red hot and burns with flames and sparks. Background deep red with fire and light rays.' + T("TAKE IT", "OFF?"),
 "4_rome": 'Scene: a hard contrast. Left side: an ancient Roman road at a dark blood red dusk with a long row of tall empty rough wooden crosses and one Roman soldier with a red cloak. Right side, very big in front: a huge hand holds a small shiny golden cross necklace that glows bright, exactly the same shape as the wooden crosses. A crack of light divides both worlds.' + T("YOU WEAR", "THIS?", "upper centre"),
 "5_neversaid": 'Scene: in the middle and right, very big, Jesus with long hair, short beard and a plain robe holds one hand up to stop, serious face, wide open eyes. In front of him in the lower left a kneeling modern crowd bows down to a giant shiny golden cross pendant that stands like an idol on a stone altar with fire bowls. Background dark violet with golden glow and light rays.' + T("HE NEVER", "SAID THIS"),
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
