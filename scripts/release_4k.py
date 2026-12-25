"""Packs export/cast_4k into ZIP files and puts them on GitHub as the release "pictures-4k" (too big for the normal repo). usage: release_4k.py   (first cast_4k.py). Run again after new pictures: it replaces the files."""
import subprocess, zipfile; from pathlib import Path
R = Path(__file__).resolve().parents[1]; O = R / "export/cast_4k"; Z = R / "export/cast_4k_zip"; Z.mkdir(parents=True, exist_ok=True); L = R / "library/cast"; K = {f.stem[3:].removesuffix("-01"): f.stem[:2] for f in L.glob("*.png")}
P = {"PEOPLE_transparent_4K": [("1_TRANSPARENT", "ch")], "THINGS_transparent_4K": [("1_TRANSPARENT", "pr")], "PEOPLE_and_THINGS_green_screen_4K": [("2_GREEN_SCREEN", "")], "BACKGROUNDS_4K": [("3_BACKGROUNDS", "")]}
gh = lambda *a: subprocess.run(["gh", *a, "-R", "ravibadra9/Final-Bible-Animation-Studio"], capture_output=True, text=True)
if gh("release", "view", "pictures-4k").returncode: print(gh("release", "create", "pictures-4k", "--title", "All our pictures in 4K", "--latest=false", "--notes", "All cut-out people, things and backgrounds of Why In The Bible in 4K.\n\n- **transparent**: PNG without background, longest side 3840 pixels. Drop it into any video program, no chroma key needed.\n- **green screen**: 3840 x 2160, for chroma key. Green things (trees, hut) are on blue.\n- **backgrounds**: 3840 x 2160.\n\nThe smaller versions that the studio uses are in `library/cast`.").stderr[-200:])
for n, W in P.items():
    f = Z / f"{n}.zip"
    with zipfile.ZipFile(f, "w", zipfile.ZIP_STORED) as z:
        c = 0
        for d, k in W:
            for g in sorted((O / d).glob("*.png")):
                if not k or K.get(g.stem) == k: z.write(g, f"{n}/{g.name}"); c += 1
    for t in range(4):
        r = gh("release", "upload", "pictures-4k", str(f), "--clobber")
        if not r.returncode: break
    print(n, c, "pictures", round(f.stat().st_size / 1e6), "MB", "uploaded" if not r.returncode else "FAILED " + r.stderr[-200:], flush=True)
