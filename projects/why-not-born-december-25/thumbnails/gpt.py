"""Thumbnails with the ChatGPT image model in ElevenChime (0 credits, daily image limit). usage: gpt.py [names]. Ordered once: gpt/<name>.job"""
import sys, time; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor
H = Path(__file__).parent; sys.path.insert(0, str(H.parents[2] / "app")); from elevenchime import ElevenChime, ECError
from PIL import Image
O = H / "gpt"; O.mkdir(exist_ok=True); ec = ElevenChime(); MODEL = __import__("os").environ.get("IMG_MODEL", "gpt-image-2-5")
STYLE = ("YouTube thumbnail, 16:9, premium 2D cartoon illustration with thick clean black outlines, rich cel shading, very saturated colours, strong contrast, dramatic light, sharp and polished, readable at a tiny phone size, one clear focal point, few elements, no clutter. "
 "Exactly one clear hero, at most three elements in the whole picture, huge size, understandable in half a second. Keep the bottom right corner free of anything important. The ONLY text in the picture is the words given below, spelled exactly, in huge heavy bold sans-serif capitals with a thick black outline. No other letters, no logo, no watermark. ")
J = "Jesus as an adult with long brown hair, short beard, kind strong expressive face, white robe with a soft golden glow around his head"
SATAN = "a terrifying living shadow figure: a deep dark violet, almost black hooded cloak with torn edges, no face inside the hood, only two glowing white slanted eyes, a thin glowing violet rim light around him"
# 5 or 6 ideas: ONE giant hero + the THING the film is about + the question in 2 to 4 words. Then the best 3.
CAL = "a huge wall calendar page with a red header that says 'DEC 25' in giant black letters"
P = {
 "1_wrong_day": f'Scene: {J}, very big on the left, looking straight at the viewer with a serious knowing face, holding up {CAL}, crossed out with one thick rough red X. Behind him on the right, softly blurred, a glowing decorated Christmas tree at night. Only three things: Jesus, the crossed out calendar page, the Christmas tree. Text at the top in one line: "WRONG DAY?" with WRONG in bright red and the rest in white.',
 "2_not_born": f'Scene: {J}, very big on the right, shocked face, pointing at {CAL}, crossed out with one thick rough red X, very big on the left. A glowing Christmas tree in the dark background between them. Text at the bottom in one line: "NOT DEC 25?" with NOT in bright red and the rest in bright yellow.',
 "3_real_birthday": f'Scene: {J}, big in the middle, holding a small birthday cake with one candle that lights up his face, asking face. Left side cold blue snow night with a Christmas tree, right side warm orange autumn sunset with hills. Text at the top in one line: "REAL BIRTHDAY?" with REAL in bright yellow and the rest in white.',
 "4_clue": f'Scene: an open old Bible very big at the bottom with one line glowing in gold, a hand holds a big magnifying glass over the line; behind it {J}, big, looking down at the Bible, and on the right a glowing decorated Christmas tree. Text at the top in one line: "LUKE KNEW" with LUKE in bright yellow and the rest in white.',
 "5_cant_be": f'Scene: baby Jesus wrapped in cloth in a wooden manger with golden light, very big in the middle; above him {CAL} torn in two halves. Dark night, a glowing decorated Christmas tree on the right side. Text at the top in one line: "NOT THIS DAY?" with NOT in bright red and the rest in white.',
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
