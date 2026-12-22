"""Editor pass — runs after app/director.py builds the raw plan. It edits the plan like a video editor would.

Why (owner review 2026-12-09, docs/VIDEO1_EDITOR_REVIEW.md): the raw plan used one template for every shot. The hero was
always on the left, every prop popped in and floated, the camera recipe never changed, transitions were 94 % cuts, and
faces pointed away from their text. This pass fixes the template feel:

1. Mirror rhythm: shots with a hero switch sides (hero left + text right, then hero right + text left).
2. Face -> text: the hero gets `face` toward the screen centre (the text side). app/resolve.py flips the image when
   `face` differs from the image's own facing (data/vg/facing.json, tagged by eye).
3. Chapter kits: every chapter gets an editing "feel" (punchy / calm / story / argue / holy) from its sentence types and
   mood: its own prop entrances, prop motions, text animations, camera moves and transitions. Next chapters never share a kit.
4. Inside a kit, the least-used choice is picked and never the same twice in a row.

`variety(plan)` measures the result; app/density.py shows it as part of the gate.
"""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_F = ROOT / "data" / "vg" / "facing.json"
FACING = {k: v for k, v in json.loads(_F.read_text(encoding="utf-8")).items() if not k.startswith("_")} if _F.exists() else {}

KITS = {
    "punchy": {"enter": ["drop", "pop", "slide_up", "grow"], "motion": ["sway", "float", "pulse"],
               "anim": ["pop", "fly_l", "slide_up", "slam"], "cams": ["push_in", "pan_lr", "pull_out", "pan_rl"],
               "trans": ["flash", "defocus", "slide_down", "cut"], "amount": 1.12, "swish": ["whip", "swoosh_up", "hit"]},
    "calm": {"enter": ["fade", "grow", "peek", "draw"], "motion": ["drift", "float", "sway"],
             "anim": ["fade_settle", "type", "wipe"], "cams": ["drift", "tilt_up", "push_in", "pull_out"],
             "trans": ["dissolve", "defocus", "dip_black", "cut"], "amount": 1.07, "swish": ["whoosh_soft", "wind_gust", "page_turn"]},
    "story": {"enter": ["peek", "draw", "pop", "fade"], "motion": ["sway", "idle_bob", "drift"],
              "anim": ["wipe", "fade_settle", "slide_up", "type"], "cams": ["pan_lr", "pan_rl", "push_in", "tilt_up"],
              "trans": ["defocus", "flash", "dissolve", "cut"], "amount": 1.09, "swish": ["curtain_whoosh", "whoosh_soft", "page_turn"]},
    "argue": {"enter": ["drop", "pop", "slide_up", "draw"], "motion": ["pulse", "sway", "float"],
              "anim": ["fly_r", "pop", "cut", "slam"], "cams": ["push_in", "pan_rl", "pull_out", "push_in"],
              "trans": ["flash", "defocus", "cut", "cut"], "amount": 1.12, "swish": ["whip", "stamp", "hit"]},
    "holy": {"enter": ["ghost", "fade", "grow", "peek"], "motion": ["float", "pulse", "drift"],
             "anim": ["fade_settle", "type", "slide_up"], "cams": ["tilt_up", "pull_out", "drift", "push_in"],
             "trans": ["flash", "dissolve", "iris", "cut"], "amount": 1.08, "swish": ["magic", "whoosh_soft", "choir_swell"]},
}
KIT_ORDER = ["punchy", "story", "argue", "calm", "holy"]
TEXT_ANIM = {"keyword", "stack", "quiet", "quote_badge", "number", "big_word", "equation", "branch"}
# fixed-place or full-frame devices: never mirrored
NO_MIRROR = {"date_stamp", "subscribe", "ui", "caption_bar", "pov", "hidden_lamp", "chapter_title", "chapter_card", "golden_thread",
             "myth_bible", "compare", "artifact", "guess", "choice", "recap", "map_inset", "clock", "progress", "pause", "emote", "evidence"}


def _least(options, used, last):
    """Least-used option of the chapter, never the same as the last one."""
    pool = [o for o in options if o != last] or options
    return min(pool, key=lambda o: (used[o], options.index(o)))


