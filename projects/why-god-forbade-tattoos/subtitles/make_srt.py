"""Spanish SRT from the spoken word times. subtitles/es.txt: one line per spoken line, ' / ' = new subtitle."""
import json, re; from pathlib import Path
H = Path(__file__).parent; L = json.loads((H.parent / "build/words.json").read_text(encoding="utf8"))["lines"]; T = (H / "es.txt").read_text(encoding="utf8").strip().split("\n"); assert len(T) == len(L), (len(T), len(L))
C = []; import functools
def parts(t):   # " / " by hand, else after a sentence, then at commas, then in the middle
    o = []
    for p in (t.split(" / ") if " / " in t else re.split(r"(?<=[.?!;])(?<!\.\.\.) (?=\S)", t)):
        while not fit(p) or len(p) > 78:
            c = [m.end() for m in re.finditer(r"[,:] | (?=(?:y|que|pero|porque|para|con|en|de|cuando|si) )", p) if 15 < m.end() < len(p) - 12] or [m.end() for m in re.finditer(" ", p)]
            k = min(c, key=lambda i: abs(i - len(p) / 2) - (14 if p[i - 2] in ",:" else 0)); o.append(p[:k].strip()); p = p[k:].strip()
        o.append(p.strip())
    return [x for x in o if x]
def fit(p):
    if len(p) <= 42: return True
    w = p.split(); return any(max(len(" ".join(w[:i])), len(" ".join(w[i:]))) <= 42 for i in range(1, len(w)))
for q, (l, t) in enumerate(zip(L, T)):   # best mix of joining / splitting: readable speed, breaks on spoken pauses, close to the meaning
    P = parts(t); W = l["words"]; n = len(W); tot = sum(map(len, P)); pre = [sum(map(len, P[:k])) / tot for k in range(len(P) + 1)]
    end = min(l["e"] + .45, (L[q + 1]["s"] if q + 1 < len(L) else l["e"] + 1.5) - .06); at = lambda i: W[i][1] if i < n else end
    @functools.lru_cache(None)
    def go(a, i):
        if a == len(P): return (0, ()) if i == n else (1e9, ())
        best = (1e9, ())
        for b in range(a + 1, len(P) + 1):
            tx = " ".join(P[a:b])
            if not fit(tx): break
            for m in ([n] if b == len(P) else range(i + 1, n)):
                d = at(m) - at(i); cps = len(tx) / max(d, .05); c = max(0, cps - 16) ** 2 + (max(0, 1.2 - d) * 12) ** 2 + max(0, d - 6) ** 2 * 6
                if m < n:
                    c += (abs(at(m) - (l["s"] + (end - l["s"]) * pre[b])) * 3.5) ** 2 + 6 - (9 if re.search(r"[.?!:]\W*$", W[m-1][0]) else 5 if re.search(r"[,;]\W*$", W[m-1][0]) else 0)
                r = go(b, m)
                if c + r[0] < best[0]: best = (c + r[0], ((i, m, tx),) + r[1])
        return best
    for i, m, tx in go(0, 0)[1]: C.append([at(i), at(m), tx, l["n"]])
for i, c in enumerate(C):
    nxt = C[i + 1][0] if i + 1 < len(C) else c[1] + 1.5; c[1] = min(max(c[1] + .45, c[0] + len(c[2]) / 16, c[0] + 1), nxt - .06)
def wrap(s):
    if len(s) <= 42: return s
    w = s.split(); best = min(range(1, len(w)), key=lambda i: abs(len(" ".join(w[:i])) - len(" ".join(w[i:]))) - (8 if w[i - 1][-1] in ",.:;" else 0) + (100 if max(len(" ".join(w[:i])), len(" ".join(w[i:]))) > 42 else 0) + (6 if w[i - 1].lower() in "de del la el los las un una a al en y que con por su sus se le no".split() else 0))
    return " ".join(w[:best]) + "\n" + " ".join(w[best:])
import subprocess; dur = lambda f: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(H.parent / "out" / f)], capture_output=True, text=True).stdout)
PAGE = dur("film_1080p.mp4") - dur("_without_page.mp4")   # the black disclaimer page in front of the film (scripts/disclaimer.py)
assert 5 < PAGE < 12, PAGE
for c in C: c[0] += PAGE; c[1] += PAGE
C.insert(0, [.25, PAGE - .3, "Video educativo. Imágenes y voz hechas con IA. No va contra ninguna iglesia.", -1])
f = lambda x: "%02d:%02d:%02d,%03d" % (x // 3600, x // 60 % 60, x % 60, min(999, round(x % 1 * 1000)))
O = H / (H.parent.name + "_ES.srt"); O.write_text("\n".join(f"{i}\n{f(c[0])} --> {f(c[1])}\n{wrap(c[2])}\n" for i, c in enumerate(C, 1)), encoding="utf8", newline="\n")
cps = [(round(len(c[2]) / (c[1] - c[0]), 1), round(c[1] - c[0], 2), c[3], c[2]) for c in C]; print(len(C), "subtitles, average letters/s", round(sum(x[0] for x in cps) / len(cps), 1))
print("too fast:"); [print("  ", x) for x in sorted(cps, reverse=True) if x[0] > 20]; print("short:", [x for x in cps if x[1] < .8]); print("wide:", [wrap(c[2]) for c in C if max(map(len, wrap(c[2]).split("\n"))) > 42]); print("overlaps:", sum(C[i][1] > C[i + 1][0] for i in range(len(C) - 1)), "end", f(C[-1][1]))
