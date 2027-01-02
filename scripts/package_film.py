"""Folder + ZIP for the owner. usage: package_film.py projects/<slug> "<Folder name>" <File_Name> thumb1.jpg,thumb2.jpg,thumb3.jpg   (needs out/film_1080p.mp4, seo/, subtitles/*_ES.srt, thumbnails/)"""
import sys, shutil, zipfile; from pathlib import Path
P, name, fn = Path(sys.argv[1]).resolve(), sys.argv[2], sys.argv[3]; T = sys.argv[4].split(","); O = Path("D:/Bible Finished Videos"); B = O if O.exists() else Path.home() / "Videos/Bible Finished Videos"; D = B / name; D.mkdir(parents=True, exist_ok=True); Z = B / "ZIP PACKAGES"; Z.mkdir(exist_ok=True)
C = [(P / "out/film_1080p.mp4", f"{fn}_1080p.mp4", "1 VIDEO")] + [(P / "thumbnails" / t, f"THUMBNAIL_{'ABCDEFGHIJKL'[i]}_{t[2:] if t[1] == '_' else t}", "2 THUMBNAILS") for i, t in enumerate(T)] + [(P / "seo/SEO_PACKAGE.txt", "SEO_PACKAGE.txt", "3 SEO"), (next((P / "subtitles").glob("*_ES.srt")), f"{fn}_ES.srt", "4 SPANISH"), (P / "seo/SPANISH_TITLE_DESCRIPTION.txt", "SPANISH_TITLE_DESCRIPTION.txt", "4 SPANISH")]
G = f"""{name}

1 VIDEO        upload this file
2 THUMBNAILS   A is the best one. B and C are for a test (YouTube "Test & compare")
3 SEO          title, description, chapters, tags, pinned comment, end screen
4 SPANISH      YouTube Studio > Languages > add Spanish: title, description, and the .srt file
"""
z = Z / f"{fn}_FULL_PACKAGE.zip"; t = z.with_suffix(".new")
with zipfile.ZipFile(t, "w", zipfile.ZIP_STORED) as o:
    o.writestr(f"{fn}/START_HERE.txt", G)
    for s, n, k in C: shutil.copy2(s, D / n); o.write(s, f"{fn}/{k}/{n}")
o = zipfile.ZipFile(t); assert o.testzip() is None; o.close(); t.replace(z); print("FOLDER", D); print("ZIP OK", z, round(z.stat().st_size / 1e6), "MB")
import free_space; free_space.clean(P)   # owner, 2027-01-02: saved in the owner's folder = the studio's own copy goes away