def chapter_kit(scenes, prev):
    types = Counter((s.get("types") or ["CLAIM"])[0] for s in scenes)
    moods = " ".join(c for s in scenes for c in s.get("cues", []) if "MOOD" in c).lower()
    n = max(1, len(scenes))
    if any(m in moods for m in ("divine", "glory", "reverent")) or types["GOD"] / n > 0.25:
        kit = "holy"
    elif any(m in moods for m in ("nocturnal", "mystery", "somber", "sad")) or types["EMO"] / n > 0.2:
        kit = "calm"
    elif (types["CON"] + types["ARG"] + types["Q"]) / n > 0.35:
        kit = "argue"
    elif (types["ACT"] + types["PLACE"] + types["PER"] + types["TIME"]) / n > 0.3:
        kit = "story"
    else:
        kit = "punchy"
    if kit == prev:
        kit = KIT_ORDER[(KIT_ORDER.index(kit) + 1) % len(KIT_ORDER)]
    return kit


def _mirror_scene(s):
    fr = (s.get("camera") or {}).get("frame")
    for L in s["layers"]:
        if L.get("role") in ("bg", "fx"):
            continue
        if L.get("role") == "fg" or not fr:
            L["x"] = round(1 - L["x"], 3)
        else:
            L["x"] = round(2 * fr["x"] - L["x"], 3)
    for t in s["text_blocks"]:
        if t["style"] in NO_MIRROR or "x" not in t:
            continue
        t["x"] = round(1 - t["x"], 3)
        if isinstance(t.get("point"), list):
            t["point"] = [round(1 - t["point"][0], 3), t["point"][1]]
        if t.get("edge") in ("left", "right"):
            t["edge"] = "left" if t["edge"] == "right" else "right"
        if "rot" in t:
            t["rot"] = -t["rot"]


def _screen_x(s, L):
    fr = (s.get("camera") or {}).get("frame")
    if not fr or L.get("role") in ("fg",):
        return L["x"]
    return 0.5 + (L["x"] - fr["x"]) * fr["zoom"]


