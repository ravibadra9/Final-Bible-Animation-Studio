"""Linker — objects in a shot must belong together (owner 2026-12-13, Ref 11 "Satan's Christmas" study LK1-LK10).

Why: in Bible Animations' videos every object relates to another one (Satan watches the people, God's hands hold
the figures, humans are chess pieces on Satan's board, the same scroll / clock comes back). In our plans every prop
stood alone (0 of 544 layers linked). Study: docs/DEVICE_MENU.md §2.

Runs LAST in app/director.py (after device_brain.finish, before the pro gate), so layer indexes no longer change.

1. Story set (LK5 / LK6): one METAPHOR prop for the whole video (from meaning.json "story", else picked from the
   script's words) plus up to 3 ANCHOR props (the same object the script returns to in several chapters). Each
   comes back >= 3 times, always the SAME image, and every return changes state (reveal -> dark tint -> glow).
2. Relations per shot (LK1 LK2 LK3 LK7):
   - carry: the same person in the next shot keeps their exact place (only the world changes),
   - holds: a hand-sized prop goes into the person's hand (`parent` = the person; moves and enters with them),
   - face_off: two people face each other,
   - looks_at: the person faces the prop / text,
   - points_to: an arrow connector joins two things,
   - set: props alone stand on one ground line, side by side, entering together.
   Every scene gets `link` = list of the relations it has; app/pro_gate.py checks the share.
"""
from __future__ import annotations

import re
from collections import Counter, defaultdict

# LK5 metaphor sets: keywords in the script -> one prop that carries the whole video's idea
METAPHORS = [
    {"id": "pr-story-chess-king-01", "name": "chess", "draw": "a carved ivory chess king piece standing on a small checkered square",
     "words": r"satan|devil|enemy|tempt\w*|battle|war\b|fight\w*|deceiv\w*|scheme|plan\w*|strateg\w*|move\w*"},
    {"id": "pr-story-scales-01", "name": "scales", "draw": "antique golden balance scales with two hanging pans",
     "words": r"justice|judg\w*|law\b|laws|punish\w*|mercy|fair\w*|guilt\w*|sentence|condemn\w*|weigh\w*"},
    {"id": "pr-story-hourglass-01", "name": "hourglass", "draw": "a tall brass-framed hourglass with golden sand",
     "words": r"lifespan|hourglass|\d+ years|years old|waited|running out|too late|countdown"},
    {"id": "pr-story-chain-01", "name": "chain", "draw": "a heavy iron chain with an open shackle",
     "words": r"slave\w*|bondage|chain\w*|prison\w*|free\w*|captiv\w*|sin\b|sins|bound"},
    {"id": "pr-story-lamp-01", "name": "lamp", "draw": "a small clay oil lamp with a bright flame",
     "words": r"light|dark\w*|hidden|truth|reveal\w*|see\b|blind\w*|night"},
    {"id": "pr-story-seed-01", "name": "seed", "draw": "a young green sapling growing out of a cracked seed in a mound of soil",
     "words": r"seed\w*|grow\w*|fruit\w*|tree|root\w*|plant\w*|kingdom|faith"},
    {"id": "pr-story-door-01", "name": "door", "draw": "an old arched wooden door standing alone, slightly open with light behind it",
     "words": r"door|gate|way\b|enter\w*|open\w*|closed|path|choose|choice"},
]
# LK3: things a hand can hold (asset id words)
HOLDABLE = re.compile(r"scroll|book|bible|lamp|candle|sword|staff|rod|cup|coin|bread|stone|tablet|key|crown|letter|map|"
                      r"hourglass|scale|jar|apple|fruit|seed|basket|money|bag|nail|torch|knife|dagger|ring|feather|pen|"
                      r"quill|loaf|fish|flask|bottle|chess|cross\b|shield|helmet|branch|flower|bowl|phone|clock")
STATES = ["reveal", "dark", "glow"]          # first, middle, last return of a story prop
VISUAL = ("hero", "support", "mid")


def _base(aid):
    return re.sub(r"-\d+$", "", aid)


def _figs(s):
    return [(i, L) for i, L in enumerate(s.get("layers", [])) if L.get("role") in VISUAL and not L.get("exit")]


def _is_ch(L):
    return str(L.get("asset", "")).startswith("ch-")


def _is_pr(L):
    return str(L.get("asset", "")).startswith("pr-")


def _shots(sc):
    shots, cur = [], None
    for s in sc:
        if not s.get("cont") or cur is None:
            cur = []
            shots.append(cur)
        cur.append(s)
    return shots


def _held(shot, registry):
    """A held picture shot (not a brain device that owns the screen, not a freeze)."""
    return not any(t["style"] in registry for s in shot for t in s.get("text_blocks", [])) and not shot[0].get("freeze_prev")


def _state(L, state, word):
    for k in ("silhouette", "fill_at", "tint", "aura"):
        L.pop(k, None)
    if state == "reveal":
        L["silhouette"] = True
        L["fill_at"] = word
    elif state == "dark":
        L["tint"] = {"color": "#7A1E16", "at_word": word}
    else:
        L["aura"] = True


