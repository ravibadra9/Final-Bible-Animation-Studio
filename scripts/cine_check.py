"""Compiles the code of every cinema device on this PC and prints the broken ones and the graphics card. usage: cine_check.py   (GL=angle for the Intel card)"""
import collections, os, re, subprocess, sys; from pathlib import Path
R = Path(__file__).resolve().parents[1]; F = R / "engine/src/flat"; N = [m for p in sorted(F.glob("CineGL*.ts")) for m in re.findall(r'(?m)^  (\w+): D\(.*"(sky|fire|water|light|earth|edit)", "', p.read_text(encoding="utf8"))]
dup = [k for k, v in collections.Counter(n for n, _ in N).items() if v > 1]; print(len(N), "devices", dict(collections.Counter(g for _, g in N)), "double names:", dup)
r = subprocess.run(f'npx remotion render src/flat/cinecheck.tsx Check "{R / "projects/cinema-kit/build/chk"}" --sequence --image-format=jpeg --gl={os.environ.get("GL", "vulkan")} --concurrency=6 --log=verbose --timeout=60000', cwd=R / "engine", shell=True, capture_output=True, text=True, encoding="utf8", errors="replace"); o = r.stdout + r.stderr
L = {m[2]: m[1] + " " + m[2] + " " + m[3] for m in re.finditer(r'"CINE (ok|BAD) (\w+) (.*?)", source', o)}; bad = [v for v in L.values() if v.startswith("BAD")]
print("card:", next(iter(re.findall(r"CINE GPU (.*?)[\"\n]", o)), "?")); print(len(L), "compiled,", len(bad), "broken"); print("\n".join(b[:300] for b in bad)); (print(o[-1500:]) if not L else None); sys.exit(bool(bad or dup or not L))
