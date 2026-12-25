"""Gives wood, bronze, iron and gold to things that the picture model left white. Reads new/, writes extra/ (prep.py takes extra first, so run: prep.py, colour.py, prep.py)."""
import cv2, numpy as np; from pathlib import Path
A = Path("build/public/art"); X = Path("extra"); WOOD, BRONZE, IRON, GOLD = (72, 110, 158), (40, 130, 205), (95, 92, 90), (30, 185, 250); K = 1250 / 620
def paint(o, m, c):  # keeps the drawn shadow: pale pink becomes a darker tone
    p = o[..., :3].astype(np.float32); l = p.mean(2, keepdims=True) / 255; f = np.clip((l - .1) / .85, 0, 1); dark = (l < .93) * .22; q = np.array(c, np.float32) * f * (1 - dark); o[..., :3] = np.where(m[..., None] > 0, q, p).astype(np.uint8)
def fill(o, seeds, c, box=None):
    g = o[..., :3].mean(2); ok = ((g > 115) & (o[..., 3] > 120)).astype(np.uint8); n, l = cv2.connectedComponents(ok, connectivity=4); m = np.zeros(g.shape, np.uint8)
    if box: x0, y0, x1, y1 = [int(v * K) for v in box]; m[y0:y1, x0:x1] = ok[y0:y1, x0:x1]
    big = 0
    for x, y in seeds:
        x, y = int(x * K), int(y * K); v = l[y, x]
        if v == 0: s = l[max(0, y - 9):y + 10, max(0, x - 9):x + 10]; s = s[s > 0]; v = np.bincount(s).argmax() if len(s) else 0
        if v: a = (l == v); big = max(big, a.mean()); m |= a.astype(np.uint8)
    m = cv2.dilate(m, np.ones((3, 3), np.uint8)); paint(o, m, c); return big
def gold_cross(o, x, y, h, ch):  # pendant with outline + chain
    x, y, h = int(x * K), int(y * K), int(h * K); w = int(h * .62); t = max(6, int(h * .2))
    for a, b in ch:
        for q, c in ((11, (12, 12, 12)), (5, GOLD)): cv2.line(o, tuple(int(v * K) for v in a), tuple(int(v * K) for v in b), (*c, 255), q, cv2.LINE_AA)
    for q, c in ((7, (12, 12, 12)), (0, GOLD)): cv2.rectangle(o, (x - t // 2 - q, y - q), (x + t // 2 + q, y + h + q), (*c, 255), -1); 
    for q, c in ((7, (12, 12, 12)), (0, GOLD)): cv2.rectangle(o, (x - w // 2 - q, y + int(h * .28) - q), (x + w // 2 + q, y + int(h * .28) + t + q), (*c, 255), -1)
    cv2.rectangle(o, (x - t // 2, y), (x + t // 2, y + h), (*GOLD, 255), -1)
def do(n, f): o = cv2.imread(str(A / f"ch-{n}-01.png"), -1); r = f(o); cv2.imwrite(str(X / f"ch-{n}-01.png"), o); print(n, r)
do("simon", lambda o: fill(o, [(145, 60), (330, 110), (80, 250), (403, 92), (340, 420), (410, 585), (120, 235), (40, 295), (300, 340), (200, 190), (320, 315), (425, 550), (215, 215), (60, 280), (180, 40), (250, 175)], WOOD))
do("viewer-carry", lambda o: fill(o, [(80, 35), (75, 50), (240, 110), (285, 90), (55, 205), (270, 290), (310, 290), (205, 250), (370, 430), (225, 150), (40, 215), (350, 410), (380, 425), (50, 230)], WOOD))
do("slave-carry", lambda o: fill(o, [(28, 100), (78, 85), (78, 110), (60, 75), (188, 85), (188, 108), (438, 100), (438, 122), (418, 90), (470, 115), (150, 80), (150, 106), (100, 115), (400, 100), (215, 115)], WOOD))
do("moses-pole", lambda o: fill(o, [(74, 222), (76, 190)], BRONZE, box=(20, 0, 105, 146)))
do("gregory", lambda o: fill(o, [(43, 335), (43, 350), (33, 337), (53, 337), (43, 318)], IRON))
do("player-kiss", lambda o: gold_cross(o, 143, 130, 38, []))
do("viewer-necklace", lambda o: gold_cross(o, 208, 322, 56, [((168, 268), (200, 318)), ((248, 270), (214, 318))]))
do("woman-necklace", lambda o: gold_cross(o, 189, 440, 70, [((156, 338), (189, 442)), ((223, 338), (189, 442))]))