def apply(plan):
    scenes = plan["scenes"]
    assets = {a["id"]: a for a in plan.get("assets", [])}
    for aid, a in assets.items():
        if aid in FACING:
            a["facing"] = FACING[aid]
    # shots
    shots, cur = [], None
    for s in scenes:
        if not s.get("cont") or cur is None:
            cur = []
            shots.append(cur)
        cur.append(s)
    # chapter kits
    by_ch = {}
    for s in scenes:
        by_ch.setdefault(s["chapter"], []).append(s)
    kits, prev = {}, None
    for ch, ss in by_ch.items():
        kits[ch] = prev = chapter_kit(ss, prev)
    used = {ch: {k: Counter() for k in ("enter", "motion", "anim", "cams", "trans")} for ch in by_ch}
    last = {k: None for k in ("enter", "motion", "anim", "cams", "trans")}
    side_turn = Counter()
    shot_in_ch = Counter()
    for shot in shots:
        s0 = shot[0]
        ch = s0["chapter"]
        kit, u = KITS[kits[ch]], used[ch]
        shot_in_ch[ch] += 1
        # 1. mirror rhythm (freeze shots keep the presenter where the engine puts him)
        hero = next((L for L in s0["layers"] if L.get("role") == "hero"), None)
        if hero and not s0.get("freeze_prev") and abs(_screen_x(s0, hero) - 0.5) > 0.08:
            side_turn[ch] += 1
            if side_turn[ch] % 2 == 0:
                for s in shot:
                    _mirror_scene(s)
                s0["notes"] = s0.get("notes", "") + " | mirrored (hero right, text left)"
        # 2. camera + transition of the shot
        if not s0.get("freeze_prev"):
            cam = s0.get("camera") or {}
            mv = _least(kit["cams"], u["cams"], last["cams"])
            u["cams"][mv] += 1
            last["cams"] = mv
            cam["move"], cam["amount"] = mv, kit["amount"]
            for s in shot:
                s["camera"] = cam
            if s0["id"] != "s001":
                if s0.get("transition_in") not in (None, "cut"):  # chapter start: the kit's softest / boldest non-cut
                    s0["transition_in"] = next(t for t in kit["trans"] if t != "cut")
                elif shot_in_ch[ch] % 3 == 0:  # an editor cuts most of the time; every 3rd shot gets the kit's transition
                    tr = _least([t for t in kit["trans"] if t != "cut"], u["trans"], last["trans"])
                    u["trans"][tr] += 1
                    last["trans"] = tr
                    s0["transition_in"] = tr
                else:
                    s0["transition_in"] = "cut"
        # 2b. shot sound: a plain cut needs no whoosh every time; others get the kit's sound (95 identical whooshes before)
        if not s0.get("freeze_prev"):
            sw = [x for x in s0.get("sfx", []) if x.get("id") == "whoosh_soft" and x.get("at_word") == 0]
            for x in sw:
                if s0.get("transition_in", "cut") == "cut" and shot_in_ch[ch] % 2 == 0:
                    s0["sfx"].remove(x)
                else:
                    u.setdefault("swish", Counter())
                    x["id"] = _least(kit["swish"], u["swish"], last.get("swish"))
                    u["swish"][x["id"]] += 1
                    last["swish"] = x["id"]
        # 2c. depth focus pull (Ref 3/4/R04: blur rich/library backgrounds behind hero or argument cards)
        bg_l = next((L for L in s0["layers"] if L.get("role") == "bg"), None)
        has_card = any(t["style"] in ("verse_card", "dict", "word_study", "evidence", "quote_badge", "document") for s in shot for t in s["text_blocks"])
        bg_asset = str((bg_l or {}).get("asset", ""))
        rich_bg = bg_l and (not bg_asset.startswith("bg-builtin-") or bg_asset == "bg-builtin-library")
        if hero and rich_bg and not s0.get("freeze_prev") and not s0.get("focus") and (has_card or (s0.get("types") or [""])[0] in ("ARG", "CON", "EMO", "VERSE", "WORD") or shot_in_ch[ch] % 3 == 1):
            for s in shot:
                s["focus"] = {"at_word": 0, "bg_blur": 6.0, "bg_grey": 0.18}
        # 3. layers: face, entrance, motion, aura on dark/moody worlds (L72)
        dark_scene = bg_asset == "bg-builtin-night" or s0.get("grade") in ("dark", "night", "red", "fire", "spot") or s0.get("world") in ("COSMOS", "CURSE", "EXILE")
        for s in shot:
            for L in s["layers"]:
                role = L.get("role")
                sx = _screen_x(s, L)
                if dark_scene and role in ("hero", "support") and not L.get("silhouette") and not str(L.get("asset", "")).startswith("ch-presenter"):
                    L["aura"] = True
                if role == "fg" and str(L.get("asset", "")).startswith("ch-"):
                    if abs(sx - 0.5) > 0.05:
                        L["face"] = "right" if sx < 0.5 else "left"
                if role in ("bg", "fx", "fg"):
                    continue
                if role == "hero" or (role == "support" and str(L.get("asset", "")).startswith("ch-")):
                    # Face toward the objects / texts / other characters in the scene, else toward screen centre.
                    targets = [_screen_x(s, o) for o in s["layers"] if o is not L and o.get("role") not in ("bg", "fx", "fg")]
                    targets += [t["x"] for t in s["text_blocks"] if t.get("x") is not None and t["style"] not in ("caption_bar", "emote", "label")]
                    if targets:
                        tx = sum(targets) / len(targets)
                        if abs(tx - sx) > 0.06:
                            L["face"] = "right" if tx > sx else "left"
                        elif abs(sx - 0.5) > 0.05:
                            L["face"] = "right" if sx < 0.5 else "left"
                    elif abs(sx - 0.5) > 0.05:
                        L["face"] = "right" if sx < 0.5 else "left"
                e = L.get("enter") or {}
                if role in ("support", "mid") and e.get("type") not in (None, "cut", "slide_up"):
                    if str(L.get("asset", "")).startswith("ch-") and role == "support":
                        e["type"] = "slide_l" if sx < 0.5 else "slide_r"
                    else:
                        t = _least(kit["enter"], u["enter"], last["enter"])
                        u["enter"][t] += 1
                        last["enter"] = t
                        e["type"] = t
                if role == "support" and L.get("motion") == "float" and not str(L.get("asset", "")).startswith("ch-"):
                    m = _least(kit["motion"], u["motion"], last["motion"])
                    u["motion"][m] += 1
                    last["motion"] = m
                    L["motion"] = m
            for t in s["text_blocks"]:
                if t["style"] in TEXT_ANIM and t.get("anim") in (None, "fade_settle", "pop"):
                    a = _least(kit["anim"], u["anim"], last["anim"])
                    if a in ("fly_l", "fly_r"):
                        a = "fly_l" if t.get("x", 0.5) < 0.5 else "fly_r"
                    u["anim"][a] += 1
                    last["anim"] = a
                    t["anim"] = a
                    if a in ("fly_l", "fly_r"):
                        t.setdefault("rot", -4)
    # 4. a big word is a full-screen beat: alone in its sentence and the last beat of its shot, else a normal keyword
    for shot in shots:
        hero = next((L for L in shot[0]["layers"] if L.get("role") == "hero"), None)
        for i, s in enumerate(shot):
            others = [t for t in s["text_blocks"] if t["style"] not in ("big_word", "label", "emote")]
            later = any(t["style"] != "label" for x in shot[i + 1:] for t in x["text_blocks"])
            for t in s["text_blocks"]:
                if t["style"] == "big_word" and (others or later):
                    t.update(style="keyword", x=0.3 if hero and _screen_x(shot[0], hero) > 0.5 else 0.7, y=0.22,
                             anim="slam" if t.get("anim") == "slam_big" else t.get("anim"))
    plan.setdefault("meta", {})["chapter_kits"] = kits
    return plan


