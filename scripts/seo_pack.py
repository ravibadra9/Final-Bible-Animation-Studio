"""The SEO file and the Spanish file of a film. usage: seo_pack.py projects/<slug>   Reads seo.json of the film + build/words.json; the chapter times already contain the black disclaimer page (film_1080p minus _without_page)."""
import json, subprocess, sys; from itertools import groupby; from pathlib import Path
P = Path(sys.argv[1]); D = json.loads((P / "seo.json").read_text(encoding="utf8")); L = json.loads((P / "build/words.json").read_text(encoding="utf8"))["lines"]
dur = lambda f: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(P / "out" / f)], capture_output=True, text=True).stdout)
page = dur("film_1080p.mp4") - dur("_without_page.mp4"); assert 5 < page < 12, page
S = [next(g)["s"] for _, g in groupby(L, lambda l: l["act"])]; assert len(S) == len(D["chapters"]) == len(D["capitulos"]), (len(S), len(D["chapters"]), len(D["capitulos"]))
T = ["0:00"] + [f"{int((s + page) // 60)}:{int((s + page) % 60):02d}" for s in S[1:]]
AI = "The scenes are artistic illustrations, not photos or historical records. The pictures and the voice were made with the help of AI tools."
en = f"""THUMBNAILS: {D['thumbs']} Use B and C in YouTube "Test & compare".
END SCREEN: {D['end']}

===== 1. TITLE (copy) =====
{D['title']}

Titles for a test later:
""" + "\n".join(D["titles"]) + f"""

===== 2. DESCRIPTION (copy) =====
{D['desc']}

In this video:
""" + "\n".join("- " + x for x in D["points"]) + f"""

{D['ask']}

TIMESTAMPS
""" + "\n".join(f"{t} {c}" for t, c in zip(T, D["chapters"])) + f"""

BIBLE VERSES (World English Bible)
{D['verses']}
""" + (f"\nSOURCES\n{D['sources']}\n" if D.get("sources") else "") + f"""
DISCLAIMER
This video is for Bible study and education. {AI} {D['fair']} Please check every verse in your own Bible.

{D['hash']}

===== 3. TAGS (copy) =====
{D['tags']}

===== 4. PINNED COMMENT (copy) =====
{D['pin']}
"""
es = f"""TÍTULO
{D['titulo']}

DESCRIPCIÓN
{D['descripcion']}

CAPÍTULOS
""" + "\n".join(f"{t} {c}" for t, c in zip(T, D["capitulos"])) + f"""

AVISO
Este video es para el estudio de la Biblia y la educación. Las escenas son ilustraciones artísticas. Las imágenes y la voz se hicieron con ayuda de herramientas de IA. {D['justo']} Revisa cada versículo en tu propia Biblia.
"""
assert len(D["title"]) <= 100 and len(D["titulo"]) <= 100 and len(D["tags"]) <= 500 and all(len(x) <= 100 for x in D["titles"]), "too long for YouTube"
(P / "seo").mkdir(exist_ok=True); (P / "seo/SEO_PACKAGE.txt").write_text(en, encoding="utf8"); (P / "seo/SPANISH_TITLE_DESCRIPTION.txt").write_text(es, encoding="utf8"); print("seo ok, page", round(page, 2), T)
