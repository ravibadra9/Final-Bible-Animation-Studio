"""Does the editor's checklist really stop a boring plan? usage: python tests/test_edit_checklist.py   (makes projects/_checktest and removes it again)"""
import copy, json, shutil, subprocess, sys; from pathlib import Path
R = Path(__file__).resolve().parents[1]; P = R / "projects/_checktest"; bad = []
def run(*a, s="scripts/edit_checklist.py"): r = subprocess.run([sys.executable, "-X", "utf8", str(R / s), *([str(P)] if s.startswith("scripts") else []), *a], capture_output=True, text=True, encoding="utf8", cwd=P if P.exists() else R); return r.returncode, r.stdout + r.stderr
def want(name, ok, out): print(("[OK] " if ok else "[X]  ") + name); (None if ok else bad.append(name + "\n" + out[-900:]))
if P.exists(): sys.exit("projects/_checktest exists already: look at it first")
try:
    shutil.copytree(R / "projects/_template", P); t = (R / "projects/why-jesus-chose-peter/script.md").read_text(encoding="utf8"); a = "Go back to that night."; assert a in t
    t = t.replace(a, "Let's make a deal: if this answer surprises you, you subscribe.\n" + a).rstrip("\n") + "\nDid it surprise you? Then subscribe, because the next question is even stranger.\n"; (P / "script.md").write_text(t, encoding="utf8")
    c, o = run("--check"); want("no checklist = stop", c != 0, o)
    c, o = run(s="projects/_checktest/make_voice.py"); want("no checklist = no voice is ordered", c != 0 and "STOP" in o and not (P / "voice/jobs.json").exists(), o)
    run("--fill"); c, o = run("--check"); want("a plan without meaning and reasons = stop", c != 0 and "not decided" in o, o)
    A = json.loads((P / "analysis.json").read_text(encoding="utf8")); A["film"] = {k: "decided for this test" for k in A["film"]}; F = ["curious", "shock", "sad", "warm", "awe", "tense"]
    for i, q in enumerate(A["lines"]): q.update(meaning="the meaning of it", feeling=F[i % 6], shows="we see: " + q["text"][:40], why=f"picture {i} carries the words: " + q["text"], moves="moves on the word", sound="soft hit")
    [q.update(device=d) for q, d in zip([q for q in A["lines"] if "subscribe" in q["text"]], ("btn", "poll"))]
    # the good plan must keep the rule "12 % old devices" by itself: which ones --fill proposes changes with every new film
    sys.path.insert(0, str(R / "scripts")); from device_brain import BRAIN, CINE; L = A["lines"]; have = [d.strip() for q in L for d in q["device"].split("+")]; miss = int(len(L) * .12) + 1 - sum(BRAIN[d]["kit"] == "old" for d in have if d in BRAIN)
    free = [d for d in BRAIN if BRAIN[d]["kit"] == "old" and d not in have and d not in ("btn", "poll")]; spots = [q for i, q in enumerate(L) if i > 4 and q["device"] in CINE][::4]; [q.update(device=d) for q, d in zip(spots[:max(0, miss)], free)]
    save = lambda a: (P / "analysis.json").write_text(json.dumps(a, ensure_ascii=False), encoding="utf8"); save(A); run(); c, o = run("--check"); want("a decided, varied plan = CHECKLIST OK", c == 0 and "CHECKLIST OK" in o, o)
    want("the second look runs too", "cross-check" in o, o)
    good = (P / "checklist.json").read_text(encoding="utf8")
    def plan(name, need, dev=None, line=None):
        B = copy.deepcopy(A); [B["lines"][i].update(device=d) for i, d in (dev or {}).items()]; save(B); (P / "checklist.json").write_text(good, encoding="utf8"); run(); C = json.loads((P / "checklist.json").read_text(encoding="utf8")); [C["lines"][i].update(v) for i, v in (line or {}).items()]; (P / "checklist.json").write_text(json.dumps(C), encoding="utf8"); c, o = run("--check"); want(name, c != 0 and need in o, o)
    plan("three fires in a row = stop", "in a row, boring", {8: "wildfire", 9: "campfire", 10: "lavafall"}); plan("the same text look twice = stop", "twice in a row", line={0: dict(look="stack"), 2: dict(look="stack")}); plan("only cuts = stop", "special transitions", line={i: dict(trans="cut") for i in range(24)}); plan("an unknown style = stop", "not a locked style", line={5: dict(look="comic sans")})
    plan("a weak hook = stop", "weak hook", {0: "phone", 1: "verse", 2: "maze"}); plan("the old flat look = stop", "cinema devices", {i: d for i, d in zip(range(8, 20), ["maze", "puzzle", "well", "mask", "chess", "echo", "scale", "pile", "lock", "tangle", "venn", "ruler"])})
    save(A); (P / "checklist.json").write_text(good, encoding="utf8"); B = copy.deepcopy(A); [q.update(why="because this picture carries the sentence") for q in B["lines"]]; save(B); c, o = run("--check"); want("copied reasons = stop", c != 0 and "reasons were copied" in o, o)
    save(A); (P / "script.md").write_text(t.replace("you subscribe.", "please subscribe."), encoding="utf8"); B = json.loads(json.dumps(A).replace("you subscribe.", "please subscribe.")); save(B); (P / "checklist.json").write_text(good.replace("you subscribe.", "please subscribe."), encoding="utf8"); c, o = run("--check"); want("begging for a subscribe = stop", c != 0 and "begging" in o, o)
    plan0 = t; (P / "script.md").write_text(t.replace("=== ACT", "- Format: 9:16\n\n=== ACT", 1), encoding="utf8"); (P / "checklist.json").unlink(); (P / "analysis.json").unlink(); run("--fill"); C = json.loads((P / "checklist.json").read_text(encoding="utf8"))["lines"]; sys.path.insert(0, str(R / "scripts")); from device_brain import TALL, FIXED; want("a Short gets only devices drawn for the tall picture", all(d.strip() in TALL | FIXED for q in C for d in q["device"].split("+")) and all(d in TALL | FIXED for q in C for d in q["ideas"]), str([q["device"] for q in C]))
    c, o = run("--old"[:0] or "--check"); want("a Short that is too long = stop", c != 0 and "limit 58" in o, o)
    r = subprocess.run([sys.executable, "-X", "utf8", str(R / "scripts/edit_checklist.py"), "--old"], capture_output=True, text=True, encoding="utf8"); want("the whole old collection is in the checklist", r.returncode == 0 and "ALL IN" in r.stdout, r.stdout)
finally: shutil.rmtree(P, ignore_errors=True)
print("\nCHECKLIST TEST PASSED" if not bad else "\nFAILED:\n" + "\n---\n".join(bad)); sys.exit(bool(bad))
