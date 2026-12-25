"""OUR PICTURES IN 4K (owner, 2026-12-25), made from the big originals (projects/*/new), for cropping and for other video programs.
usage: cast_4k.py [name ...]  ->  export/cast_4k/  1_TRANSPARENT (longest side 3840), 2_GREEN_SCREEN (3840x2160, blue or pink behind green things), 3_BACKGROUNDS (3840x2160)
The originals are 1344x1792 or 2048x1152. They are made bigger, then the edges are drawn sharp again (works because our art is flat)."""
import sys, cv2, numpy as np; from pathlib import Path; from concurrent.futures import ProcessPoolExecutor
R = Path(__file__).resolve().parents[1]; L = R / "library/cast"; O = R / "export/cast_4k"; T, G, B = O / "1_TRANSPARENT", O / "2_GREEN_SCREEN", O / "3_BACKGROUNDS"
src = (R / "projects/_template/prep.py").read_text(encoding="utf8"); N = {"cv2": cv2, "np": np}; exec(src[src.index("GREEN=("):src.index("import shutil")].replace("k=min(1,1250/o.shape[0])", "k=1").replace("k=min(1,1250/o.shape[0]);", "k=1;"), N)
def raw(n):
    for d in ("extra", "new"):
        f = sorted((R / "projects").glob(f"*/{d}/{n}.png"))
        if f: return f[-1]
def crisp(x, s, soft=0.0):   # bigger, smooth the steps, then push every edge to its two sides
    h, w = x.shape[:2]; y = cv2.resize(x.astype(np.float32), (round(w * s), round(h * s)), interpolation=cv2.INTER_CUBIC); y = cv2.GaussianBlur(y, (0, 0), .55 * s); q = 2 * round(1.1 * s) + 1; k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (q, q))
    lo, hi = cv2.erode(y, k), cv2.dilate(y, k); d = hi - lo; t = np.clip((y - lo) / np.maximum(d, 1e-3), 0, 1); t = np.clip((t - .5) * 2.6 + .5, 0, 1); t = t * t * (3 - 2 * t); m = np.clip((d - 24) / 40, 0, 1); m = cv2.GaussianBlur(m, (0, 0), s) if soft else m
    return np.clip(y * (1 - m) + (lo + d * t) * m, 0, 255)
def bleed(o):   # colour under the edge = colour of the figure, so no green or white line is left
    a = o[..., 3]; c = o[..., :3].astype(np.float32); w = (a > 200).astype(np.float32); C, W = c * w[..., None], w.copy()
    for r in (3, 9, 31): C2, W2 = cv2.blur(C, (r, r)), cv2.blur(W, (r, r)); g = (W <= 0) & (W2 > 1e-4); C[g] = C2[g] / W2[g][:, None]; W[g] = 1
    C[W <= 0] = 0; return C
def one(n):
    f = raw(n)
    if n.startswith("bg-"):
        i = cv2.imread(str(f)); cv2.imwrite(str(B / f"{n[3:].removesuffix('-01')}.png"), cv2.resize(crisp(i, 3840 / i.shape[1], 1), (3840, 2160), interpolation=cv2.INTER_AREA).astype(np.uint8), [16, 7]); return n, "bg", 1
    foe = "foe" in n; red = R / f"library/cast_red_foe/{n}.png"; lib = cv2.imread(str(red if foe and red.exists() else L / f"{n}.png"), -1);   # Satan: from the red drawing, then our dark violet, with a clean edge (no glow: a glow cannot be keyed)
    if foe: lib[..., 3][cv2.morphologyEx((lib[..., 3] > 150).astype(np.uint8), cv2.MORPH_DILATE, np.ones((5, 5))) == 0] = 0
    o = lib; how = "library"; fit = 1
    if f:
        c = cv2.imread(str(f), -1) if f.parent.name == "extra" else (N["cut2"] if n in N["GREEN"] else N["cut"])(f)
        if c.ndim == 3 and c.shape[2] == 4:   # is it the same cut as the one we use in the films?
            z = cv2.resize(c, (lib.shape[1], lib.shape[0]), interpolation=cv2.INTER_AREA); p, q = z[..., 3] > 127, lib[..., 3] > 127; fit = (p & q).sum() / max(1, (p | q).sum())
            if fit > .97: o, how = c, "original"
    A = o[..., 3]; q, lb, st, _ = cv2.connectedComponentsWithStats((A > 3).astype(np.uint8), 8); top = np.zeros(q); np.maximum.at(top, lb.ravel(), A.ravel()); A[top[lb] < 160] = 0   # faint ghosts and specks of the cutting
    A[cv2.dilate((A > 235).astype(np.uint8), np.ones((5, 5))) == 0] = 0   # half see-through shadows cannot be keyed
    ys, xs = np.where(A > 3); o = cv2.copyMakeBorder(o[ys.min():ys.max() + 1, xs.min():xs.max() + 1], 2, 2, 2, 2, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
    s = 3840 / max(o.shape[:2]); rgb = crisp(bleed(o), s); a = crisp(o[..., 3], s)
    if foe: b_, g_, r_ = [rgb[..., q] for q in range(3)]; rd = (r_ > g_ * 1.35) & (r_ > b_ * 1.35) & (r_ > 45); l = np.clip(r_ / 190, 0, 1)[..., None]; rgb = np.where(rd[..., None], np.array([28, 8, 14], np.float32) * (1 - l) + np.array([104, 44, 62], np.float32) * l, rgb)
    a[a < 6] = 0; a[a > 249] = 255; big = np.dstack([rgb, a]).astype(np.uint8); big[a == 0] = 0; cv2.imwrite(str(T / f"{n[3:].removesuffix('-01')}.png"), big, [16, 7])
    v = rgb[a > 200]; share = lambda x: float(x.mean()); gr = share((v[:, 1] > v[:, 0] * 1.25) & (v[:, 1] > v[:, 2] * 1.25) & (v[:, 1] > 60)); bl = share((v[:, 0] > v[:, 1] * 1.3) & (v[:, 0] > v[:, 2] * 1.3) & (v[:, 0] > 60)); key = (0, 255, 0) if gr < .002 else (255, 0, 0) if bl < .002 else (255, 0, 255)
    k = min(3700 / big.shape[1], 2060 / big.shape[0]); w, h = round(big.shape[1] * k), round(big.shape[0] * k); pre = np.dstack([rgb * (a[..., None] / 255), a]); m = cv2.resize(pre, (w, h), interpolation=cv2.INTER_AREA); C = np.empty((2160, 3840, 3), np.float32); C[:] = key; y, x = (2160 - h) // 2, (3840 - w) // 2; C[y:y + h, x:x + w] = m[..., :3] + C[y:y + h, x:x + w] * (1 - m[..., 3:] / 255); cv2.imwrite(str(G / f"{n[3:].removesuffix('-01')}.png"), C.round().astype(np.uint8), [16, 7])
    return n, how, round(float(fit), 3)
if __name__ == "__main__":
    [d.mkdir(parents=True, exist_ok=True) for d in (T, G, B)]; A = [f.stem for f in sorted(L.iterdir()) if f.suffix in (".png", ".jpg") and (len(sys.argv) < 2 or f.stem in sys.argv[1:])]
    cv2.setNumThreads(2)
    with ProcessPoolExecutor(5) as ex: Z = list(ex.map(one, A))
    print(len(Z), "done.", "made from the smaller film picture:", [(n, q) for n, h, q in Z if h == "library"])
