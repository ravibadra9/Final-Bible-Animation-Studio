"""Thumbnails with the ChatGPT image model in ElevenChime (0 credits, daily image limit). usage: gpt.py [names]. Ordered once: gpt/<name>.job"""
import sys, time; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor
H = Path(__file__).parent; sys.path.insert(0, str(H.parents[2] / "app")); from elevenchime import ElevenChime, ECError
from PIL import Image
O = H / "gpt"; O.mkdir(exist_ok=True); ec = ElevenChime(); MODEL = __import__("os").environ.get("IMG_MODEL", "gpt-image-2-5")
STYLE = ("YouTube thumbnail, 16:9, premium 2D cartoon illustration with thick clean black outlines, rich cel shading, very saturated colours, strong contrast, dramatic light, sharp and polished, readable at a tiny phone size, one clear focal point, few elements, no clutter. "
 "Clearly a CHRISTMAS picture. Keep the bottom right corner free of anything important. The ONLY text in the picture is the words given below, spelled exactly, in huge heavy bold sans-serif capitals with a thick black outline. No other letters, no logo, no watermark. ")
P = {
 "A_illegal": 'Scene: night in a snowy colonial town in 1659. A stern Puritan officer with a tall black buckled hat and long dark coat fills the left side, lit by his lantern, and slams a big red wax-seal stamp toward the viewer. On the right, through a window, a frightened family hides around a small table with a candle and a roast dinner, father with a finger on his lips, a small decorated Christmas tree behind them glows warmly. Cold blue outside, warm gold inside. Text at the top: "ILLEGAL?" in bright red with white outline.',
 "B_not_in_bible": 'Scene: a huge open Bible stands in the centre, its two pages are completely EMPTY and glow with golden light. On the left a shocked young man with a red knitted scarf hugs a glowing decorated Christmas tree. On the right a serious young woman with a blue knitted scarf points at the empty page. Snow and Christmas lights in the background, deep blue night. Text at the top in two lines: "NOT IN" in white and "THE BIBLE" in golden yellow.',
 "C_stolen2": 'Scene: split in two by a jagged glowing crack. Left half: a huge golden statue of a Roman sun god with a crown of sun rays under an orange fiery sky, reaching out one greedy golden hand across the crack. Right half: Mary and Joseph kneel calmly and lovingly beside the baby Jesus in a wooden manger with straw, peaceful gentle smiles, soft golden light, a bright star, snow; they look only at the baby. In the middle on the crack stands one big red wrapped Christmas present with a gold bow, the golden hand almost touches it. Text at the top: "STOLEN?" in golden yellow.',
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
