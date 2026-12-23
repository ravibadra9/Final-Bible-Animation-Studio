"""Thumbnails with the ChatGPT image model in ElevenChime (0 credits, daily image limit). usage: gpt.py [names]. Ordered once: gpt/<name>.job"""
import sys, time; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor
H = Path(__file__).parent; sys.path.insert(0, str(H.parents[2] / "app")); from elevenchime import ElevenChime, ECError
from PIL import Image
O = H / "gpt"; O.mkdir(exist_ok=True); ec = ElevenChime(); MODEL = __import__("os").environ.get("IMG_MODEL", "gpt-image-2-5")
STYLE = ("YouTube thumbnail, 16:9, premium 2D cartoon illustration with thick clean black outlines, rich cel shading, very saturated colours, strong contrast, dramatic light, sharp and polished, readable at a tiny phone size, one clear focal point, few elements, no clutter. "
 "Clearly a CHRISTMAS picture. Exactly one clear hero, at most three elements in the whole picture, huge size, understandable in half a second. Keep the bottom right corner free of anything important. The ONLY text in the picture is the words given below, spelled exactly, in huge heavy bold sans-serif capitals with a thick black outline. No other letters, no logo, no watermark. ")
J = "Jesus as an adult with long brown hair, short beard, kind strong face, simple white robe"
P = {
 "1_whose_birthday": f'Scene: ONE giant face fills the whole picture, split exactly down the middle by a bright glowing crack. Left half: {J}, warm golden holy light, soft snow and tiny Christmas lights behind him. Right half: the cold golden metal statue face of the Roman sun god with sharp sun rays as a crown and empty glowing eyes, dark red burning sky behind him. Both halves form one face. Nothing else in the picture. Text at the top: "WHOSE BIRTHDAY?" with WHOSE in white and BIRTHDAY? in bright yellow.',
 "2_banned": 'Scene: ONE big beautiful glowing decorated Christmas tree with a bright golden star stands alone in the centre in deep snow at night, wrapped tightly in thick heavy rusty iron chains with one huge iron padlock in front. The tree glows warm gold through the chains, everything around it is cold dark blue. Strong contrast, dramatic. No people. Text at the top: "BANNED!" in huge bright red with thick white outline.',
 "3_not_invited": f'Scene: seen from outside in a cold blue snowy night. {J} stands alone in the snow very big on the left, snow on his hair and shoulders, one hand gently on a window pane, looking sadly through a large window. Inside, small and warm golden: a happy family at a rich Christmas dinner with a decorated tree, nobody notices him. One strong feeling: he is outside of his own party. Text at the top right: "NOT INVITED?" with NOT in white and INVITED? in bright yellow.',
 "4_missing": 'Scene: ONE huge old open Bible fills the picture, seen from the front, glowing golden light. A strong hand violently rips one page out of the middle, torn paper pieces and golden sparks fly. On the torn page is a small red decorated Christmas tree picture. Dark blue snowy night behind. Text at the top: "IT\'S MISSING!" in huge white with MISSING! in bright yellow.',
 "5_never_asked": f'Scene: {J} stands in the centre facing us, very big, chest up, serious sad eyes looking straight at the viewer, and holds one hand up with the open palm toward us to stop. Behind him a huge glowing decorated Christmas tree and falling snow, dark blue night, golden light around his head. Very few elements. Text at the top: "HE NEVER ASKED" with HE NEVER in white and ASKED in bright red.',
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
