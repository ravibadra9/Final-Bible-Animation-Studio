"""Does the editor's checklist really stop a boring plan? usage: python tests/test_edit_checklist.py   (makes projects/_checktest and removes it again)"""
import copy, json, shutil, subprocess, sys; from pathlib import Path
R = Path(__file__).resolve().parents[1]; P = R / "projects/_checktest"; bad = []
def run(*a, s="scripts/edit_checklist.py"): r = subprocess.run([sys.executable, "-X", "utf8", str(R / s), *([str(P)] if s.startswith("scripts") else []), *a], capture_output=True, text=True, encoding="utf8", cwd=P if P.exists() else R); return r.returncode, r.stdout + r.stderr
def want(name, ok, out): print(("[OK] " if ok else "[X]  ") + name); (None if ok else bad.append(name + "\n" + out[-900:]))
if P.exists(): sys.exit("projects/_checktest exists already: look at it first")
try:
    shutil.copytree(R / "projects/_template", P); shutil.copy2(R / "projects/why-jesus-chose-peter/script.md", P / "script.md")
    c, o = run("--check"); want("no checklist = stop", c != 0, o)
    c, o = run(s="projects/_checktest/make_voice.py"); want("no checklist = no voice is ordered", c != 0 and "STOP" in o and not (P / "voice/jobs.json").exists(), o)
    run("--fill"); c, o = run("--check"); want("a plan without meaning and reasons = stop", c != 0 and "not decided" in o, o)
    A = json.loads((P / "analysis.json").read_text(encoding="utf8")); A["film"] = {k: "decided for this test" for k in A["film"]}; F = ["curious", "shock", "sad", "warm", "awe", "tense"]
    for i, q in enumerate(A["lines"]): q.update(meaning="the meaning of it", feeling=F[i % 6], shows="what we see here", why="because this picture carries the sentence", moves="moves on the word", sound="soft hit")
    save = lambda a: (P / "analysis.json").write_text(json.dumps(a, ensure_ascii=False), encoding="utf8"); save(A); run(); c, o = run("--check"); want("a decided, varied plan = CHECKLIST OK", c == 0 and "CHECKLIST OK" in o, o)
    good = (P / "checklist.json").read_text(encoding="utf8")
    def plan(name, need, dev=None, line=None):
        B = copy.deepcopy(A); [B["lines"][i].update(device=d) for i, d in (dev or {}).items()]; save(B); (P / "checklist.json").write_text(good, encoding="utf8"); run(); C = json.loads((P / "checklist.json").read_text(encoding="utf8")); [C["lines"][i].update(v) for i, v in (line or {}).items()]; (P / "checklist.json").write_text(json.dumps(C), encoding="utf8"); c, o = run("--check"); want(name, c != 0 and need in o, o)
    plan("three fires in a row = stop", "in a row, boring", {8: "wildfire", 9: "campfire", 10: "lavafall"}); plan("the same text look twice = stop", "twice in a row", line={0: dict(look="stack"), 2: dict(look="stack")}); plan("only cuts = stop", "special transitions", line={i: dict(trans="cut") for i in range(24)}); plan("an unknown style = stop", "not a locked style", line={5: dict(look="comic sans")})
    plan("a weak hook = stop", "weak hook", {0: "phone", 1: "verse", 2: "maze"}); plan("the old flat look = stop", "cinema devices", {i: d for i, d in zip(range(8, 20), ["maze", "puzzle", "well", "mask", "chess", "echo", "scale", "pile", "lock", "tangle", "venn", "ruler"])})
finally: shutil.rmtree(P, ignore_errors=True)
print("\nCHECKLIST TEST PASSED" if not bad else "\nFAILED:\n" + "\n---\n".join(bad)); sys.exit(bool(bad))
