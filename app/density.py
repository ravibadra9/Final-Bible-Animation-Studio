"""Density gate (free): is the plan as full as the references — and better?  usage: python app/density.py <plan.json>

Targets come from data/visual_grammar.json ("targets"), measured on 1,182 reference sentences:
  cutouts on screen (middle of each sentence) ≥ 2.5 (3.0 in the first 3 min) · new cutouts ≥ 18 / min (22 first 3 min)
  2-4 cutouts added inside each held shot of ≥ 4 s · no sentence with an empty screen · SFX 30-35 / min · cuts ~8 / min
Timing: real word times from <project>/voice/words.json when the scene texts match, else 165 words per minute.
Cut-outs = characters + props (roles hero / support / mid / ambient); bg, fg, fx and texts do not count."""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VG = json.loads((ROOT / "data" / "visual_grammar.json").read_text(encoding="utf-8"))
T = VG["targets"]
ST = VG.get("short_targets", {})
CUT_ROLES = {"hero", "support", "mid", "ambient"}
FULL_CARD_STYLES = {
    "bars", "chart", "compare", "timeline", "rank_list", "size_compare", "roadmap",
    "big_word", "equation", "dict", "text_cage", "blur_list", "checklist", "choice",
    "hemisphere_split", "waterline_split", "horizon_arc", "presence_meter", "world_card",
    "evidence", "verse_card", "document", "hidden_lamp", "myth_bible", "golden_thread",
    "l71_hex_callback", "l74_mosaic_split", "l76_phase_loop", "l80_puppeteer_globe",
    "l81_setup_payoff", "l83_chiasm_board", "l89_dark_checklist", "l93_proof_waterfall_morph",
    "l94_threat_scale_echo", "l95_phone_tick_lineage", "l97_doc_clip_court_bench",
    "l99_comic_aura_switchback", "l100_virtue_badge_kw_outro", "l101_tricolor_prophetic_ribbons",
    "l102_selfref_debate_header", "l103_chapter_staircase", "l108_whiteboard_flight",
    "l111_parable_cross_parade", "l114_strike_shields_lightning", "l115_retention_distance_shorts",
    "l116_hebrew_virtue_halo", "l118_silhouette_threat_arrows", "l119_parallax_codex_tunnel",
    "l120_word_symbol_morph", "l121_temporal_mirror_wipe", "l122_scripture_pulse_ekg",
    "l123_celestial_astrolabe_dial", "l124_optical_verse_magnifier", "l125_prophecy_domino_chain",
    "l126_voice_harmonic_halo", "l127_blueprint_pop_temple", "l128_ink_wash_myth_dissolve",
}
WPM = 165
SFX_ENGINE_FACTOR = 1.9  # resolve.py adds cut / text-exit sounds: video #1 plan had 13.6 SFX/min, the render 25.9/min


def words_of(t):
    return re.findall(r"[A-Za-z0-9']+", t)


def word_index(at, words):
    if isinstance(at, int):
        return max(0, min(at, len(words) - 1))
    if isinstance(at, str):
        lw = [w.lower() for w in words]
        a = at.lower().strip(".,!?")
        if a in lw:
            return lw.index(a)
        for i, w in enumerate(lw):
            if a in w:
                return i
    return 0


def timing(plan, proj):
    sc = plan["scenes"]
    f = proj / "voice" / "words.json"
    if f.exists():
        try:
            w = json.loads(f.read_text(encoding="utf-8"))
            st, ln = w.get("scene_start", {}), w.get("scene_len", {})
            if all(s["id"] in st for s in sc):
                return [(float(st[s["id"]]), float(ln[s["id"]])) for s in sc], "voice"
        except Exception:  # noqa: BLE001
            pass
    out, t = [], 0.0
    for s in sc:
        d = len(words_of(s["text"])) * 60 / WPM + float(s.get("pause_after", 0)) + 0.25
        out.append((t, d))
        t += d
    return out, "estimate"


