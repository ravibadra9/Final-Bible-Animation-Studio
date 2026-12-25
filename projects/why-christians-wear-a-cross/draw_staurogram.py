"""The real sign in the oldest Gospel copies (P66, P75, about 200): the Greek letters tau and rho drawn as one, inside the word for cross. Drawn by us, no copy of a photo."""
from PIL import Image, ImageDraw, ImageFilter; import random, math; from pathlib import Path
random.seed(4); W, H = 1000, 1240; im = Image.new("RGBA", (W, H), (0,) * 4); d = ImageDraw.Draw(im)
pts = [(60 + random.randint(-22, 22), y) for y in range(60, H - 40, 60)] + [(x, H - 60 + random.randint(-26, 20)) for x in range(90, W - 60, 60)] + [(W - 60 + random.randint(-26, 22), y) for y in range(H - 80, 60, -60)] + [(x, 60 + random.randint(-22, 22)) for x in range(W - 90, 60, -60)]
d.polygon(pts, fill=(226, 192, 128, 255)); d.line(pts + [pts[0], pts[1]], fill=(10, 8, 6, 255), width=20, joint="curve")
for y in range(120, H - 110, 44): d.line([(110, y), (W - 110, y + random.randint(-3, 3))], fill=(212, 176, 110, 255), width=5)
ink = (44, 28, 18, 255)
def row(y, s):  # faint lines of writing, no readable words
    x = 130
    while x < W - 150:
        w = random.randint(18, 34); k = random.randint(0, 3)
        if k == 0: d.arc([x, y, x + w, y + s], 40, 320, fill=ink, width=6)
        elif k == 1: d.line([(x, y), (x, y + s)], fill=ink, width=6); d.line([(x, y), (x + w, y + s)], fill=ink, width=6)
        elif k == 2: d.ellipse([x, y, x + w, y + s], outline=ink, width=6)
        else: d.line([(x, y), (x + w, y)], fill=ink, width=6); d.line([(x + w // 2, y), (x + w // 2, y + s)], fill=ink, width=6)
        x += w + 16
for y in (130, 205, 1010, 1085): row(y, 40)
red = (150, 24, 24, 255); d.line([(500, 330), (500, 930)], fill=red, width=44); d.line([(330, 560), (670, 560)], fill=red, width=44); d.arc([478, 310, 700, 520], 180, 450, fill=red, width=44); d.line([(500, 498), (600, 498)], fill=red, width=44)
Path("extra").mkdir(exist_ok=True); im.save("extra/pr-staurogram-01.png")
