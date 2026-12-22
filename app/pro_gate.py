"""PRO GATE (2026-12-10, owner rules) — a plan that fails here is not handed over.

    python -I app/pro_gate.py projects/<name>            (reads plan.json; exit code 1 = FAIL)

Owner rules (Hinglish brief 2026-12-10), each one a hard check:
  1. Overlap strictly no   — a brain device (L48-L128) owns its shot: "solo" = no hero/props/other text,
                             "hero" = one person, no props, no other text. (Pixel overlaps: app/layout.py after resolve.)
  2. Reuse with a reason   — a prop / background / cutout may come back in a LATER shot only with a written
                             `reuse_reason` in plan.assets (the director writes one only for real continuity).
  3. Max props             — enough NEW image prompts per minute, and most held shots carry ≥ 2 props.
  4. Best devices, no repeats — every L device once per video, no device twice in a row, complex devices capped,
                             wide variety; no engine sample text ever (all fields filled, topic devices on topic only).
"""
from __future__ import annotations

import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import device_brain as DB  # noqa: E402

WPM = 177
MIN_NEW_PER_MIN = 4.0      # new image prompts per minute of video
MIN_RICH_SHOT_SHARE = 0.5  # held shots (not device shots) with >= 2 props
MIN_KINDS = 10             # owner 2026-12-23 (was 25): enough variety; the master picture carries the video, not the number of devices
MIN_L_PER_MIN = 0.5        # brain devices per minute
MAX_PROP_REUSE = 0.60       # owner 2026-12-23 (was 0.12): things return on purpose, each with a written reuse_reason
MAX_GENERIC = 0.20
MAX_UNLINKED = 0.25         # owner 2026-12-13: objects in a shot must relate; at most 1 in 4 shots without a link          # owner 2026-12-10: under 20 % of sentences with a generic title
RECURRING = {"date_stamp", "mascot", "stamp"}  # brand devices meant to come back (same list as editor_pass SIMPLE_BASE)      # share of prop appearances that are reuses (each with a reason)


def minutes_of(plan):
    w = sum(len(s.get("text", "").split()) for s in plan["scenes"])
    return max(0.5, w / WPM)