def variety(plan):
    """Numbers an editor would look at. Enforces strict anti-repetition across the whole video."""
    scenes = plan["scenes"]
    shots = [s for s in scenes if not s.get("cont")]
    heroes = [(s, L) for s in shots for L in s["layers"] if L.get("role") == "hero"]
    right = sum(1 for s, L in heroes if _screen_x(s, L) > 0.55)
    ent = Counter((L.get("enter") or {}).get("type") for s in scenes for L in s["layers"]
                  if L.get("role") in ("support", "mid") and (L.get("enter") or {}).get("type") not in (None, "cut"))
    mot = Counter(L.get("motion") for s in scenes for L in s["layers"] if L.get("role") == "support")
    tr = Counter(s.get("transition_in", "cut") for s in shots[1:])
    cams = Counter((s.get("camera") or {}).get("move") for s in shots)
    all_blocks = [t for s in scenes for t in s["text_blocks"] if t["style"] not in ("label", "emote")]
    styles = [t["style"] for t in all_blocks if t["style"] != "verse_card"]
    st_all = Counter(t["style"] for t in all_blocks)
    st = Counter(styles)
    top_share = (st.most_common(1)[0][1] / len(styles)) if styles else 0
    rep = 0  # same text device inside a window of 4
    for i in range(len(styles)):
        rep += styles[i] in styles[max(0, i - 3):i]
    SIMPLE_BASE = {"label", "emote", "caption_bar", "keyword", "stack", "number", "quiet",
                   "quote_badge", "verse_card", "bubble", "big_word", "date_stamp", "ui", "mascot", "stamp", "subscribe"}
    GRAMMAR = {"year_slam", "word_swap", "stamp", "branch", "equation", "evidence", "count_tiles", "word_study", "dict", "checklist", "numbered"}
    complex_counts = Counter(t["style"] for t in all_blocks if t["style"] not in SIMPLE_BASE and t["style"] not in GRAMMAR
                             and not t.get("callback"))  # grammar devices = the meaning vocabulary (device_brain.GRAMMAR_DEVICES)
    complex_repeats = {k: v for k, v in complex_counts.items() if v > 1}
    top_style, top_cnt = st_all.most_common(1)[0] if st_all else ("-", 0)
    r = {"hero_right_share": round(right / max(1, len(heroes)), 2),          # 0.35-0.65
         "entrance_kinds": len(ent), "entrances": dict(ent.most_common()),    # >= 6 kinds
         "motion_kinds": len(mot),                                            # >= 4
         "non_cut_transitions": round(1 - tr.get("cut", 0) / max(1, sum(tr.values())), 2),  # 0.25-0.5
         "camera_kinds": len(cams),                                           # >= 5
         "text_device_kinds": len(st_all), "top_text_share": round(top_share, 2),  # >= 15 kinds, top <= 0.12
         "top_style": f"{top_style}:{top_cnt}",
         "complex_repeats": complex_repeats,
         "text_repeats_in_4": rep}                                            # <= 10 % of text devices
    r["ok"] = (0.3 <= r["hero_right_share"] <= 0.7 and r["entrance_kinds"] >= 6 and r["motion_kinds"] >= 4
               and 0.25 <= r["non_cut_transitions"] <= 0.5 and r["camera_kinds"] >= 5 and r["text_device_kinds"] >= 15
               and r["top_text_share"] <= 0.15 and not complex_repeats and rep <= 0.1 * max(1, len(styles)))
    r["kits"] = (plan.get("meta") or {}).get("chapter_kits", {})
    return r


def text(r):
    mark = "PASS" if r["ok"] else "FAIL"
    creps = f", repeated complex: {r['complex_repeats']}" if r.get("complex_repeats") else ", complex repeats: 0"
    return (f"[{mark}] editor variety: hero on right {r['hero_right_share']:.0%} (30-70%), entrances {r['entrance_kinds']} kinds (>=6), "
            f"motions {r['motion_kinds']} (>=4), non-cut transitions {r['non_cut_transitions']:.0%} (25-50%), cameras {r['camera_kinds']} (>=5), "
            f"text devices {r['text_device_kinds']} kinds (>=15), top device {r['top_text_share']:.0%} ({r.get('top_style','')}), "
            f"repeats within 4: {r['text_repeats_in_4']}{creps}\n  chapter kits: " + ", ".join(f"{k}={v}" for k, v in r["kits"].items()))
