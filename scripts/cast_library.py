"""OUR PICTURE LIBRARY (owner, 2026-12-25: "so that we never have to make them again"). library/cast = every finished cut-out person, thing and place of all films, ready to use, on GitHub.
  python scripts/cast_library.py save            new finished pictures of all projects go into the library (sync.sh does this by itself after every answer)
  python scripts/cast_library.py save --update   also take over pictures that were changed (newest wins)
  python scripts/cast_library.py use projects/<slug>   puts the whole library into the film (build/public/art, art.json, logo)
  python scripts/cast_library.py find lamb king  which pictures exist?   LOOK HERE FIRST before a new picture is ordered."""
import json, os, shutil, subprocess, sys, tempfile; from pathlib import Path
R = Path(__file__).resolve().parents[1]; L = R / "library/cast"; X = (".png", ".jpg", ".shadow")
def sizes():
    f = L / "art.json"; return json.loads(f.read_text(encoding="utf8")) if f.exists() else {}
def save(update=False):
    L.mkdir(parents=True, exist_ok=True); best = {}
    for d in (R / "projects").glob("*/build/public/art"):
        for e in os.scandir(d):
            if e.is_file() and e.name.lower().endswith((".png", ".jpg")) and (e.name[:3] in ("ch-", "pr-", "bg-")):
                m = e.stat().st_mtime
                if e.name not in best or m > best[e.name][0]: best[e.name] = (m, Path(e.path))
    have = {e.name for e in os.scandir(L)}; new = [n for n in best if n not in have]
    if update: new += [n for n in best if n in have and "foe" not in n and best[n][1].read_bytes() != (L / n).read_bytes()]
    if not new: return 0
    import cv2
    A = sizes()
    for n in new:
        shutil.copy2(best[n][1], L / n)
        if n.startswith("ch-foe") and not best[n][1].with_suffix(".shadow").exists():   # Satan is always our dark shadow, never the red hood (owner's rule)
            with tempfile.TemporaryDirectory() as t:
                a = Path(t) / "public/art"; a.mkdir(parents=True); (Path(t) / "art.json").write_text("{}"); shutil.copy2(L / n, a / n); subprocess.run([sys.executable, "-X", "utf8", str(R / "scripts/shadow_foe.py"), str(a)], check=True, capture_output=True); shutil.copy2(a / n, L / n)
        if n.startswith("ch-foe"): (L / n).with_suffix(".shadow").touch()
        if n.endswith(".png"): o = cv2.imread(str(L / n), -1); A[n[:-4]] = round(o.shape[1] / o.shape[0], 4)
    (L / "art.json").write_text(json.dumps(dict(sorted(A.items())), indent=1), encoding="utf8", newline="\n"); index(); return len(new)
def index():
    N = sorted(e.name for e in os.scandir(L)); g = lambda p: [n.rsplit(".", 1)[0][3:].removesuffix("-01") for n in N if n.startswith(p) and not n.endswith(".shadow")]
    T = [("People", g("ch-")), ("Things", g("pr-")), ("Places", g("bg-"))]
    (L / "INDEX.md").write_text(f"# Our pictures: {sum(len(x) for _, x in T)} ready to use\n\nWritten by `scripts/cast_library.py`. Look here before a new picture is made. To see them: `library/cast_sheets/`.\n\nRules: Satan = `foe-*` (dark shadow; the old red ones are in `library/cast_red_foe`, do not use them). God = only `hands-light`; not `god-hand` (it has a smile on it).\n" + "".join(f"\n## {t} ({len(x)})\n{', '.join(x)}\n" for t, x in T), encoding="utf8", newline="\n"); sheets(N)
def sheets(N):
    import cv2, numpy as np
    S = L.parent / "cast_sheets"; S.mkdir(exist_ok=True)
    for p, t in (("ch-", "people"), ("pr-", "things"), ("bg-", "places")):
        F = [n for n in N if n.startswith(p) and not n.endswith(".shadow")]
        for k in range(0, len(F), 48):
            C = []
            for n in F[k:k + 48]:
                c = np.full((214, 200, 3), (170, 190, 120), np.uint8); o = cv2.imread(str(L / n), -1); s = min(190 / o.shape[1], 184 / o.shape[0]); o = cv2.resize(o, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); h, w = o.shape[:2]; y, x = 188 - h, (200 - w) // 2
                a = o[..., 3:] / 255 if o.shape[2] == 4 else 1.0; c[y:y + h, x:x + w] = c[y:y + h, x:x + w] * (1 - a) + o[..., :3] * a; cv2.putText(c, n.rsplit(".", 1)[0][3:].removesuffix("-01")[:24], (4, 206), 0, .42, (0, 0, 0), 1, cv2.LINE_AA); C.append(c)
            C += [np.full((214, 200, 3), 255, np.uint8)] * (-len(C) % 8); cv2.imwrite(str(S / f"{t}_{k // 48 + 1}.jpg"), np.vstack([np.hstack(C[i:i + 8]) for i in range(0, len(C), 8)]), [1, 82])
def use(p):
    B = Path(p).resolve() / "build"; D = B / "public/art"; D.mkdir(parents=True, exist_ok=True); n = 0
    for e in os.scandir(L):
        if e.name.endswith(X) and (e.name.startswith("ch-foe") or not (D / e.name).exists()): shutil.copy2(e.path, D / e.name); n += 1
    f = B / "art.json"; S = sizes(); A = {**S, **(json.loads(f.read_text(encoding="utf8")) if f.exists() else {}), **{k: v for k, v in S.items() if k.startswith("ch-foe")}}; f.write_text(json.dumps(A, indent=1), encoding="utf8")
    if not (B / "public/logo.png").exists(): shutil.copy2(R / "library/logo.png", B / "public/logo.png")
    return n
if __name__ == "__main__":
    a = sys.argv[1:] or ["save"]
    if a[0] == "save": print("PICTURE LIBRARY:", save("--update" in a), "new,", len(sizes()), "people and things")
    elif a[0] == "use": print("PICTURES READY:", use(a[1]), "copied")
    elif a[0] == "find": print("\n".join(sorted(n.name for n in L.iterdir() if any(w.lower() in n.name for w in a[1:]) and n.suffix in (".png", ".jpg"))) or "nothing: a new picture is needed")
