"""Thumbnails with the ChatGPT image model in ElevenChime (0 credits, daily image limit). usage: gpt.py [names]. Ordered once: gpt/<name>.job"""
import sys, time; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor
H = Path(__file__).parent; sys.path.insert(0, str(H.parents[2] / "app")); from elevenchime import ElevenChime, ECError
from PIL import Image
O = H / "round2"; O.mkdir(exist_ok=True); ec = ElevenChime(); MODEL = __import__("os").environ.get("IMG_MODEL", "gpt-image-2-5")
STYLE = ("YouTube thumbnail, 16:9, premium 2D cartoon illustration with thick clean black outlines, rich cel shading, very saturated colours, strong contrast, dramatic light, sharp and polished, readable at a tiny phone size, one clear focal point, few elements, no clutter. "
 "Clearly a CHRISTMAS picture. Exactly one clear hero, at most three elements in the whole picture, huge size, understandable in half a second. Keep the bottom right corner free of anything important. The ONLY text in the picture is the words given below, spelled exactly, in huge heavy bold sans-serif capitals with a thick black outline. No other letters, no logo, no watermark. ")
J = "Jesus as an adult with long brown hair, short beard, kind strong expressive face, white robe with a soft golden glow around his head"
T = "a big bright green Christmas tree full of coloured lights, red and gold balls and a shining golden star on top"
P = {
 "1_not_in_the_bible": f'Scene: {J}, very big, chest up on the left, looks straight at the viewer with a serious questioning face, holds a large open golden glowing Bible in one hand and points with the other hand at {T}, very big on the right. Dark blue snowy night, strong golden light. Only three things: Jesus, the Bible, the tree. Text at the top in one line: "NOT IN THE BIBLE?" with NOT in bright red and the rest in white.',
 "2_tree_from_bible": f'Scene: {J}, very big in the centre, chest up, holds a huge open Bible in front of him with both hands toward the viewer. Out of the open pages grows {T}, glowing, with golden sparks. Jesus looks at the tree with raised eyebrows, surprised. Dark blue snowy night. Text at the top: "WHERE IS IT?" in huge bright yellow.',
 "3_jesus_or_tree": f'Scene: picture split down the middle by a jagged glowing crack. Left half: {J}, face very big, warm golden light, looking at the viewer. Right half: {T}, very big, with presents, on deep red background. Text at the top across both halves: "HIS IDEA?" in huge white with yellow question mark.',
 "4_shadow_cross": f'Scene: {T} stands in the centre right, a strong golden light from the left throws its giant shadow on a snowy wall behind, and the shadow has the shape of a big Christian cross. {J}, big on the left, touches the tree gently and looks at the viewer with a small knowing smile. Dark blue and gold. Text at the top: "THE TRUTH" in huge bright yellow.',
 "5_would_he": f'Scene: {J}, very big on the left, face near, hand thoughtfully on his chin, looks up sceptically at {T}, very big on the right; one of the big red balls on the tree has a large white question mark. Snow, dark blue night, golden light. Text at the top: "WOULD JESUS?" with WOULD in white and JESUS? in bright yellow.',
 "6_why_christmas": f'Scene: {J}, very big in the centre, chest up, opens his arms wide toward the viewer with sad honest eyes; directly behind him {T} so that the golden star of the tree shines exactly above his head like a crown of light; a large open Bible with EMPTY glowing pages lies in front of him. Dark blue snowy night. Text at the top: "WHY CHRISTMAS?" with WHY in bright red and CHRISTMAS? in white.',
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
