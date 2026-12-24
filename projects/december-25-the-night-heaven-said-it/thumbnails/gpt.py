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
P = {
 "1_not_today": f'Scene: {J}, very big on the left, he gently shakes his head and with one hand crosses out a huge wall calendar page that shows only the number 25, a big red X over it. Behind, a shining decorated Christmas tree. Only three things: Jesus, the calendar page, the tree. Dark blue snowy night. Text at the top in one line: "NOT THIS DAY?" with "NOT" in bright red and the rest in white.',
 "2_angel_said": f'Scene: a huge glowing angel with big white wings fills the right side and leans down to whisper with one hand beside his mouth to {J}, big on the left, who looks at the viewer with a secret smile. A small bright Christmas tree with a star between them in the back. Deep blue night, golden light. Text at the top in one line: "HE SAID IT" with "SAID" in bright yellow and the rest in white.',
 "3_wrong_date": f'Scene: {J}, very big in the centre, sad surprised eyes, holds with both hands a red birthday cake with one candle, the cake has a small white sign with the number 25. A big decorated Christmas tree on the left. Warm red and gold light. Text at the top in one line: "WRONG DATE?" with "WRONG" in bright yellow and the rest in white.',
 "4_empty_page": f'Scene: {J}, very big on the left, points with one finger at a giant open old Bible that stands upright on the right; its page is blank except one empty glowing square like a missing calendar day. A small shining Christmas tree beside the book. Dark blue background, golden rays from the square. Text at the top in one line: "IT IS MISSING" with "MISSING" in bright red and the rest in white.',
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