def run(plan):
    out = []  # (level, rule, msg)
    E = lambda r, m: out.append(("error", r, m))  # noqa: E731
    W = lambda r, m: out.append(("warn", r, m))  # noqa: E731
    sc = plan["scenes"]
    mins = minutes_of(plan)
    assets = {a["id"]: a for a in plan.get("assets", [])}

    # ---------------------------------------------------------------- 0. AI meaning pass (owner 2026-12-10)
    mp = (plan.get("meta") or {}).get("meaning_pass") or {}
    if not mp or not mp.get("entries"):
        E("meaning", "no AI meaning pass: write projects/<slug>/meaning.json (docs/MEANING_PASS.md), then compile again")
    else:
        if mp["entries"] < mp.get("sentences", 0):
            E("meaning", f"meaning.json covers {mp['entries']}/{mp['sentences']} sentences: " + "; ".join(mp.get("problems", [])[:4]))
        for s in sc:  # nothing the meaning pass said NOT to show may appear (a clay cup for 'this cup' = suffering)
            av = [a.lower() for a in (s.get("meaning") or {}).get("avoid", []) if a]
            if not av:
                continue
            shown = [str(L.get("asset", "")) for L in s.get("layers", []) if L.get("role") not in ("bg", "fx")] + \
                    [str(t.get("text") or "") + " " + " ".join(map(str, t.get("items") or [])) for t in s.get("text_blocks", [])
                     if t["style"] not in ("verse_card", "l72_halo_pill", "l78_speech_verse", "l124_optical_verse_magnifier", "quote_badge", "bubble")]
            for a in av:
                rx = re.compile(r"(?<![a-z])" + re.escape(a.replace(" ", "-")) + r"(?![a-z])|(?<![a-z])" + re.escape(a) + r"(?![a-z])", re.I)
                hit = next((x for x in shown if rx.search(x)), None)
                if hit:
                    E("meaning", f"{s['id']}: shows '{a}' ({hit[:30]}) but the meaning pass says not to — {s['meaning'].get('fig', '')}")
    # ---------------------------------------------------------------- 4. devices
    mains, kinds, Lused = [], Counter(), Counter()
    for s in sc:
        tbs = s.get("text_blocks", [])
        for tb in tbs:
            kinds[tb["style"]] += 1
            if tb["style"] in DB.REGISTRY:
                Lused[tb["style"]] += 1
                for e in DB.check_block(tb, s.get("text", "")):
                    E("sample_text", f"{s['id']}: {e}")
        m = next((t["style"] for t in tbs if t["style"] not in ("label", "emote")), None)
        mains.append((s["id"], m))
    for st, n in Lused.items():
        if n > 1 and not DB.REGISTRY[st].get("callback"):
            E("repeat", f"{st} ({DB.REGISTRY[st]['L']}) used {n}x — every brain device once per video")
    for (a, m1), (b, m2) in zip(mains, mains[1:]):
        if m1 and m1 == m2:
            E("repeat", f"{a}->{b}: '{m1}' twice in a row")
    cap = 1  # owner 2026-12-10: a complex device once per video
    for st, n in kinds.items():
        if st not in DB.BASIC and st not in RECURRING and st not in DB.REGISTRY and st not in DB.GRAMMAR_DEVICES and n > cap:
            E("repeat", f"'{st}' used {n}x (cap {cap} for {mins:.1f} min)")
    for i, (sid, m) in enumerate(mains):  # grammar devices come back, but never within 4 main devices
        if m in DB.GRAMMAR_DEVICES and m not in DB.BASIC:
            prev = [x for _, x in mains[max(0, i - DB.GRAMMAR_GAP):i] if x]
            if m in prev:
                E("repeat", f"{sid}: '{m}' again within {DB.GRAMMAR_GAP} devices")
    # meaning coverage: every sentence shows its meaning (owner 2026-12-10)
    share, rows = DB.coverage(plan)
    if share > MAX_GENERIC:
        E("meaning", f"{share:.0%} of sentences get a generic title (max {MAX_GENERIC:.0%}): " +
          ", ".join(f"{r[0]}" for r in rows if r[2] == "generic")[:160])
    empty = [r[0] for r in rows if r[2] == "nothing"]
    if empty:
        W("meaning", f"sentences with nothing new on screen: {', '.join(empty[:10])}")
    # every device must be measurable by the overlap checker (else an overlap could slip through)
    import layout as LY
    for s in sc:
        for tb in s.get("text_blocks", []):
            st = tb["style"]
            if st in DB.REGISTRY or st in LY.FULLFRAME or st in LY.CARDS or st in ("label", "emote", "caption_bar", "ui", "hidden_lamp", "pov"):
                continue
            try:
                box = LY.text_box(dict({"x": 0.5, "y": 0.5, "text": ""}, **tb))
            except Exception:  # noqa: BLE001
                box = None
            if box is None:
                E("overlap", f"{s['id']}: '{st}' has no size box in app/layout.py text_box — overlaps would not be caught")
    main_kinds = {m for _, m in mains if m}
    need_kinds = max(8, round(MIN_KINDS * min(1.0, mins / 8)))
    if len(main_kinds) < need_kinds:
        E("variety", f"only {len(main_kinds)} different main devices (need ≥ {need_kinds})")
    if sum(Lused.values()) < MIN_L_PER_MIN * mins:
        W("variety", f"{sum(Lused.values())} brain devices for {mins:.1f} min (target ≥ {MIN_L_PER_MIN * mins:.0f}): script gives few lists / contrasts / verses with refs")

    # ---------------------------------------------------------------- 1. overlap (device owns its shot)
    for s in sc:
        br = [t for t in s.get("text_blocks", []) if t["style"] in DB.REGISTRY]
        if not br:
            continue
        stage = DB.REGISTRY[br[0]["style"]].get("stage")
        others = [t["style"] for t in s["text_blocks"] if t is not br[0]]
        if others:
            E("overlap", f"{s['id']}: {br[0]['style']} shares the screen with text {others}")
        figs = [L for L in s.get("layers", []) if L.get("role") not in ("bg", "fx")]
        if s.get("cont"):
            E("overlap", f"{s['id']}: {br[0]['style']} inside a held shot (earlier props stay on screen)")
        if stage == "solo" and figs:
            E("overlap", f"{s['id']}: solo device {br[0]['style']} with cutouts {[L['asset'] for L in figs]}")
        if stage == "hero" and (len(figs) > 1 or any(L.get("role") != "hero" for L in figs)):
            E("overlap", f"{s['id']}: hero device {br[0]['style']} allows one person only, has {[L['asset'] for L in figs]}")

    # ---------------------------------------------------------------- 2. reuse
    bg_now, runs, last_run = None, defaultdict(list), {}
    run_id = 0
    for i, s in enumerate(sc):
        bg = next((L["asset"] for L in s.get("layers", []) if L.get("role") == "bg"), None)
        if not s.get("cont") and bg and bg != bg_now:
            run_id += 1  # a new set / painting = a new block; things seen again after this are reuses
            bg_now = bg
        elif not s.get("cont") and not bg and not s.get("freeze_prev"):
            run_id += 1
        for L in s.get("layers", []):
            a = L.get("asset", "")
            if L.get("role") == "fg" or a.startswith(("bg-builtin-", "fx-builtin-")):
                continue
            if L.get("role") == "bg":
                key = ("bg", a)
            else:
                key = ("fig", a)
            if last_run.get(key) != run_id:
                runs[key].append((run_id, s["id"]))
                last_run[key] = run_id
    prop_app = prop_reuse = 0
    for (kind, a), rs in runs.items():
        meta = assets.get(a, {})
        ak = meta.get("kind") or ("bg" if kind == "bg" else a[:2])
        if ak == "pr" and meta.get("anchor"):  # LK5/LK6 story props return on purpose, each time changed (app/linker.py)
            if len(rs) > 8:
                W("reuse", f"story prop {a} in {len(rs)} blocks — too often, it stops meaning something")
            continue
        if ak == "pr":
            prop_app += len(rs)
            prop_reuse += len(rs) - 1
        if len(rs) < 2:
            continue
        where = ", ".join(x for _, x in rs[:6])
        if a.startswith("ch-presenter"):
            if len(rs) > max(4, mins / 2):
                W("reuse", f"presenter pose {a} in {len(rs)} blocks — add more presenter poses")
            continue
        if ak == "ch":
            if len(rs) > 3:
                W("reuse", f"character image {a} in {len(rs)} blocks ({where}) — same person, give a new pose prompt")
            continue
        if not meta.get("reuse_reason"):
            E("reuse", f"{a} comes back in {len(rs)} blocks ({where}) with no reuse_reason — write why it returns (what is different now), or make a new image")
    if prop_app and prop_reuse / prop_app > MAX_PROP_REUSE:
        E("reuse", f"{prop_reuse}/{prop_app} prop appearances are reuses ({prop_reuse / prop_app:.0%} > {MAX_PROP_REUSE:.0%})")

    # ---------------------------------------------------------------- 3. props
    new = [a for a in plan.get("assets", []) if (not a.get("reused") or a.get("bespoke")) and not a["id"].startswith(("bg-builtin", "fx-builtin"))]
    if len(new) / mins < MIN_NEW_PER_MIN:
        E("props", f"{len(new)} new image prompts for {mins:.1f} min = {len(new) / mins:.1f}/min (need ≥ {MIN_NEW_PER_MIN})")
    shots, cur = [], None
    for s in sc:
        if not s.get("cont"):
            cur = {"id": s["id"], "props": 0, "device": False}
            shots.append(cur)
        cur["props"] += sum(1 for L in s.get("layers", []) if not L.get("exit") and (L.get("role") in ("support", "mid")
                            or (L.get("role") == "hero" and str(L.get("asset", "")).startswith("pr-"))))  # big picture hero = a meaning image
        cur["device"] |= any(t["style"] in DB.REGISTRY for t in s.get("text_blocks", []))
    held = [x for x in shots if not x["device"]]
    rich = [x for x in held if x["props"] >= 2]
    if held and len(rich) / len(held) < MIN_RICH_SHOT_SHARE:
        E("props", f"{len(rich)}/{len(held)} shots carry ≥ 2 props ({len(rich) / len(held):.0%} < {MIN_RICH_SHOT_SHARE:.0%})")
    empty = [x["id"] for x in held if x["props"] == 0]

    # ---------------------------------------------------------------- 5. links (owner 2026-12-13, Ref 11 LK1-LK10)
    import linker
    lk = linker.stats(plan, DB.REGISTRY)
    if lk["need"] and len(lk["unlinked"]) / lk["need"] > MAX_UNLINKED:
        E("links", f"{len(lk['unlinked'])}/{lk['need']} shots with 2+ things have no relation (look / hold / carry / arrow / set): "
          f"{', '.join(lk['unlinked'][:8])}")
    if mins >= 1.5 and not lk["story"]:
        W("links", "no story metaphor or anchor prop returns in this video (LK5/LK6)")
    stats = {"minutes": round(mins, 1), "links": lk["kinds"], "story_props": lk["story"], "scenes": len(sc), "shots": len(shots), "new_prompts": len(new),
             "new_per_min": round(len(new) / mins, 1), "brain_devices": sorted(f"{DB.REGISTRY[k]['L']} {k}" for k in Lused),
             "main_device_kinds": len(main_kinds), "rich_shots": f"{len(rich)}/{len(held)}", "shots_without_props": empty[:12],
             "prop_reuse": f"{prop_reuse}/{prop_app}", "generic_titles": f"{share:.0%}",
             "meaning": dict(Counter(r[2] for r in rows))}
    return out, stats


def text(out, stats):
    errs = [o for o in out if o[0] == "error"]
    lines = [f"PRO GATE: {'PASS' if not errs else 'FAIL'}  ({len(errs)} errors, {len(out) - len(errs)} warnings)"]
    for k, v in stats.items():
        lines.append(f"  {k}: {v}")
    for lvl, rule, msg in out[:60]:
        lines.append(f"  {'✗' if lvl == 'error' else '!'} [{rule}] {msg}")
    if len(out) > 60:
        lines.append(f"  … {len(out) - 60} more")
    return "\n".join(lines)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = Path(sys.argv[1])
    plan = json.loads(((p / "plan.json") if p.is_dir() else p).read_text(encoding="utf-8"))
    out, stats = run(plan)
    print(text(out, stats))
    sys.exit(1 if any(o[0] == "error" for o in out) else 0)


if __name__ == "__main__":
    main()
