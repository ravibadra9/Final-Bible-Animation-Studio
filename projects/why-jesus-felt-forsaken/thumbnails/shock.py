"""Thumbnails with the ChatGPT image model in ElevenChime (0 credits, daily image limit). usage: gpt.py [names]. Ordered once: gpt/<name>.job"""
import sys, time; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor
H = Path(__file__).parent; sys.path.insert(0, str(H.parents[2] / "app")); from elevenchime import ElevenChime, ECError
from PIL import Image
O = H / "shock"; O.mkdir(exist_ok=True); ec = ElevenChime(); MODEL = __import__("os").environ.get("IMG_MODEL", "gpt-image-2-5")
# OWNER 2026-12-24 (later): shocking, in the colourful look, 10 different art styles
STYLE = ("YouTube thumbnail, 16:9, shocking and dramatic, impossible to scroll past, very saturated colours, strong contrast, dramatic light, sharp and polished, one giant focal point, at most three elements, huge size, understandable in half a second on a phone. Strong clear emotion on the face. Respectful, no blood, no gore. Keep the bottom right corner free of anything important. "
 "The ONLY text in the picture is the words given below, spelled exactly, in huge heavy bold sans-serif capitals with a thick black outline; the text never covers a face. No other letters or numbers, no logo, no watermark. ")
J = "Jesus as an adult with long brown hair, short beard, white robe and a soft golden glow behind his head"
P = {
 "01_never_said": f'Art style: premium comic illustration with thick black outlines and cel shading. Scene: {J}, giant shocked face with wide open eyes on the left, one hand up to stop; on the right a huge calendar page with the number 25 on fire. Small Christmas tree behind. Text at the top in one line: "NEVER SAID" with "NEVER" in bright red and "SAID" in white.',
 "02_lied_to": f'Art style: cinematic movie poster, realistic painted light, teal and orange. Scene: {J}, extreme close-up, half of the face in deep shadow, serious eyes straight at the viewer; reflected in the light behind him a glowing Christmas tree. Text at the bottom left in two lines: "NOT MY" in white and "BIRTHDAY?" in bright yellow.',
 "03_dead_king": 'Art style: dark graphic novel, heavy black shadows, only red and gold colours. Scene: a giant terrifying ancient king Herod with a golden crown, grey dead skin and furious wide eyes reaches with one huge hand toward a tiny glowing baby in a wooden manger. Text at the top in one line: "HE WAS DEAD" with "DEAD" in bright red and the rest in white.',
 "04_angel_secret": f'Art style: polished 3D animated film look, soft skin, glowing light. Scene: a huge shining angel with giant wings whispers into the ear of a shocked shepherd with wide eyes and an open mouth, dark starry night, golden light on both faces. Text at the top in one line: "THE REAL DATE" with "REAL" in bright yellow and the rest in white.',
 "05_crime": 'Art style: old torn wanted poster on dark wood, brown paper, one bright red object. Scene: a decorated Christmas tree behind iron prison bars, a big old iron padlock in front, a stern man in a tall black Puritan hat points at it. Text at the top in one line: "IT WAS A CRIME" with "CRIME" in bright red and the rest in white.',
 "06_sun_god": f'Art style: split picture, left half golden and burning, right half cold blue, bold modern illustration. Scene: left a giant golden sun god statue head with a crown of rays and glowing eyes, right the giant calm face of {J}, face to face, very close, a lightning crack between them. Text at the top in one line: "WHO STOLE IT?" with "STOLE" in bright red and the rest in white.',
 "07_missing_page": 'Art style: photorealistic macro photo, dark table, dramatic side light. Scene: a very old open Bible, in the middle of the page a perfectly cut out empty glowing square hole with golden light shooting out of it, a shocked hand of a reader beside it, a small red Christmas bauble at the edge. The page text is blurred and unreadable. Text at the top in one line: "IT IS MISSING" with "MISSING" in bright red and the rest in white.',
 "08_silent_priest": 'Art style: dramatic classical oil painting with strong light and dark. Scene: an old ancient Hebrew priest with a white beard and a turban, giant, terrified eyes, both hands pressed over his own mouth, golden smoke of incense around him, light of an angel from the right. Text at the top in one line: "HE KNEW" with "KNEW" in bright yellow and "HE" in white.',
 "09_wrong_year": f'Art style: neon pop art, purple and electric yellow, halftone dots, sticker outline around the figure. Scene: {J}, big in the middle, shocked with both hands on his head, behind him a giant cracked clock breaking into pieces, a small Christmas tree falls over. Text at the top in one line: "2000 YEARS WRONG" with "WRONG" in bright red and the rest in white.',
 "10_he_cries": f'Art style: soft realistic digital painting, very emotional, warm candle light and dark blue shadows. Scene: {J}, close-up, one tear on his cheek, sad loving eyes at the viewer, he holds a small birthday cake with one burning candle; behind him blurred people celebrate at a Christmas tree with their backs to him. Text at the top in one line: "WRONG DAY?" with "WRONG" in bright red and the rest in white.',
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
    with ThreadPoolExecutor(5) as ex:
        for r in ex.map(one, ks): print(*r, flush=True)
    print("DONE")
