"""Thumbnails with the ChatGPT image model in ElevenChime (0 credits, daily image limit). usage: gpt.py [names]. Ordered once: gpt/<name>.job"""
import sys, time; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor
H = Path(__file__).parent; sys.path.insert(0, str(H.parents[2] / "app")); from elevenchime import ElevenChime, ECError
from PIL import Image
O = H / "gpt2"; O.mkdir(exist_ok=True); ec = ElevenChime(); MODEL = __import__("os").environ.get("IMG_MODEL", "gpt-image-2-5")
# the look the owner picked for film 5 (white paper figures, burning colours, white line + orange line in a black box)
STYLE = ("YouTube thumbnail, 16:9, premium polished flat cartoon illustration with thick bold black outlines, clean cel shading, rich saturated colours, strong golden glow, sharp, professional. All people are pure off-white paper-like figures (white skin, white hair and clothes, soft warm grey shadows, detailed folds); everything else has bright colour. Full picture, no empty areas, but clear and readable at phone size. No logo, no watermark, no other text than given. ")
def T(a, b, side="upper left"): return f' Text in the {side} in two lines, slightly tilted: "{a}" in huge white heavy sans-serif capitals with thick black outline, below it "{b}" in huge orange-gold gradient capitals inside a black rounded box. The text covers no face. The lower right corner stays free of important things.'
P = {   # owner, 2026-12-26: Jesus holds a cross locket in his hand: "I never said to wear this"
 "6_take_it_off": 'Scene: two big figures face to face. On the left half, very big, side view, Jesus with long hair, short beard, a plain robe and a golden glow behind his head, serious strong face, mouth open while he speaks, points with his stretched arm and finger straight at the cross on the chest of the boy. On the right half, very big, a frightened young person in a plain hoodie with messy hair, eyes wide open, mouth open, sweat drops, pulls with both hands at the golden chain around the neck; the shiny golden cross locket on the chest glows red hot and burns with flames and sparks. Background deep red with fire, dark smoke and light rays.' + T("TAKE IT", "OFF?", "upper centre between the two heads"),
 "7_take_it_off_grab": 'Scene: on the right, very big, a frightened young person in a plain hoodie with messy hair, eyes wide open, mouth open, sweat drops. From the left, very big, Jesus with long hair, short beard, a plain robe and a golden glow behind his head, serious strong face with wide open eyes, holds the glowing golden cross locket that hangs from the chain around the neck of the young person in his hand and pulls it toward himself; the locket burns with flames and sparks and lights both faces from below. Background deep red and black with fire and light rays.' + T("TAKE IT", "OFF?", "upper left, above the arm of Jesus"),
 "1_never_said": 'Scene: on the right half, very big, close to the viewer, Jesus with long hair, short beard and a plain robe holds a big shiny golden cross locket on a golden chain up in front of the viewer with one hand, the locket hangs and swings in the middle, huge and glowing. His face is shocked and serious, wide open eyes straight at the viewer, mouth a little open. Background deep red and orange with golden glow and light rays.' + T("I NEVER SAID", "WEAR THIS"),
 "2_what_is_this": 'Scene: in the right half, very big, Jesus with long hair, short beard and a plain robe looks down with raised eyebrows and wide open shocked eyes at a big shiny golden cross locket that lies in his open palm, the golden chain runs through his fingers. A clear old round nail scar is on his palm beside the locket, no blood. Background deep blue and violet with strong golden light from the locket.' + T("YOU WEAR", "THIS?!"),
 "3_shop": 'Scene: a hard contrast. On the right, very big, Jesus with long hair, short beard and a plain robe, sad and shocked, holds a shiny golden cross locket on a chain with a blank white price tag hanging on it. On the left behind him a bright modern jewelry shop window full of many golden cross necklaces on stands and small people crowding to buy. Background hot magenta and dark violet with golden glow.' + T("I NEVER", "ASKED THIS"),
 "4_swap": 'Scene: Jesus with long hair, short beard and a plain robe stands big in the middle right, front view, serious face, eyes at the viewer. In his raised left hand he holds a tiny shiny golden cross locket on a chain with a small thick red X beside it, on his right shoulder he carries a huge heavy rough dark wooden cross that fills the right side. Background dark stormy red sky with one strong golden light behind him.' + T("NOT THIS", "ONE!"),
 "5_gives_back": 'Scene: seen from close by, Jesus on the right, very big, with long hair, short beard and a plain robe, sad loving but shocked eyes, stretches his arm toward the viewer and gives back a shiny golden cross locket that dangles from his fingers huge in the front; the golden chain is broken and small golden links fly through the air. Background emerald green to black with strong golden glow and light rays.' + T("HE NEVER", "WANTED IT?"),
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
