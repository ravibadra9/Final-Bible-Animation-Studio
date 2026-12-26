"""Every ':word' in shots.py must exist in its sentence; every picture and place must exist. Works before align.py too."""
import sys, re, json; from pathlib import Path
src = Path("film.py").read_text(encoding="utf8"); sys.argv = [str(Path("film.py").resolve())]; exec(compile(src[:src.index('last = None')], "film.py", "exec"), {"__file__": str(Path("film.py").resolve()), "__name__": "t"}); import filmlib
bad = []
def go(v, s):
    if isinstance(v, str):
        if re.match(r"^\d+:[A-Za-z]", v.split("@")[-1]):
            try: filmlib.T(v.split("@")[-1])
            except AssertionError as e: bad.append((s["at"], str(e)[:110]))
        if v.startswith("art/") and not (Path("build/public") / v).exists(): bad.append((s["at"], v))
        if v == "logo.png": bad.append((s["at"], "picture missing"))
    elif isinstance(v, dict): [go(x, s) for x in v.values()]
    elif isinstance(v, (list, tuple)): [go(x, s) for x in v]
for s in filmlib.SH: go(s, s)
print(len(filmlib.SH), "shots; missing", sorted(filmlib.MISS)); [print(*b) for b in bad]
# every sound must be in our library (2026-12-26: "rooster" was not, and the film stopped at the mix)
import re as _re; _s = Path("shots.py").read_text(encoding="utf8"); _lib = {p.stem for p in (Path("film.py").resolve().parents[2] / "library/sfx").glob("*.mp3")}
print("sounds missing:", sorted({n for b in _re.findall(r"sfx=\[([^\]]*)\]", _s) for n in _re.findall(r'"([a-z_0-9]+)', b)} - _lib))
