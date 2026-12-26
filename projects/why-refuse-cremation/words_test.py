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
