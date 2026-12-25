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
SATAN = "a terrifying living shadow figure: a deep dark violet, almost black hooded cloak with torn edges, no face inside the hood, only two glowing white slanted eyes, a thin glowing violet rim light around him"
# 5 or 6 ideas: ONE giant hero + the THING the film is about + the question in 2 to 4 words. Then the best 3.
P = {
 "1_name": f'Scene: {J}, very big on the left ... Only three things: ... Text at the top in one line: "..." with ... in bright red and the rest in white.',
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
