"""FREE SPACE (owner, 2027-01-02): as soon as a video is saved in the owner's folder, the studio's own copy goes away.
usage: free_space.py [projects/<slug> ...] [--dry]   (without a name: all projects). package_film.py calls it by itself.
Only if the SAME video (every byte) is in D:/Bible Finished Videos (folder or ZIP): deletes projects/<slug>/out/*.mp4 and what can be made again in build/. NEVER touched: voice/ (paid), script, shots, new/, and the word times (heard.pkl, words.json, lines.json)."""
import shutil, sys, zipfile; from pathlib import Path
R = Path(__file__).resolve().parents[1]; DRY = "--dry" in sys.argv; A = [Path(a).resolve() for a in sys.argv[1:] if not a.startswith("--")] or sorted(p.parent for p in (R / "projects").glob("*/out")); D = Path("D:/Bible Finished Videos"); D = D if D.exists() else Path.home() / "Videos/Bible Finished Videos"
KEEP = {"heard.pkl", "words.json", "lines.json", "film.json", "film_sfx.json", "art.json"}; size = lambda p: sum(f.stat().st_size for f in p.rglob("*") if f.is_file()) if p.is_dir() else p.stat().st_size
def same(a, b):
    while True:
        x, y = a.read(1 << 22), b.read(1 << 22)
        if x != y: return False
        if not x: return True
def saved(f):
    n = f.stat().st_size
    for g in D.rglob("*.mp4"):
        if g.stat().st_size == n:
            with open(f, "rb") as a, open(g, "rb") as b:
                if same(a, b): return g
    for z in D.rglob("*.zip"):
        with zipfile.ZipFile(z) as q:
            for i in q.infolist():
                if i.file_size == n and i.filename.endswith(".mp4"):
                    with open(f, "rb") as a, q.open(i) as b:
                        if same(a, b): return z
def clean(p):
    f = p / "out/film_1080p.mp4"
    if not f.exists() or p.name == "why-god-created-lucifer": return 0   # its build/ is the base of our cast (prep.py)
    g = saved(f)
    if not g: print(f"{p.name}: KEPT, this video is not in the owner's folder"); return 0
    L = list((p / "out").glob("*.mp4")) + [q for q in (p / "out").glob("_*pieces")] + [q for q in (p / "build").glob("*") if q.name not in KEEP]; s = sum(size(q) for q in L)
    if not DRY: [shutil.rmtree(q) if q.is_dir() else q.unlink() for q in L]
    print(f"{p.name}: {'would free' if DRY else 'freed'} {s / 1e9:.2f} GB (saved in {g.relative_to(D)})"); return s
if __name__ == "__main__": print(f"all together {sum(clean(p) for p in A) / 1e9:.1f} GB")
