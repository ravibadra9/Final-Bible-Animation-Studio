"""Thumbnails with the ChatGPT image model in ElevenChime (0 credits, daily image limit). usage: gpt.py [names]. Ordered once: gpt/<name>.job"""
import sys, time; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor
H = Path(__file__).parent; sys.path.insert(0, str(H.parents[2] / "app")); from elevenchime import ElevenChime, ECError
from PIL import Image
O = H / "gpt"; O.mkdir(exist_ok=True); ec = ElevenChime(); MODEL = __import__("os").environ.get("IMG_MODEL", "gpt-image-2-5")
STYLE = ("YouTube thumbnail, 16:9, premium 2D cartoon illustration with thick clean black outlines, rich cel shading, very saturated colours, strong contrast between cold blue night and warm golden light, sharp and polished, "
 "readable at a tiny phone size, one clear focal point, few elements, no clutter. Characters: a crimson hooded villain (tattered red robe, pitch black empty face, only two glowing white slanted eyes, clawed red hands, no horns) "
 "and simple white-robed Mary, Joseph and baby wrapped in white cloth in a wooden manger with yellow straw. Keep the bottom right corner free of anything important. "
 "The ONLY text in the picture is the words given below, spelled exactly, in huge heavy bold sans-serif capitals with a thick black outline. No other letters, no logo, no watermark. ")
P = {
 "A_snowglobe": 'Scene: the giant crimson hooded villain fills the background and grips a big glass Christmas SNOW GLOBE with both clawed hands, squeezing it so that cracks begin to run over the glass. Inside the globe, falling snow and a small wooden stable with Mary, Joseph and the baby in the manger shine with brilliant golden light that lights the villain from below. A string of colourful Christmas lights and two pine branches with red baubles frame the top corners. Snowy blue night behind. Villain and globe on the left and centre. Text on the right in two lines: "STOP" in white and "CHRISTMAS" in golden yellow.',
 "B_tree": 'Scene: a huge beautiful CHRISTMAS TREE covered in glowing coloured lights, red and gold baubles, with a brilliant golden star on top, stands on the right in the snow. At its foot, Mary, Joseph and the baby in the manger glow in warm golden light. From the left the giant crimson hooded villain leans in, stretching one enormous clawed hand toward the baby, but the golden light burns his fingertips and he recoils. Left side cold dark blue and red, right side warm gold. Text at the top left to centre in one or two lines: "HE WAS" in white and "AFRAID" in bright red.',
 "C_door6": 'Scene: a giant red wooden CHRISTMAS ADVENT CALENDAR house with snow on its roof, a green pine garland, red bows and coloured Christmas lights. One big golden door with the number 6 on it stands wide open in the centre, and blinding golden light bursts out with Mary, Joseph and the baby in the wooden manger inside. The crimson hooded villain in front on the left throws his clawed hands up to shield his black face, terrified by the light, his robe blowing back. Snowflakes in the air. Text at the top: "DON\'T OPEN!" in white with red outline glow. The number 6 on the door is allowed; no other numbers.',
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
