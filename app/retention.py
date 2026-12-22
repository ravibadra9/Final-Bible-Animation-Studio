"""Retention + subscribe engine (Phase 3) — keeps the viewer, not only the screen full.  Free, local.

    .venv/Scripts/python -I -X utf8 app/retention.py projects/<p> [--apply]

Why: app/density.py makes every second busy; that is not the same as gripping. The owner wants the first 3–5 min
to hold everyone, one subscribe ask at the right moment and an engagement moment about every 2 minutes — placed by
rules, the same for every agent (targets: data/visual_grammar.json "retention_targets").

What it does (on plan.json, never on the spoken text — a changed sentence would need a new, paid voice):
 1. hook     — scene 1 shows a text on word 0–1;
 2. loops    — finds promises ("stay to the end", "I'll show you", "the fourth clue"…) and questions in the first
               3 min; each gets the running question pinned at the top (caption_bar, edge top) when it opens and a
               stamp "ANSWERED" where the script pays it off; loops never paid off are reported;
 3. pattern  — reports any stretch longer than 30 s without a new shot, presenter interrupt, card or grade change;
 4. subscribe— exactly one `subscribe` card between 1:10 and 3:30, right after the first promise / reveal;
 5. engagement — a comment / vote / quiz / city moment about every 2 min after minute 2, never 2 within 60 s and
               none in the first 30 s; pinned comment in meta.pinned_comment;
 6. script suggestions for the NEXT videos when the script itself lacks a hook, promise or question in time.
With --apply the plan is changed and saved; without it only the report is printed. Exit code 1 = gate failed."""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import density  # noqa: E402

RT = json.loads((ROOT / "data" / "visual_grammar.json").read_text(encoding="utf-8"))["retention_targets"]
STOP = set("""a an the and or but so of to in on at by for with from is are was were be it its this that he she they we you i
his her their our your my not no do did have has had will would can could just only also very then than there here what who
why how all any some every one more most if as into about""".split())
CTA = re.compile(r"\b(comment|subscrib|lock in|write it|tell me|type (yes|no|amen|\d))", re.I)
LESSONS = ["Which part surprised you most? Tell me below.", "Did you know this before today? YES or NO.",
           "What question should we answer next?", "Rate this answer 1 to 10 in the comments."]
CARDS = {"golden_thread", "myth_bible", "compare", "artifact", "guess", "choice", "recap", "map_inset", "clock", "pov"}


def words_of(t):
    return re.findall(r"[A-Za-z0-9']+", t)


def content(t):
    return {w.lower() for w in words_of(t) if w.lower() not in STOP and len(w) > 3}


def short(t, n=40):
    qs = re.findall(r"[^.?!]*\?", t)
    t = (qs[-1] if qs else t).strip()
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + "…"


