"""Thumbnails with the ChatGPT image model in ElevenChime (0 credits, daily image limit). usage: gpt.py [names]. Ordered once: gpt/<name>.job"""
import sys, time; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor
H = Path(__file__).parent; sys.path.insert(0, str(H.parents[2] / "app")); from elevenchime import ElevenChime, ECError
from PIL import Image
O = H / "gpt"; O.mkdir(exist_ok=True); ec = ElevenChime(); MODEL = __import__("os").environ.get("IMG_MODEL", "gpt-image-2-5")
# the look the owner picked for film 5 (white paper figures, burning colours, white line + orange line in a black box)
STYLE = ("YouTube thumbnail, 16:9, premium polished flat cartoon illustration with thick bold black outlines, clean cel shading, rich saturated colours, strong golden glow, sharp, professional. All people are pure off-white paper-like figures (white skin, white hair and clothes, soft warm grey shadows, detailed folds); everything else has bright colour. Full picture, no empty areas, but clear and readable at phone size. No logo, no watermark, no other text than given. ")
def T(a, b, side="upper left"): return f' Text in the {side} in two lines, slightly tilted: "{a}" in huge white heavy sans-serif capitals with thick black outline, below it "{b}" in huge orange-gold gradient capitals inside a black rounded box. The text covers no face. The lower right corner stays free of important things.'
SAT = "Satan is a huge terrifying dark violet hooded living shadow with torn edges, no face, only two glowing white slanted eyes. "
P = {
 "1_button": 'Scene: in the lower left a huge shiny red push button on a grey box with yellow and black warning stripes, glowing. On the right half, very big, Jesus with long hair, short beard and a plain robe holds his open hand just above the button and does not press it, serious sad face. Behind him Satan looms. ' + SAT + 'Background deep violet and red with golden light behind Jesus.' + T("WHY DOESN'T", "HE PRESS IT?"),
 "2_godcan": 'Scene: a giant glowing white hand of light comes down from golden clouds on the right with one finger stretched toward Satan, who is much smaller and leans back in fear. ' + SAT + 'Lightning between them. Background dark violet storm with golden light.' + T("GOD CAN.", "WHY WAIT?"),
 "3_stillhere": 'Scene: on the right half, very big, Satan sits relaxed on an empty golden throne in a burning city and points at the viewer. ' + SAT + 'In the lower left a small frightened young person in a hoodie looks up at him. Background blood red with fire and smoke.' + T("WHY IS HE", "STILL HERE?"),
 "4_date": 'Scene: in the lower left a big dark burnt wall calendar page with empty squares, one square marked with a thick bright red circle, burning at the edges. On the right half, very big, Satan leans back in panic, both clawed hands up, his white eyes wide open in fear, staring at the calendar. ' + SAT + 'Background deep red and black with fire glow.' + T("SATAN KNOWS", "THE DATE"),
 "5_pressit": 'Scene: on the right half, very big, a young person in a hoodie with a shocked sweating face holds a trembling hand above a huge glowing red push button with yellow and black warning stripes in the lower middle; Satan stands close behind and whispers into the ear. ' + SAT + 'Background dark blue and red with light rays.' + T("WOULD YOU", "PRESS IT?"),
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
