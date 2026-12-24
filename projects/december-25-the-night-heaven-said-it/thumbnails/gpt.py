"""Thumbnails with the ChatGPT image model in ElevenChime (0 credits, daily image limit). usage: gpt.py [names]. Ordered once: gpt/<name>.job"""
import sys, time; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor
H = Path(__file__).parent; sys.path.insert(0, str(H.parents[2] / "app")); from elevenchime import ElevenChime, ECError
from PIL import Image
O = H / "gpt"; O.mkdir(exist_ok=True); ec = ElevenChime(); MODEL = __import__("os").environ.get("IMG_MODEL", "gpt-image-2-5")
# OWNER 2026-12-24: the thumbnail must look like the film: WHITE people, thick black lines, flat colours (comic-book art was rejected)
STYLE = ("YouTube thumbnail, 16:9, in the look of a flat 2D cartoon explainer video. ALL PEOPLE ARE COMPLETELY PURE WHITE like paper cut-outs: white skin, white hair, white beard, white clothes, with ONE flat pale pinkish-grey shadow tone (#CBBCBE) and a very thick bold black outer outline, few simple inner lines, big simple head, simple face with small line eyes and simple eyebrows. No skin colour, no brown hair, no realistic face, no comic-book shading, no gradients on people, no texture. "
 "Only the objects and the background have colour: flat saturated colours, thick black outlines on objects, background made of big simple flat shapes with a soft glow behind the hero. "
 "One clear focal point, at most three elements, huge size, understandable in half a second at phone size. Keep the bottom right corner free of anything important. The ONLY text in the picture is the words given below, spelled exactly, in huge heavy bold sans-serif capitals with a thick black outline, and the text never covers a head. No other letters, no logo, no watermark. ")
J = "Jesus as a completely white flat cartoon figure with shoulder-length wavy white hair, short white beard and a plain white robe"
P = {
 "1_not_this_day": f'Scene: {J}, very big on the left from the waist up, eyebrows raised, points with one hand at a huge tear-off calendar page on the right with a red top and the big black number 25, crossed out with a thick red X. A small green cartoon Christmas tree with a yellow star between them at the back. Flat deep blue night background with a few snowflakes. Text at the top in one line: "NOT THIS DAY?" with "NOT" in bright yellow and the rest in white.',
 "2_he_said_it": f'Scene: a big completely white flat cartoon angel with curly white hair and large white wings on the right leans to the ear of {J}, big on the left, and whispers behind his hand; Jesus smiles. A small green cartoon Christmas tree with a yellow star stands between them at the bottom. Flat deep blue night background with a big golden light shape behind the angel. Text at the top in one line: "HE SAID THE DATE" with "THE DATE" in bright yellow and the rest in white.',
 "3_wrong_date": f'Scene: {J}, very big in the middle from the waist up, surprised with raised eyebrows and a small open mouth, holds a red birthday cake with one burning candle and a white sign with the number 25. A green cartoon Christmas tree with a yellow star on the left. Flat warm red background with simple rays. Text at the top in one line: "WRONG DATE?" with "WRONG" in bright yellow and the rest in white. Leave a clear space between the text and his head.',
 "4_three_dates": f'Scene: {J}, very big on the left from the waist up, looks at the viewer with a small secret smile and holds one finger on his lips. On the right one huge tear-off calendar page with a red top and only a giant red question mark on it. A green cartoon Christmas tree with a yellow star behind the calendar. Flat purple night background with a golden glow. Text at the top in one line: "THE REAL DATE" with "REAL" in bright yellow and the rest in white.',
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