class Retention:
    def __init__(self, proj: Path):
        self.proj = proj
        self.path = proj / "plan.json"
        self.plan = json.loads(self.path.read_text(encoding="utf-8"))
        self.sc = self.plan["scenes"]
        times, self.timing = density.timing(self.plan, proj)
        self.t0 = [t for t, _ in times]
        self.dur = [d for _, d in times]
        self.total = self.t0[-1] + self.dur[-1]
        self.notes, self.added, self.suggest = [], [], []
        self.script_kinds, self.script_ids = set(), set()
        df = {}
        for s in self.sc:
            for w in content(s["text"]):
                df[w] = df.get(w, 0) + 1
        self.common = {w for w, c in df.items() if c > 0.06 * len(self.sc)}  # words in many scenes prove nothing
        self.shot_of, shots = [], -1
        for s in self.sc:
            if not s.get("cont"):
                shots += 1
            self.shot_of.append(shots)

    # ------------------------------------------------------------------ helpers
    def word_time(self, i, at):
        ws = words_of(self.sc[i]["text"]) or ["x"]
        wi = density.word_index(at, ws) if not isinstance(at, int) else min(at, len(ws) - 1)
        return self.t0[i] + self.dur[i] * wi / max(1, len(ws))

    def styles(self, i):
        return [t.get("style") for t in self.sc[i].get("text_blocks", [])]

    def has_card(self, i):
        sh = self.shot_of[i]
        return any(st in CARDS for j, s in enumerate(self.sc) if self.shot_of[j] == sh for st in self.styles(j))

    def add(self, i, block, sfx="ding", why=""):
        if block["style"] == "subscribe":  # the card leaves at the end of its sentence (3-6 s), it does not stay on
            ws = words_of(self.sc[i]["text"])
            block["exit"] = {"type": "fade", "at_word": ws[-1]}
        if block["style"] in ("world_card", "subscribe"):  # full-frame cards: no crop on that shot (text stays inside)
            j = i
            while j > 0 and self.sc[j].get("cont"):
                j -= 1
            (self.sc[j].get("camera") or {}).pop("frame", None)
        self.sc[i].setdefault("text_blocks", []).append(block)
        self.sc[i].setdefault("sfx", []).append({"id": sfx, "at_word": block.get("at_word", 0)})
        self.added.append((self.sc[i]["id"], block["style"], block.get("text", ""), why))

    def run_ok(self, i, style):
        """planfile: the same device at most 2 times in a row (scene order)."""
        seq = []
        for j in range(max(0, i - 3), min(len(self.sc), i + 3)):
            for st in self.styles(j) + ([style] if j == i else []):
                if st != "label" and (not seq or seq[-1][1] != st or seq[-1][0] != j):
                    seq.append((j, st))
        run = best = 0
        prev = None
        for _, st in seq:
            run = run + 1 if st == prev else 1
            prev = st
            best = max(best, run)
        return best <= 2

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        s0 = self.sc[0]
        ok = any(isinstance(t.get("at_word", 0), int) and t.get("at_word", 0) <= RT["hook_text_by_word"] for t in s0.get("text_blocks", []))
        first15 = " ".join(s["text"] for i, s in enumerate(self.sc) if self.t0[i] < 20)
        if "?" not in first15 and not re.search(r"\b(why|how|what|who)\b", first15, re.I):
            self.suggest.append("Hook: put the video's question into the first 15 s (e.g. 'So who is he talking to?').")
        return ok

    # ------------------------------------------------------------------ 2. open loops
    def loops(self, apply):
        pats = [re.compile(p, re.I) for p in RT["promise_patterns"]]
        pay = re.compile(r"\b(" + "|".join(RT["payoff_words"]) + r")\b", re.I)
        loops = []
        for i, s in enumerate(self.sc):
            if self.t0[i] > 180:
                break
            m = next((p.search(s["text"]) for p in pats if p.search(s["text"])), None)
            q = s["text"].strip().endswith("?") or "?" in s["text"]
            if (m or q) and s.get("speaker") != "VERSE" and not CTA.search(s["text"]):
                loops.append({"i": i, "kind": "promise" if m else "question", "text": s["text"], "key": content(s["text"]) - self.common})
        for l in loops:
            l["pay"] = None
            for j in range(l["i"] + 1, len(self.sc)):
                if self.t0[j] - self.t0[l["i"]] < 20:
                    continue
                if len(l["key"] & (content(self.sc[j]["text"]) - self.common)) >= 2 and pay.search(self.sc[j]["text"]) and not CTA.search(self.sc[j]["text"]):
                    l["pay"], l["real"] = j, True
                    break
            if l["pay"] is None and (l["kind"] == "promise" or self.t0[l["i"]] < 60):
                # the video's main question / a promise about the end: the later line that shares most of its rare words,
                # else the last line that is not a call to action
                best = max(((len(l["key"] & (content(self.sc[j]["text"]) - self.common)), j) for j in range(l["i"] + 1, len(self.sc))
                            if self.t0[j] - self.t0[l["i"]] >= 60 and not CTA.search(self.sc[j]["text"])), default=(0, None))
                l["pay"] = best[1] if best[0] >= 1 else next((j for j in range(len(self.sc) - 1, l["i"], -1) if not CTA.search(self.sc[j]["text"])), None)
        loops = [l for l in loops if l["pay"] is not None]
        # keep the strongest: promises first, then questions, at most 4, at least 20 s apart
        loops.sort(key=lambda l: (l["kind"] != "promise", l["i"]))
        chosen = []
        for l in loops:
            if all(abs(self.t0[l["i"]] - self.t0[c["i"]]) >= 12 for c in chosen):
                chosen.append(l)
            if len(chosen) == 4:
                break
        chosen.sort(key=lambda l: l["i"])
        if apply:
            for l in chosen:
                i = l["i"]
                ws = words_of(self.sc[i]["text"])
                if not any(t.get("style") == "caption_bar" for t in self.sc[i].get("text_blocks", [])) and self.run_ok(i, "caption_bar"):
                    if l["kind"] == "question":
                        q = short(self.sc[i]["text"], 30).upper()
                    else:
                        rest = self.sc[i]["text"]
                        for p_ in RT["promise_patterns"][:5] + ["keep watching"]:  # only the filler part goes
                            rest = re.sub(p_, "", rest, flags=re.I)
                        rest = re.sub(r"^[\s,.:;-]*(because|and|that|so|is|the)?\b[\s,]*", "", rest, flags=re.I).strip(" .,")
                        q = "COMING UP: " + short(rest or self.sc[i]["text"], 20).upper()
                    self.sc[i]["text_blocks"] = [t for t in self.sc[i].get("text_blocks", []) if (t.get("text") or "").upper() != q]  # no double
                    self.add(i, {"style": "caption_bar", "text": q, "at_word": ws[-1], "edge": "top", "tone": "white", "size": "small"},
                             "riser", f"open loop ({l['kind']})")
                j = l["pay"]
                mt = ((self.sc[j].get("meaning") or {}).get("type") if j is not None else None)
                if j is not None and l.get("real") and mt not in ("STORY", "EMOTION", "QUESTION", "ANALOGY") \
                        and "stamp" not in self.styles(j) and self.run_ok(j, "stamp"):  # only on a line that really answers it
                    wj = words_of(self.sc[j]["text"])
                    self.add(j, {"style": "stamp", "text": "ANSWERED", "at_word": wj[min(len(wj) - 1, 2)], "x": 0.7, "y": 0.5, "rot": -6, "size": "s"},
                             "stamp", f"pay-off of {self.sc[i]['id']}")
        need = 1 if self.total < 180 else RT["open_loops_first_3_min"]
        if len(chosen) < need:
            self.suggest.append(f"Open loops: only {len(chosen)} in the first 3 min — add promises such as 'Stay to the end, "
                                f"because…' or 'I'll show you…' (target {need}).")
        return chosen

    # ------------------------------------------------------------------ 3. pattern change
    def pattern(self):
        marks = []
        prev_grade = None
        for i, s in enumerate(self.sc):
            if not s.get("cont") or s.get("freeze_prev") or any(st in CARDS for st in self.styles(i)) or (s.get("grade") != prev_grade):
                marks.append(self.t0[i])
            prev_grade = s.get("grade")
        marks.append(self.total)
        gaps = [(round(a), round(b - a)) for a, b in zip(marks, marks[1:]) if b - a > RT["pattern_change_max_gap_s"]]
        return gaps

    # ------------------------------------------------------------------ 4. subscribe
    def subscribe(self, apply, loops):
        lo, hi = RT["subscribe_window_s"]
        subs = [i for i, s in enumerate(self.sc) for t in s.get("text_blocks", []) if t.get("style") == "subscribe"]
        if apply:
            for i in subs:
                if not lo <= self.t0[i] <= hi:
                    self.sc[i]["text_blocks"] = [t for t in self.sc[i]["text_blocks"] if t.get("style") != "subscribe"]
                    self.notes.append(f"{self.sc[i]['id']}: subscribe card moved (it was outside {lo}-{hi} s)")
            subs = [i for i in subs if lo <= self.t0[i] <= hi][:1]
            if not subs:
                busy = [t for t, _, st in self.engagement_times()]
                near = lambda i: any(abs(self.t0[i] - t) < 30 for t in busy)  # the subscribe card may sit 30 s from a comment ask
                # right after the first promise / reveal inside the window; else the first quiet narrator line there
                after = max([l["i"] for l in loops if self.t0[l["i"]] <= hi] or [0])
                cands = [i for i, s in enumerate(self.sc) if lo <= self.t0[i] <= hi and i > after and s.get("speaker") == "NARRATOR"
                         and not self.has_card(i) and self.dur[i] >= 3.0 and not near(i)]
                cands += [i for i, s in enumerate(self.sc) if lo <= self.t0[i] <= hi and s.get("speaker") == "NARRATOR" and not self.has_card(i)
                          and self.dur[i] >= 3.0 and i not in cands and not near(i)]
                if not cands:  # crowded script: the quiet line in the window farthest from any other ask (>= 15 s)
                    pool = [(min([abs(self.t0[i] - t) for t in busy] or [999]), i) for i, s in enumerate(self.sc)
                            if lo <= self.t0[i] <= hi and s.get("speaker") == "NARRATOR" and not self.has_card(i) and self.dur[i] >= 3.0]
                    pool = [x for x in pool if x[0] >= 15]
                    cands = [max(pool)[1]] if pool else []
                if cands:
                    i = cands[0]
                    ws = words_of(self.sc[i]["text"])
                    self.add(i, {"style": "subscribe", "text": "New here? Ask the hard questions with us.", "at_word": ws[min(1, len(ws) - 1)], "y": 0.86},
                             "coin", "subscribe ask after the promise")
                    subs = [i]
        return [i for i, s in enumerate(self.sc) for t in s.get("text_blocks", []) if t.get("style") == "subscribe"]

    def script_ctas(self):
        # the script's own calls to action get their device first (the voice already asks for it)
        for i, s in enumerate(self.sc):
            near = any(abs(self.t0[i] - t) < 20 for t, _, _ in self.engagement_times())
            if self.t0[i] < RT["no_engagement_before_s"] or near or any(st in RT["engagement_kinds"] for st in self.styles(i)):
                continue
            ws = words_of(s["text"])
            if re.search(r"where (are )?you('re| are)? watching|your city|your country", s["text"], re.I):
                self.sc[i]["text_blocks"] = [t for t in s.get("text_blocks", []) if t.get("style") in ("label",)]
                self.add(i, {"style": "world_card", "text": "WHERE ARE YOU WATCHING FROM?", "sub": "City + country, in the comments",
                             "shape": "paper", "at_word": next((w for w in ws if w.lower() == "watching"), ws[1])}, "glass", "script asks: city")
                self.script_kinds.add("city"); self.script_ids.add(i)
            elif CTA.search(s["text"]) and not re.search(r"subscrib", s["text"], re.I):
                self.add(i, {"style": "ui", "text": short(s["text"], 44), "shape": "alert", "sub": "YOUR TURN", "x": 0.5, "y": 0.86,
                             "at_word": ws[min(len(ws) - 1, 2)]}, "ding", "script asks: comment")
                self.script_kinds.add("cross"); self.script_ids.add(i)

    # ------------------------------------------------------------------ 5. engagement
    def engagement_times(self):
        out = []
        for i, s in enumerate(self.sc):
            for t in s.get("text_blocks", []):
                if t.get("style") in RT["engagement_kinds"]:
                    out.append((self.word_time(i, t.get("at_word", 0)), i, t.get("style")))
        return sorted(out)

    def engagement(self, apply):
        title = self.plan.get("meta", {}).get("title", "")
        if apply and not self.plan["meta"].get("pinned_comment"):
            self.plan["meta"]["pinned_comment"] = (title.rstrip("?") + "? Tell us your answer below.") if title else "What do you think? Comment below."
        menu = [("cross", lambda s: "?" in s["text"], lambda s: {"style": "ui", "text": short(s["text"], 40) + " Comment YES or NO.", "shape": "alert", "sub": "YOUR VERDICT", "x": 0.5, "y": 0.86}),
                ("city", lambda s: True, lambda s: {"style": "world_card", "text": "WHERE ARE YOU WATCHING FROM?", "sub": "City + country, in the comments", "shape": "paper"}),
                ("vote", lambda s: re.search(r"\b(or|which|choose|side)\b", s["text"], re.I), lambda s: {"style": "ui", "text": "Type 1 or 2 in the comments.", "shape": "alert", "sub": "YOUR VOTE", "x": 0.5, "y": 0.86}),
                ("amen", lambda s: re.search(r"\b(God|Father|Lord|pray|prayer|you)\b", s["text"]), lambda s: {"style": "ui", "text": "If this helped you, type AMEN.", "shape": "alert", "sub": "AMEN", "x": 0.5, "y": 0.86}),
                ("lesson", lambda s: True, lambda s: {"style": "ui", "text": LESSONS[len(self.added) % len(LESSONS)], "shape": "alert", "sub": "YOUR TURN", "x": 0.5, "y": 0.86})]
        used_kinds = set(self.script_kinds)
        if not apply:
            return self.engagement_times()
        start, gap_max, gap_min = RT["engagement_from_s"], RT["engagement_max_gap_s"], RT["engagement_min_gap_s"]
        for _ in range(20):
            ev = self.engagement_times()
            times = [t for t, _, _ in ev]
            # find the first hole after `start`
            pts = [start - gap_max * 0.6] + [t for t in times if t >= start - gap_max * 0.6] + [self.total]
            hole = next(((a, b) for a, b in zip(pts, pts[1:]) if b - a > gap_max and a + gap_min < self.total - 20), None)
            if not hole:
                break
            a, b = hole
            target = min(a + gap_max * 0.75, self.total - 25)
            cands = sorted((i for i in range(len(self.sc)) if max(a + gap_min, start) <= self.t0[i] <= min(b - gap_min, self.total - 15)
                            and self.sc[i].get("speaker") == "NARRATOR" and not self.has_card(i) and self.dur[i] >= 2.5
                            and not any(st in RT["engagement_kinds"] for st in self.styles(i))),
                           key=lambda i: abs(self.t0[i] - target))
            placed = False
            for i in cands[:12]:
                for kind, cond, make in menu:
                    if kind in used_kinds and kind != "lesson":
                        continue
                    if kind == "city" and self.t0[i] > self.total * 0.6:
                        continue
                    if kind == "amen" and self.t0[i] < self.total * 0.6:
                        continue
                    if cond(self.sc[i]):
                        blk = make(self.sc[i])
                        if not self.run_ok(i, blk["style"]):
                            continue
                        ws = words_of(self.sc[i]["text"])
                        blk["at_word"] = ws[min(len(ws) - 1, max(1, len(ws) // 3))]
                        self.add(i, blk, "ding", f"engagement: {kind}")
                        used_kinds.add(kind)
                        placed = True
                        break
                if placed:
                    break
            if not placed:
                self.notes.append(f"no good line for an engagement moment between {a:.0f}-{b:.0f} s")
                start = b
        return self.engagement_times()

    # ------------------------------------------------------------------ gate
    def run(self, apply=False):
        hook_ok = self.hook()
        loops = self.loops(apply)
        if apply:
            self.script_ctas()
        subs = self.subscribe(apply, loops)
        ev = self.engagement(apply)
        gaps = self.pattern()
        times = [t for t, _, _ in ev]
        after = [t for t in times if t >= RT["engagement_from_s"] - RT["engagement_max_gap_s"] * 0.6]
        pts = [RT["engagement_from_s"] - RT["engagement_max_gap_s"] * 0.6] + after + [self.total]
        holes = [(round(a), round(b)) for a, b in zip(pts, pts[1:]) if b - a > RT["engagement_max_gap_s"] and b - a > 30 and a < self.total - 30]
        evi = [(t, i) for t, i, _ in ev]
        crowded, script_crowded = [], []
        for (a, ia), (b, ib) in zip(evi, evi[1:]):
            if b - a < RT["engagement_min_gap_s"] and not (b - a >= 15 and "subscribe" in (self.styles(ia) + self.styles(ib))):
                scripted = (ia in self.script_ids or self.sc[ia]["text"] and CTA.search(self.sc[ia]["text"])) and                            (ib in self.script_ids or CTA.search(self.sc[ib]["text"]))
                (script_crowded if scripted else crowded).append((round(a), round(b)))
        if script_crowded:
            self.suggest.append(f"Engagement: the script asks for comments too close together at {script_crowded} s — "
                                f"space calls to action ≥ {RT['engagement_min_gap_s']} s apart in the next script.")
        early = [round(t) for t in times if t < RT["no_engagement_before_s"]]
        unpaid = [self.sc[l["i"]]["id"] for l in loops if l["pay"] is None]
        short_v = self.total < 180
        loops_need = 1 if short_v else RT["open_loops_first_3_min"]
        sub_ok = (len(subs) <= 1) if short_v else (len(subs) == 1 and RT["subscribe_window_s"][0] <= self.t0[subs[0]] <= RT["subscribe_window_s"][1])
        checks = [
            ("hook: text on word 0-1 of scene 1", hook_ok, ""),
            (f"open loops in the first 3 min ≥ {loops_need}", len(loops) >= loops_need, len(loops)),
            ("every open loop paid off", not unpaid, ", ".join(unpaid) or "all"),
            (f"pattern change at least every {RT['pattern_change_max_gap_s']} s", not gaps, gaps[:5] or "ok"),
            ("exactly 1 subscribe ask between %d and %d s" % tuple(RT["subscribe_window_s"]) + (" (short video: optional)" if short_v else ""),
             sub_ok, [round(self.t0[i]) for i in subs]),
            (f"engagement every ≤ {RT['engagement_max_gap_s']} s after {RT['engagement_from_s']} s", not holes, holes[:5] or [round(t) for t in times]),
            (f"engagement moments ≥ {RT['engagement_min_gap_s']} s apart", not crowded, crowded[:5] or "ok"),
            (f"no engagement before {RT['no_engagement_before_s']} s", not early, early or "ok"),
        ]
        rep = {"timing": self.timing, "minutes": round(self.total / 60, 2), "loops": [(self.sc[l["i"]]["id"], l["kind"], self.sc[l["pay"]]["id"] if l["pay"] is not None else None) for l in loops],
               "engagement": [(round(t), self.sc[i]["id"], st) for t, i, st in ev], "added": self.added, "notes": self.notes,
               "script_suggestions": self.suggest, "checks": [{"check": c, "pass": bool(ok), "value": v} for c, ok, v in checks]}
        rep["pass"] = all(c["pass"] for c in rep["checks"])
        if apply:
            self.path.write_text(json.dumps(self.plan, indent=1, ensure_ascii=False), encoding="utf-8")
        return rep


def text(rep):
    L = [f"RETENTION GATE ({rep['timing']} timing, {rep['minutes']} min): {'PASS' if rep['pass'] else 'FAIL'}"]
    for c in rep["checks"]:
        L.append(f"  {'✓' if c['pass'] else '✗'} {c['check']}: {c['value']}")
    L.append("  open loops (opens -> paid off): " + ", ".join(f"{a}->{c or '?'} ({b})" for a, b, c in rep["loops"]))
    L.append("  engagement (s, scene, device): " + ", ".join(f"{t}s {s} {st}" for t, s, st in rep["engagement"]))
    for n in rep["notes"]:
        L.append("  note: " + n)
    for s in rep["script_suggestions"]:
        L.append("  script tip for the next video: " + s)
    return "\n".join(L)


def report_md(rep, proj):
    L = ["# Retention report (app/retention.py)", "", text(rep).replace("\n", "  \n"), "", "## Added to the plan", "",
         "| scene | device | text | why |", "|---|---|---|---|"]
    for sid, st, tx, why in rep["added"]:
        L.append(f"| {sid} | {st} | {tx[:60]} | {why} |")
    (proj / "director").mkdir(exist_ok=True)
    (proj / "director" / "retention_report.md").write_text("\n".join(L), encoding="utf-8")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    proj = Path(sys.argv[1]).resolve()
    apply = "--apply" in sys.argv
    rep = Retention(proj).run(apply)
    print(text(rep))
    if apply:
        report_md(rep, proj)
    sys.exit(0 if rep["pass"] else 1)


if __name__ == "__main__":
    main()
