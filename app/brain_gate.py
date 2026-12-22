"""BRAIN GATE (B2, 2026-12-13): checks the AI's shot cards the way the channel's editor would. Run by app/brain_compile.py.

    python -X utf8 -I app/brain_gate.py projects/<slug>        (needs brain/3_shots.json and a compiled plan.json)

ERROR = fix the cards. Rules (docs/MAKE_A_VIDEO.md):
  idea per shot (not the sentence again) · ≥ 2 alive motions · a handover on every cut (or a reason) · a link when a shot
  holds 2+ things · a beat every ≤ 2.5 s, shots ≤ 11 s · story symbol 3–6× in changing states, anchors ≥ 2× ·
  no main device twice in a row · ≥ 3 device families per chapter · the hook: picture + text inside 0.5 s.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

SEC_PER_WORD = 60 / 175
MAX_BEAT_GAP, WARN_BEAT_GAP = 2.5, 2.0
MAX_SHOT_S = 11.0


def _words(t):
    return [w.strip(".,!?;:'\"").lower() for w in t.split() if w.strip(".,!?;:'\"")]


def _family(d):
    m = re.match(r"^(LK|[A-Z])\d", str(d))
    return m.group(1) if m else None


def _state(L):
    return "fill" if L.get("silhouette") else "tint" if L.get("tint") else "aura" if L.get("aura") else \
        "flip" if L.get("flip_to") else "ghost" if L.get("ghost") else "plain"


def run(proj: Path, plan=None, doc=None):
    plan = plan or json.loads((proj / "plan.json").read_text(encoding="utf-8"))
    doc = doc or json.loads((proj / "brain" / "3_shots.json").read_text(encoding="utf-8"))
    cards, video = doc["shots"], doc.get("video", {})
    E, W = [], []
    stats = {"shots": len(cards)}
    total_s = 0.0
    prev_main, fam_by_ch = None, {}
    prev_fam, fams_all, sfx_last = None, set(), {}
    for i, c in enumerate(cards):
        sid = f"shot {c['shot']}"
        sent = " ".join(c["sentences"])
        ws = _words(sent)
        dur = len(ws) * SEC_PER_WORD
        total_s += dur
        idea = (c.get("idea") or "").strip()
        if not idea:
            E.append(f"{sid}: no idea (write the editor's thought, M1)")
        elif len(set(_words(idea)) & set(ws)) / max(1, len(set(_words(idea)))) > 0.8:
            E.append(f"{sid}: the idea only repeats the sentence: say what the picture MEANS")
        if len(c.get("alive", [])) < 2:
            E.append(f"{sid}: {len(c.get('alive', []))} alive motions (need 2–3, T9)")
        ho = c.get("handover") or {}
        if i < len(cards) - 1 and not (ho.get("type") and (ho["type"] != "cut" or ho.get("reason"))):
            E.append(f"{sid}: no handover into the next shot (a T-device, or type cut + a reason)")
        things = [L for L in c.get("layers", []) if not str(L.get("asset", "")).startswith(("bg-", "fx-"))]
        if len(things) >= 2 and not c.get("links"):
            E.append(f"{sid}: {len(things)} things on screen but no link (LK)")
        if dur > MAX_SHOT_S:
            E.append(f"{sid}: about {dur:.1f} s long (max {MAX_SHOT_S:.0f} s): split it")
        # beats: every cut is a beat; each beat lands on its word
        pos = [0.0]
        for b in c.get("beats", []):
            w = str(b.get("at", "")).lower().strip(".,!?;:'\"")
            k = next((j for j, x in enumerate(ws) if x == w), next((j for j, x in enumerate(ws) if w and w in x), None))
            if k is None:
                E.append(f"{sid}: beat word '{b.get('at')}' is not in the shot's sentences")
                continue
            pos.append(k * SEC_PER_WORD)
        pos = sorted(pos) + [dur]
        gaps = [b - a for a, b in zip(pos, pos[1:])]
        worst = max(gaps) if gaps else dur
        if worst > MAX_BEAT_GAP:
            E.append(f"{sid}: {worst:.1f} s without a new beat (max {MAX_BEAT_GAP} s): add a beat (T10 entrance, a text word, a pose)")
        elif worst > WARN_BEAT_GAP:
            W.append(f"{sid}: {worst:.1f} s without a new beat")
        # skill bible-animations-editing (2026-12-13): beats must be DRAWN, no label-box rows, presenter acts, text early
        marks = set()
        for L in c.get("layers", []):
            for fld in ("enter", "exit", "state"):
                for spec in ([L.get(fld)] if isinstance(L.get(fld), str) else (L.get(fld) or [])):
                    if "@" in str(spec):
                        marks.add(str(spec).rsplit("@", 1)[1].lower())
            for k in L.get("keys") or []:
                marks.add(str(k.get("at", "")).lower())
        marks |= {str(t.get("at", "")).lower() for t in c.get("texts", [])}
        if marks & {"0", ""} or any(t.get("at", 0) in (0, "0") for t in c.get("texts", [])):
            marks.add(ws[0] if ws else "")  # word 0 = the first word of the shot
        marks |= {str(x).rsplit("@", 1)[1].lower() for x in c.get("sfx", []) if "@" in str(x)}
        for b in c.get("beats", []):
            if str(b.get("at", "")).lower().strip(".,!?;:'\"") not in marks:
                E.append(f"{sid}: beat '{b.get('at')}' is written but nothing is drawn on it (entrance, state, key, text or sound)")
        if sum(1 for t in c.get("texts", []) if t.get("style") == "label") >= 3:
            E.append(f"{sid}: a row of 3+ label boxes = banned slide look (skill §3); use a route / cards / separate shots")
        pres = [L for L in c.get("layers", []) if str(L.get("asset", "")).startswith("ch-presenter")]
        if pres and dur >= 3.0 and not any(L.get("pose_loop") for L in pres):
            E.append(f"{sid}: the presenter holds one pose for {dur:.1f} s: give him a pose_loop (skill R3, a pose every 0.5–1 s)")
        for t in c.get("texts", []):
            w = str(t.get("at", 0)).lower().strip(".,!?;:'\"")
            k = next((j for j, x in enumerate(ws) if x == w), None)
            if k is not None and (len(ws) - k) * SEC_PER_WORD < 1.2 and dur > 2.0:
                E.append(f"{sid}: text '{str(t.get('text', ''))[:18]}' lands {len(ws) - k} word(s) before the cut: too late (skill §5)")
        fam = c.get("family")
        if not fam:
            E.append(f"{sid}: no composition `family` (skill §3)")
        elif fam == prev_fam:
            E.append(f"{sid}: composition family '{fam}' twice in a row (skill §3)")
        prev_fam = fam
        fams_all.add(fam)
        lib_sfx = {f.stem for f in (proj.parent.parent / "library" / "sfx").glob("*.*")}
        for x in c.get("sfx", []):
            sid_x = str(x).split("@")[0]
            if lib_sfx and sid_x not in lib_sfx:
                E.append(f"{sid}: sound '{sid_x}' is not in library/sfx (it would be silent or cost credits): pick one from the library")
            pos_t = total_s - dur + (next((j for j, y in enumerate(ws) if y == str(x).rsplit("@", 1)[-1].lower()), 0) * SEC_PER_WORD)
            if sid_x in sfx_last and pos_t - sfx_last[sid_x] < 20:
                E.append(f"{sid}: sound '{sid_x}' again after {pos_t - sfx_last[sid_x]:.0f} s (skill §4: never within 20 s)")
            sfx_last[sid_x] = pos_t
        main = (c.get("devices") or [None])[0]
        if main and main == prev_main:
            E.append(f"{sid}: main device {main} twice in a row")
        prev_main = main
        fam_by_ch.setdefault(c.get("chapter", "c01"), set()).update(f for f in map(_family, c.get("devices", [])) if f)
    for ch, fams in fam_by_ch.items():
        n = sum(1 for c in cards if c.get("chapter", "c01") == ch)
        if len(fams) < 3:
            (E if n > 3 else W).append(f"chapter {ch}: {len(fams)} device families {sorted(fams)} (mix ≥ 3)")
    need_f = max(3, round(6 * total_s / 60))
    if len(fams_all - {None}) < need_f:
        E.append(f"only {len(fams_all - {None})} composition families (need ≥ {need_f}: 6 per minute, skill §3)")
    # story symbol + anchors (counted in the compiled plan: carried layers count once per shot)
    sym = (video.get("symbol") or {}).get("asset")
    minutes = total_s / 60
    stats["minutes_est"] = round(minutes, 2)

    def appearances(aid):
        out, seen, shot = [], set(), None
        for s in plan["scenes"]:
            shot = (s.get("brain") or {}).get("shot", shot)
            for L in s.get("layers", []):
                if L.get("asset") == aid and shot not in seen:
                    seen.add(shot)
                    out.append(_state(L))
        return out

    if sym:
        st = appearances(sym)
        stats["symbol"] = f"{sym}: {len(st)}× {st}"
        lo = 3 if minutes >= 0.8 else 2
        if not lo <= len(st) <= 6:
            E.append(f"story symbol {sym} appears {len(st)}× (need {lo}–6)")
        if len(st) > 1 and len(set(st)) < min(3, len(st)):
            E.append(f"story symbol {sym} does not change enough between returns: {st}")
    else:
        (E if minutes >= 0.8 else W).append("no story symbol (video.symbol, LK5)")
    for an in video.get("anchors", []):
        n = len(appearances(an.get("asset")))
        if n < 2:
            E.append(f"anchor {an.get('asset')} appears {n}× (need ≥ 2: it must come back)")
    # hook: picture + text inside 0.5 s (first 1–2 words)
    c0 = cards[0]
    first = _words(" ".join(c0["sentences"]))[:2]
    has_text = any(str(t.get("at", 0)).lower() in ("0", *first) for t in c0.get("texts", []))
    has_pic = any(not str(L.get("asset", "")).startswith("bg-") and str(L.get("enter", "cut")).split("@")[-1].lower() in ("cut", "0", *first)
                  for L in c0.get("layers", []))
    if not (has_text and has_pic):
        E.append("hook: shot 1 needs a picture AND a text on screen inside 0.5 s (first 1–2 words)")
    # colour worlds change between chapters
    worlds = [(c.get("chapter"), c.get("world")) for c in cards]
    ch_world = {}
    for ch, w in worlds:
        ch_world.setdefault(ch, w)
    seq = list(ch_world.values())
    if any(a == b for a, b in zip(seq, seq[1:])):
        W.append(f"two chapters in a row share a colour world: {seq} (M6)")
    stats["handovers"] = {}
    for c in cards[:-1]:
        t = str((c.get("handover") or {}).get("type", "cut")).split()[0]
        stats["handovers"][t] = stats["handovers"].get(t, 0) + 1
    return {"pass": not E, "errors": E, "warnings": W, "stats": stats}


def text(rep):
    lines = [f"BRAIN GATE: {'PASS' if rep['pass'] else 'FAIL'}  ({len(rep['errors'])} errors, {len(rep['warnings'])} warnings)",
             f"  {rep['stats']}"]
    lines += [f"  ✗ {e}" for e in rep["errors"]] + [f"  • {w}" for w in rep["warnings"]]
    return "\n".join(lines)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    r = run(Path(sys.argv[1]).resolve())
    print(text(r))
    sys.exit(0 if r["pass"] else 1)