def pick_metaphor(plan, story=None):
    if story and story.get("metaphor"):
        m = story["metaphor"]
        for x in METAPHORS:
            if x["name"] == str(m).lower():
                return x
        name = re.sub(r"[^a-z0-9]+", "-", str(m).lower()).strip("-")
        return {"id": f"pr-story-{name}", "name": name, "draw": story.get("draw") or str(m), "words": ""}
    text = " ".join(s.get("text", "") for s in plan["scenes"]).lower()
    best = max(METAPHORS, key=lambda x: len(re.findall(x["words"], text)))
    return best if re.search(best["words"], text) else None


def _place_story(plan, aid, shots, registry, want, used_shots, log, label):
    """Put the story prop into `want` held shots spread over the video (one per chapter first)."""
    by_ch = defaultdict(list)
    for k, shot in enumerate(shots):
        if k == 0 or k in used_shots or not _held(shot, registry):
            continue
        s0 = shot[0]
        props = [L for _, L in _figs(s0) if _is_pr(L)]
        if len(props) >= 2:
            continue
        by_ch[s0["chapter"]].append(k)
    picks = []
    chapters = list(by_ch)
    step = max(1, len(chapters) // max(1, want))
    for ch in chapters[::step]:
        if by_ch[ch]:
            picks.append(by_ch[ch][0])
    for ch in chapters:  # not enough chapters: more shots inside them
        for k in by_ch[ch][1:]:
            if len(picks) >= want:
                break
            if all(abs(k - p) > 3 for p in picks):
                picks.append(k)
    picks = sorted(picks[:want])
    for n, k in enumerate(picks):
        s0 = shots[k][0]
        hero = next((L for _, L in _figs(s0) if L.get("role") == "hero"), None)
        side = 0.8 if not hero or hero.get("x", 0.5) < 0.5 else 0.2
        state = STATES[0] if n == 0 else STATES[-1] if n == len(picks) - 1 else STATES[1]
        L = {"asset": aid, "role": "support", "x": side, "feet_y": 0.9, "height": 0.34, "motion": "none",
             "enter": {"type": "pop", "at_word": 0}, "story": label}
        _state(L, state, 0)
        s0["layers"].append(L)
        used_shots.add(k)
        log.append(f"{s0['id']}: {label} {aid} returns ({state})")
    return len(picks)


def anchors(plan, registry, metaphor_id, log, n_max=3):
    """LK6: an object the script returns to in >= 2 chapters becomes ONE image that comes back with a change."""
    sc = plan["scenes"]
    seen = defaultdict(set)
    for s in sc:
        for _, L in _figs(s):
            if _is_pr(L) and not L.get("story"):
                seen[_base(L["asset"])].add(s["chapter"])
    picks = [b for b, chs in sorted(seen.items(), key=lambda x: -len(x[1])) if len(chs) >= 2
             and not b.startswith(("pr-question", "pr-arrow", "pr-check")) and b != _base(metaphor_id or "")][:n_max]
    assets = {a["id"]: a for a in plan["assets"]}
    dropped = set()
    for b in picks:
        uses = [(s, L) for s in sc for _, L in _figs(s) if _is_pr(L) and _base(L["asset"]) == b]
        keep = next((L["asset"] for _, L in uses if L["asset"] in assets), uses[0][1]["asset"])
        for n, (s, L) in enumerate(uses):
            if L["asset"] != keep:
                dropped.add(L["asset"])
                L["asset"] = keep
            state = STATES[0] if n == 0 else STATES[-1] if n == len(uses) - 1 else STATES[1]
            if n:  # the first time it is just itself; every return shows a change
                _state(L, state, 0)
            L["story"] = "anchor"
        a = assets.get(keep)
        if a:
            a["anchor"] = True
            a["reuse_reason"] = "anchor prop: the story returns to this object, each time with a change (LK6)"
        log.append(f"anchor {keep}: {len(uses)} appearances in {len(seen[b])} chapters")
    # the extra images of an anchor are not needed any more (one image comes back); keep any still used elsewhere
    used = {L.get("asset") for s in sc for L in s.get("layers", [])} | {p.get("asset") for s in sc for L in s.get("layers", []) for p in L.get("poses", [])}
    plan["assets"] = [a for a in plan["assets"] if a["id"] not in dropped or a["id"] in used]
    return picks


def relate(plan, registry, log):
    sc = plan["scenes"]
    shots = _shots(sc)
    prev_people, prev_bg = {}, None
    for shot in shots:
        s0 = shot[0]
        bg = next((L.get("asset") for L in s0.get("layers", []) if L.get("role") == "bg"), None)
        figs = _figs(s0)
        links = []
        people = [(i, L) for i, L in figs if _is_ch(L) and not L.get("silhouette")]
        props = [(i, L) for i, L in figs if _is_pr(L)]
        # LK7 carry: the same person as the shot before keeps the same place
        for i, L in people:
            p = prev_people.get(L["asset"])
            if p and bg != prev_bg and not s0.get("freeze_prev"):  # LK7: same person, new world, same place
                L["x"], L["feet_y"], L["height"], L["face"] = p
                if L["face"] is None:
                    L.pop("face")
                links.append("carry")
        prev_people = {L["asset"]: (L.get("x", 0.5), L.get("feet_y", 0.95), L.get("height", 0.7), L.get("face")) for _, L in people}
        prev_bg = bg
        # LK2 face-off: two people look at each other
        if len(people) >= 2:
            (_, A), (_, B) = sorted(people[:2], key=lambda x: x[1].get("x", 0.5))
            A["face"], B["face"] = "right", "left"
            links.append("face_off")
        # LK3 holds: one hand-sized prop goes into the person's hand
        if people and _held(shot, registry):
            pi, P = max(people, key=lambda x: x[1].get("height", 0.5))
            for i, L in props:
                if (L.get("story") == "metaphor" or L.get("parent") is not None or L.get("role") != "support"
                        or not HOLDABLE.search(L["asset"])):  # the big meaning picture (hero) stays big
                    continue
                h = float(P.get("height") or 0.7)
                face = P.get("face") or ("right" if P.get("x", 0.5) < 0.5 else "left")
                d = 1 if face == "right" else -1
                L["parent"] = pi
                L["height"] = round(min(float(L.get("height") or 0.3), h * 0.3), 3)
                L["x"] = round(P.get("x", 0.5) + d * h * 0.17, 3)
                L["feet_y"] = round(P.get("feet_y", 0.95) - h * 0.38, 3)
                L["motion"] = P.get("motion", "none")
                L["enter"] = dict(P.get("enter") or {"type": "cut"})
                L.pop("exit", None)
                links.append("holds")
                log.append(f"{s0['id']}: {P['asset']} holds {L['asset']}")
                break
        # LK1 looks_at: the person faces something in the shot
        for _, L in people:
            sx, face = L.get("x", 0.5), L.get("face")
            tx = [o.get("x", 0.5) for _, o in figs if o is not L] + [t["x"] for s in shot for t in s.get("text_blocks", []) if t.get("x") is not None]
            if face and any((x - sx) * (1 if face == "right" else -1) > 0.05 for x in tx):
                links.append("looks_at")
                break
        if any(s.get("connectors") for s in shot):
            links.append("points_to")
        # props only: they stand together on one ground line, side by side (a set, not scattered stickers)
        if not people and len(props) >= 2 and not links:
            gy = max(L.get("feet_y", 0.9) for _, L in props)
            for _, L in props:
                L["feet_y"] = gy
            e = dict(props[0][1].get("enter") or {"type": "pop"})
            for _, L in props[1:]:
                L["enter"] = dict(e, at_word=e.get("at_word", 0))
            links.append("set")
        if any(L.get("story") for _, L in figs):
            links.append("story")
        for s in shot:
            s["link"] = sorted(set(links))


def apply(plan, registry, story=None, prompt_for=None):
    """Returns a log of what changed. `registry` = device_brain.REGISTRY (brain devices own their shot)."""
    log = []
    sc = plan["scenes"]
    mins = sum(len(s.get("text", "").split()) for s in sc) / 177
    m = pick_metaphor(plan, story)
    anchor_ids = anchors(plan, registry, m and m["id"], log)
    if m and mins >= 1.5:
        shots = _shots(sc)
        want = 3 if mins < 6 else 4 if mins < 12 else 6
        n = _place_story(plan, m["id"], shots, registry, want, set(), log, "metaphor")
        if n and not any(a["id"] == m["id"] for a in plan["assets"]):
            plan["assets"].append({"id": m["id"], "kind": "pr", "cutout": True, "batch": 1, "anchor": True, "facing": "none",
                                   "draw": m["draw"], "prompt": prompt_for(m["draw"]) if prompt_for else m["draw"], "reuse_reason": "story metaphor: returns through the video with a change (LK5)"})
        log.append(f"metaphor '{m['name']}' {m['id']} in {n} shots")
    relate(plan, registry, log)
    plan.setdefault("meta", {})["story_set"] = {"metaphor": m and m["name"], "metaphor_asset": m and m["id"], "anchors": anchor_ids}
    return log


def stats(plan, registry):
    """For the pro gate: shots with >= 2 things that have no relation."""
    shots = _shots(plan["scenes"])
    need = [sh for sh in shots if _held(sh, registry) and len(_figs(sh[0])) >= 2]
    unlinked = [sh[0]["id"] for sh in need if not sh[0].get("link")]
    kinds = Counter(k for sh in shots for k in (sh[0].get("link") or []))
    story = Counter(L.get("story") for s in plan["scenes"] for L in s.get("layers", []) if L.get("story"))
    return {"need": len(need), "unlinked": unlinked, "kinds": dict(kinds), "story": dict(story),
            "story_set": (plan.get("meta") or {}).get("story_set")}