def run(path: Path):
    path = Path(path)
    plan = json.loads(path.read_text(encoding="utf-8"))
    sc = plan["scenes"]
    times, src = timing(plan, path.parent)
    rows, shots = [], []
    state, prev_assets = {}, set()
    for s, (t0, dur) in zip(sc, times):
        ws = words_of(s["text"]) or ["x"]
        if not s.get("cont") and not s.get("freeze_prev"):
            prev_assets = set(state)
            state = {}
        if s.get("freeze_prev"):
            state = {k: v for k, v in state.items()}  # frozen shot stays behind the presenter
        if not s.get("cont"):
            shots.append({"id": s["id"], "t0": t0, "dur": 0.0, "adds": 0, "new": 0})
        sh = shots[-1]
        sh["dur"] += dur
        new = 0
        mid_i = len(ws) / 2
        for L in s.get("layers", []):
            if L.get("role") not in CUT_ROLES:
                continue
            a = L["asset"]
            e = L.get("enter") or {}
            wi = word_index(e.get("at_word", 0), ws) if e.get("type", "cut") != "cut" else -1
            ex = L.get("exit")
            if a in state and ex:  # an earlier layer leaves on this word
                state[a]["exit"] = word_index(ex.get("at_word", 0), ws)
                continue
            if a in state:
                continue
            state[a] = {"enter_scene": s["id"], "wi": wi, "exit": None}
            if a in prev_assets and wi < 0:  # carried over from the shot before (same painting): not new
                continue
            new += 1
            if s.get("cont") or wi > 0:
                sh["adds"] += 1
        sh["new"] += new
        on_mid = 0
        for a, v in state.items():
            if v["enter_scene"] == s["id"] and v["wi"] > mid_i:
                continue
            if v["exit"] is not None and v.get("exit_scene", s["id"]) == s["id"] and v["exit"] <= mid_i:
                continue
            on_mid += 1
        for a, v in list(state.items()):
            if v["exit"] is not None:
                del state[a]
        has_full_card = any(tb.get("style") in FULL_CARD_STYLES or tb.get("brain") for tb in s.get("text_blocks", []))  # brain devices (L48-L128) fill the frame
        rows.append({"id": s["id"], "t0": t0, "dur": dur, "on": on_mid, "has_full": has_full_card, "new": new, "sfx": len(s.get("sfx", []))})
    total = sum(r["dur"] for r in rows) or 1
    mins = total / 60

    def block(rs):
        d = sum(r["dur"] for r in rs) or 1
        return {"minutes": round(d / 60, 2),
                # full-frame device moments (brain devices / cards) own the frame on purpose (zero overlap): averaged out
                "cutouts_on_screen": round(sum(r["on"] * r["dur"] for r in rs if not r.get("has_full"))
                                           / max(1e-6, sum(r["dur"] for r in rs if not r.get("has_full"))), 2),
                "new_cutouts_per_min": round(sum(r["new"] for r in rs) / (d / 60), 1),
                "sfx_per_min": round(SFX_ENGINE_FACTOR * sum(r["sfx"] for r in rs) / (d / 60), 1),
                "sentences_with_new_cutout_pct": round(100 * sum(1 for r in rs if r["new"]) / max(1, len(rs))),
                "empty_sentences": [r["id"] for r in rs if r["on"] == 0 and not r.get("has_full")]}

    first = [r for r in rows if r["t0"] < 180]
    held = [s for s in shots if s["dur"] >= 4]
    rep = {"timing": src, "minutes": round(mins, 2), "all": block(rows), "first_3_min": block(first) if first else {},
           "shots_per_min": round(len(shots) / mins, 1),
           "shots_per_min_first_3": round(len([s for s in shots if s["t0"] < 180]) / min(3, mins), 1),
           "held_shots": len(held), "held_shots_with_2_to_4_adds": sum(1 for s in held if 2 <= s["adds"] <= 4),
           "held_shots_with_0_adds": [s["id"] for s in held if s["adds"] == 0],
           "held_adds_histogram": dict(sorted(__import__("collections").Counter(min(s["adds"], 6) for s in held).items()))}
    a, f = rep["all"], rep["first_3_min"]
    is_short = bool(ST) and mins <= ST.get("max_minutes", 2.5)
    t_on = ST.get("cutouts_on_screen", T["cutouts_on_screen_mid_sentence"]["target"]) if is_short else T["cutouts_on_screen_mid_sentence"]["target"]
    t_on3 = ST.get("cutouts_on_screen_first_3_min", t_on) if is_short else T["cutouts_on_screen_mid_sentence"]["target_first_3_min"]
    t_new = ST.get("new_cutouts_per_min", T["new_cutouts_per_min"]["target"]) if is_short else T["new_cutouts_per_min"]["target"]
    t_new3 = ST.get("new_cutouts_per_min_first_3_min", T["new_cutouts_per_min"]["target_first_3_min"]) if is_short else T["new_cutouts_per_min"]["target_first_3_min"]
    sfx_max = ST.get("sfx_per_min_max", 40) if is_short else 40
    held_min_pct = T.get("held_shots_2_to_4_min_pct", 0.4)
    held_ok_cnt = sum(1 for s in held if 1 <= s["adds"] <= 3) if held_min_pct <= 0.5 else rep["held_shots_with_2_to_4_adds"]
    held_label = "held shots: ≥ %.0f %% get 1-3 meaningful cutouts" % (held_min_pct * 100) if held_min_pct <= 0.5 else "held shots: ≥ 70 % get 2-4 cut-outs added inside"
    non_b = [a for a in plan.get("assets", []) if not str(a.get("id", "")).startswith(("bg-builtin-", "fx-builtin-"))]
    new_pct = round(100 * sum(1 for a in non_b if not a.get("reused")) / max(1, len(non_b))) if non_b else 100
    min_new_pct = round(100 * T.get("min_new_asset_share", 0.35))
    checks = [
        ("cutouts on screen ≥ %.1f" % t_on, a["cutouts_on_screen"] >= t_on, a["cutouts_on_screen"]),
        ("first 3 min cutouts on screen ≥ %.1f" % t_on3, f.get("cutouts_on_screen", 0) >= t_on3, f.get("cutouts_on_screen")),
        ("new cutouts / min ≥ %d" % t_new, a["new_cutouts_per_min"] >= t_new, a["new_cutouts_per_min"]),
        ("first 3 min new cutouts / min ≥ %d" % t_new3, f.get("new_cutouts_per_min", 0) >= t_new3, f.get("new_cutouts_per_min")),
        ("no empty sentence", not a["empty_sentences"], len(a["empty_sentences"])),
        (held_label, held_ok_cnt >= held_min_pct * max(1, rep["held_shots"]), f"{held_ok_cnt}/{rep['held_shots']}"),
        ("SFX 30-%d / min (plan x %.1f engine sounds)" % (sfx_max, SFX_ENGINE_FACTOR), 30 <= a["sfx_per_min"] <= sfx_max, a["sfx_per_min"]),
        ("shots / min first 3 min ≥ 9", rep["shots_per_min_first_3"] >= 9, rep["shots_per_min_first_3"]),
        (f"bespoke new asset share ≥ {min_new_pct}%", new_pct >= min_new_pct or bool((plan.get("meta") or {}).get("all_reused_ok")), f"{new_pct}%"),
    ]
    rep["checks"] = [{"check": c, "pass": bool(ok), "value": v} for c, ok, v in checks]
    rep["pass"] = all(c["pass"] for c in rep["checks"])
    return rep


def text(rep):
    lines = [f"DENSITY GATE ({rep['timing']} timing, {rep['minutes']} min): {'PASS' if rep['pass'] else 'FAIL'}"]
    for c in rep["checks"]:
        lines.append(f"  {'✓' if c['pass'] else '✗'} {c['check']}: {c['value']}")
    if rep["all"]["empty_sentences"]:
        lines.append("  empty: " + ", ".join(rep["all"]["empty_sentences"][:15]))
    lines.append(f"  adds per held shot (count: shots): {rep['held_adds_histogram']}")
    if rep["held_shots_with_0_adds"]:
        lines.append("  held shots with nothing added: " + ", ".join(rep["held_shots_with_0_adds"][:15]))
    return "\n".join(lines)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    r = run(Path(sys.argv[1]))
    print(text(r))
    sys.exit(0 if r["pass"] else 1)
