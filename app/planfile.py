"""Read and check plan.json (format: docs/PLAN_FORMAT.md). Free, local, no API calls."""
import json, re
from collections import Counter
from pathlib import Path

ASSET_RE = re.compile(r"^(bg|ch|pr|fx|card)-[a-z0-9]+(-[a-z0-9]+)*-\d{2}$")
WORLDS = {"EDEN", "EXILE", "PAPER", "DESERT", "CURSE", "COSMOS", "GLORY"}
SHOTS = {"wide", "medium", "close", "card"}
ENTERS = {"cut", "rise", "slide_l", "slide_r", "slide_up", "pop", "drop", "fade", "draw", "grow", "ghost", "peek"}
TEXT_STYLES = {"keyword", "stack", "label", "verse_card", "bubble", "big_word", "number", "chapter_title", "note", "dict", "tiles", "emote", "stops", "checklist", "numbered", "counter", "roadmap", "caption_bar", "acronym", "evidence", "sticky", "ruler", "orbit", "branch", "equation", "quote_badge", "bars", "pause", "measure", "progress", "bible_map", "distance", "pyramid", "chapter_card", "word_study", "count_tiles", "date_stamp", "map_inset", "clock", "morph", "choice", "mascot", "recap", "golden_thread", "myth_bible", "compare", "artifact", "guess", "pov", "hidden_lamp", "size_compare", "icon_bar", "cross_section", "year_slam", "film_strip", "rank_list", "map_title", "crowd", "timeline", "scribble", "stamp", "sticker", "split", "document", "particles", "word_swap", "acronym_geo", "typewriter", "reasons", "chart", "title_card", "badge", "flag_char", "ui", "fx", "science", "depth", "curved_text", "checklist_geo", "signpost", "world_card", "explosion", "page_curl", "shelf", "shape", "subscribe", "quiet",
               "hemisphere_split", "horizon_arc", "waterline_split", "presence_meter", "blur_list", "rail_timeline", "aging_tally", "rec_evidence", "hex_trio", "rainbow_arch", "text_cage",
               "l71_hex_callback", "l72_halo_pill", "l73_you_hat_stack", "l74_mosaic_split", "l75_halo_wreath", "l76_phase_loop", "l77_slice_triptych", "l78_speech_verse", "l79_neon_pyramid", "l80_puppeteer_globe",
               "l81_setup_payoff", "l82_serpentine_road", "l83_chiasm_board", "l84_spotlight_numeral", "l85_chamfer_ticker", "l86_tri_arch_portal", "l87_scholar_gallery", "l88_orbital_core", "l89_dark_checklist", "l90_venn_montage",
               "l91_sunburst_stack", "l92_green_inventory_scan", "l93_proof_waterfall_morph", "l94_threat_scale_echo", "l95_phone_tick_lineage", "l96_ophanim_mono_coat", "l97_doc_clip_court_bench", "l98_dark_icon_tempt_grid", "l99_comic_aura_switchback", "l100_virtue_badge_kw_outro",
               "l101_tricolor_prophetic_ribbons", "l102_selfref_debate_header", "l103_chapter_staircase", "l104_giant_finger_miracles", "l105_handshake_angel_flank", "l106_dim_word_swarm", "l107_map_walk_citation", "l108_whiteboard_flight", "l109_rose_mono_spirit_trio", "l110_watch_quad_braid",
               "l111_parable_cross_parade", "l112_center_duel_pedestals", "l113_spotlight_freq_duel", "l114_strike_shields_lightning", "l115_retention_distance_shorts", "l116_hebrew_virtue_halo", "l117_hyssop_hue_strobe", "l118_silhouette_threat_arrows",
               "l119_parallax_codex_tunnel", "l120_word_symbol_morph", "l121_temporal_mirror_wipe", "l122_scripture_pulse_ekg", "l123_celestial_astrolabe_dial", "l124_optical_verse_magnifier", "l125_prophecy_domino_chain", "l126_voice_harmonic_halo", "l127_blueprint_pop_temple", "l128_ink_wash_myth_dissolve"}
BRAIN_COMPLEX_DEVICES = {s for s in TEXT_STYLES if s.startswith(("l7", "l8", "l9", "l10", "l11", "l12"))}
# Device variety (2026-12-04, tightened 2026-12-10 for strict anti-repetition across L71-L128):
SIGNATURE = ("date_stamp", "map_inset", "clock", "morph", "choice", "mascot", "recap",
             "golden_thread", "myth_bible", "compare", "artifact", "guess", "pov", "hidden_lamp")
STUDIO_ORIGINALS = ("l119_parallax_codex_tunnel", "l120_word_symbol_morph", "l121_temporal_mirror_wipe", "l122_scripture_pulse_ekg",
                    "l123_celestial_astrolabe_dial", "l124_optical_verse_magnifier", "l125_prophecy_domino_chain",
                    "l126_voice_harmonic_halo", "l127_blueprint_pop_temple", "l128_ink_wash_myth_dissolve")  # L119-L128 = our signature too
KEYWORD_MAX = 0.25        # keyword titles: at most this share of all texts
SAME_RUN_MAX = 1          # never repeat the same visual device consecutively without label/callback
CHAPTER_KINDS_MIN = 5     # different devices per chapter (chapters with 8+ texts)
SIGNATURE_MIN = 6         # different signature devices per video (plans with 40+ texts)
BUILTIN = ("bg-builtin-grid", "bg-builtin-bible_page", "bg-builtin-desk", "bg-builtin-night", "bg-builtin-glory", "bg-builtin-speedlines", "bg-builtin-library")


def words_of(text):
    return re.findall(r"[A-Za-z0-9']+", text)


def anchor_ok(at, words):
    if isinstance(at, int):
        return 0 <= at < max(1, len(words))
    if isinstance(at, str):
        return at.lower().strip(".,!?") in [w.lower() for w in words] or any(at.lower() in w.lower() for w in words)
    return False


def check(path: Path):
    errors, warnings = [], []
    try:
        plan = json.loads(Path(path).read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        return {"errors": [f"plan.json cannot be read: {e}"], "warnings": [], "stats": {}}
    assets = {a.get("id"): a for a in plan.get("assets", [])}
    cast = plan.get("cast", {})
    scenes = plan.get("scenes", [])
    for aid, a in assets.items():
        if not aid or not ASSET_RE.match(aid):
            errors.append(f"asset id '{aid}' does not follow the naming rule (e.g. pr-apple-01)")
        if a.get("kind") in ("ch", "pr") and not a.get("cutout", False):
            warnings.append(f"{aid}: characters/props should be cutouts on green")
    seen = set()
    for s in scenes:
        sid = s.get("id", "?")
        if sid in seen:
            errors.append(f"{sid}: duplicate scene id")
        seen.add(sid)
        raw_text = s.get("text", "")
        if re.search(r"</?(?:speak|break|prosody|emphasis|say-as|sub|phoneme|audio)\b[^>]*>", raw_text, re.I):
            errors.append(f"{sid}: SSML/<break> tags are forbidden — use punctuation for breaths and [[PAUSE]] cues instead")
        w = words_of(raw_text)
        if not w:
            errors.append(f"{sid}: no spoken text")
        if s.get("speaker") not in cast:
            errors.append(f"{sid}: speaker '{s.get('speaker')}' is not in cast")
        if s.get("world") not in WORLDS:
            warnings.append(f"{sid}: unknown world '{s.get('world')}'")
        if s.get("shot") not in SHOTS:
            warnings.append(f"{sid}: unknown shot '{s.get('shot')}'")
        for i, L in enumerate(s.get("layers", [])):
            if L.get("asset") not in assets and L.get("asset") not in BUILTIN and not str(L.get("asset")).startswith("fx-builtin-"):
                errors.append(f"{sid} layer {i}: asset '{L.get('asset')}' is not in the assets list")
            e = L.get("enter")
            if e:
                if e.get("type") not in ENTERS:
                    warnings.append(f"{sid} layer {i}: unknown entrance '{e.get('type')}'")
                if "at_word" in e and not anchor_ok(e["at_word"], w):
                    errors.append(f"{sid} layer {i}: entrance word '{e['at_word']}' is not in the line")
        for i, tb in enumerate(s.get("text_blocks", [])):
            if tb.get("style") not in TEXT_STYLES:
                warnings.append(f"{sid} text {i}: unknown style '{tb.get('style')}'")
            if "at_word" in tb and not anchor_ok(tb["at_word"], w):
                errors.append(f"{sid} text {i}: word '{tb['at_word']}' is not in the line")
            for aid in tb.get("pics", []):
                if aid not in assets:
                    errors.append(f"{sid} text {i}: picture '{aid}' is not in the assets list")
            if tb.get("say") and not (Path(path).parent / tb["say"]).exists():
                warnings.append(f"{sid} text {i}: pronunciation clip '{tb['say']}' not made yet (app/say_word.py, paid)")
        for x in s.get("sfx", []):
            if "at_word" in x and not anchor_ok(x["at_word"], w):
                errors.append(f"{sid} sfx: word '{x['at_word']}' is not in the line")
        mp = s.get("map")
        if isinstance(mp, dict):
            for kind_m in ("highlights", "routes", "pins", "brackets"):
                for item_m in mp.get(kind_m, []):
                    if "at_word" in item_m and not anchor_ok(item_m["at_word"], w):
                        errors.append(f"{sid} map.{kind_m}: word '{item_m['at_word']}' is not in the line")
                    if item_m.get("asset") and item_m["asset"] not in assets:
                        errors.append(f"{sid} map.{kind_m}: asset '{item_m['asset']}' is not in the assets list")
    # device variety (errors) ---------------------------------------------------------------------------------
    is_geo = (plan.get("meta", {}).get("format") == "geoglobe")
    blocks = [(s.get("id", "?"), s.get("chapter"), tb.get("style", "keyword")) for s in scenes for tb in s.get("text_blocks", [])]
    if blocks and not is_geo:
        n_kw = sum(1 for _, _, st in blocks if st == "keyword")
        if len(blocks) >= 12 and n_kw > KEYWORD_MAX * len(blocks):
            errors.append(f"variety: {n_kw} of {len(blocks)} texts are plain `keyword` titles (max {int(KEYWORD_MAX * len(blocks))}); "
                          f"swap some for other devices")
        run, prev, prev_sid = 0, None, None
        for sid, _, st in blocks:
            if st == prev and sid == prev_sid:  # several blocks of one device in the same scene (a stack) count once
                continue
            run = run + 1 if st == prev else 1
            prev, prev_sid = st, sid
            if st != "label" and run == SAME_RUN_MAX + 1:
                errors.append(f"variety: {sid}: `{st}` used {run} times in a row (max {SAME_RUN_MAX})")
        # Anti-repeat check for complex L71-L128 templates (rare callback=True exception only)
        seen_complex = {}
        for s in scenes:
            sid_c = s.get("id", "?")
            for tb in s.get("text_blocks", []):
                stc = tb.get("style", "")
                if stc in BRAIN_COMPLEX_DEVICES and not tb.get("callback") and s.get("intent") != "callback":
                    if stc in seen_complex:
                        errors.append(f"anti-repeat: {sid_c} repeats complex device `{stc}` already used in {seen_complex[stc]} (mark callback:true only for rare intentional bookends)")
                    else:
                        seen_complex[stc] = sid_c
        by_ch = {}
        for _, ch, st in blocks:
            by_ch.setdefault(ch, []).append(st)
        for ch, sts in by_ch.items():
            if ch is not None and len(sts) >= 8 and len(set(sts)) < CHAPTER_KINDS_MIN:
                errors.append(f"variety: chapter {ch} uses only {len(set(sts))} kinds of device ({', '.join(sorted(set(sts)))}); "
                              f"use at least {CHAPTER_KINDS_MIN}")
        used = {st for _, _, st in blocks}
        sig = [x for x in SIGNATURE + STUDIO_ORIGINALS if x in used]
        if len(blocks) >= 40 and len(sig) < SIGNATURE_MIN:
            errors.append(f"variety: only {len(sig)} signature devices used ({', '.join(sig) or 'none'}); use at least {SIGNATURE_MIN}")
        miss = [x for x in SIGNATURE if x not in used]
        if not any(str(L.get("asset", "")) == "fx-builtin-dawn" for s in scenes for L in s.get("layers", [])):
            miss.append("fx-builtin-dawn (storm → dawn)")
        if not any(tb.get("style") == "morph" and tb.get("say") for s in scenes for tb in s.get("text_blocks", [])):
            miss.append("morph `say` (pronunciation)")
        n_words = sum(len(words_of(s.get("text", ""))) for s in scenes)
        if miss and n_words >= 1650:  # only a hint for long videos; short ones must NOT cram every device (2026-12-05)
            warnings.append("signature devices not used yet: " + ", ".join(miss))
    # anti-repeat (warnings only)
    vts = [s.get("visual_type") for s in scenes]
    for k in range(1, len(vts)):
        if vts[k] and vts[k] == vts[k - 1] and scenes[k].get("intent") != "callback":
            warnings.append(f"{scenes[k].get('id')}: same visual type as the scene before ({vts[k]})")
    cnt = Counter(v for v in vts if v)
    for v, c in cnt.items():
        if len(scenes) >= 10 and c > int(0.22 * len(scenes)):
            warnings.append(f"{v} is used in {c} of {len(scenes)} scenes (cap {int(0.22 * len(scenes))})")
    if not is_geo:
        originality(plan, Path(path), errors, warnings)
    words = sum(len(words_of(s.get("text", ""))) for s in scenes)
    stats = {"scenes": len(scenes), "assets": len(assets), "words": words,
             "chapters": len(plan.get("chapters", [])), "music_segments": len(plan.get("music_segments", [])),
             "kinds": dict(Counter(a.get("kind") for a in assets.values())),
             "speakers": dict(Counter(s.get("speaker") for s in scenes)),
             "doubt": plan.get("qc", {}).get("doubt_scenes", [])}
    return {"errors": errors, "warnings": warnings, "stats": stats, "title": plan.get("meta", {}).get("title", "")}


def report_text(rep):
    s = rep.get("stats", {})
    lines = [f"Title: {rep.get('title', '')}",
             f"Scenes: {s.get('scenes')}   Words: {s.get('words')}   Chapters: {s.get('chapters')}   "
             f"Music segments: {s.get('music_segments')}",
             f"Assets: {s.get('assets')}  {s.get('kinds')}",
             f"Speakers: {s.get('speakers')}",
             f"Scenes the planner is unsure about: {', '.join(s.get('doubt', [])) or '-'}", ""]
    if rep["errors"]:
        lines += ["PROBLEMS (must fix):"] + [f"  ✗ {e}" for e in rep["errors"]] + [""]
    if rep["warnings"]:
        lines += ["Notes:"] + [f"  • {w}" for w in rep["warnings"][:60]]
    if not rep["errors"] and not rep["warnings"]:
        lines.append("Everything checks out.")
    return "\n".join(lines)




# ---------------------------------------------------------------------------------------------------------------------
# Originality + taste (2026-12-05, owner: "every video starts the same, and this one is bad"). An agent's 1-minute video
# opened with the same keyhole iris every plan was told to use, copied v3's device order (question -> "Good question!"
# mascot -> myth card -> map -> clock -> POV -> golden thread -> morph -> choice -> recap), crammed 12 signature devices
# into 64 s, used push_in for all 17 scenes, put clouds on the ground and ended on a recap card that was cut off.
OPEN_TYPES = ("cold_open", "question_slam", "number_hook", "myth_hook", "pov_drop", "quote_open", "object_reveal", "keyhole")
CARD_STYLES = {"golden_thread", "myth_bible", "compare", "artifact", "guess", "choice", "recap", "map_inset", "clock", "pov"}
CAMERA_SHARE_MAX = 0.5   # one camera move for at most half of the scenes
SIG_PER_MIN = 2.5        # signature devices per minute, at most (min 3)


def _shots(scenes):
    shots, cur = [], None
    for s in scenes:
        if cur is None or not s.get("cont"):
            cur = []
            shots.append(cur)
        cur.append(s)
    return shots


def _opening(plan):
    s0 = (plan.get("scenes") or [{}])[0]
    t0 = (s0.get("text_blocks") or [{}])[0]
    return (plan.get("meta", {}).get("opening") or "", s0.get("transition_in", "cut"), s0.get("mask") or "", t0.get("style", ""))


def _seq(plan):
    out = []
    for s in plan.get("scenes", []):
        for t in s.get("text_blocks", []):
            st = t.get("style")
            if st not in ("label",) and (not out or out[-1] != st):
                out.append(st)
    return out


# same list as director.SKIP_PROJECTS, plus showcases: practice projects, not published videos
SKIP_OTHERS = re.compile(r"demo|test|reel|showcase|^ref\d|^sig-|^look-|^motion-|^free-voice|^geo|^device", re.I)


def _others(path):
    root = path.resolve().parent.parent
    me = path.resolve().parent.name
    for p in sorted(root.glob("*/plan.json")):
        if p.parent.name == me or SKIP_OTHERS.search(p.parent.name):
            continue  # owner 2026-12-13: old test / demo / showcase projects do not use up openings or lines
        try:
            yield p.parent.name, json.loads(p.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001
            continue


def originality(plan, path, errors, warnings):
    import difflib
    scenes = plan.get("scenes", [])
    if not scenes:
        return
    s0 = scenes[0]
    # opening -------------------------------------------------------------------------------------------------
    op = plan.get("meta", {}).get("opening")
    if op not in OPEN_TYPES:
        errors.append(f"opening: set meta.opening to one of {', '.join(OPEN_TYPES)} (planner_rules 'Opening menu')")
    if s0.get("mask") == "circle":
        errors.append("opening: keyhole circle (`mask: circle`) on scene 1 keeps most of the frame black — pick another opening")
    if not any(isinstance(t.get("at_word", 0), int) and t.get("at_word", 0) <= 1 for t in s0.get("text_blocks", [])):
        errors.append("opening: scene 1 needs a text on its first word (image + text within 0.5 s)")
    mine, myseq = _opening(plan), _seq(plan)
    mytexts = {re.sub(r"[^a-z ]", "", (t.get("text") or "").lower()).strip() for s in scenes for t in s.get("text_blocks", [])
               if t.get("style") in ("mascot", "bubble", "keyword", "big_word", "caption_bar") and len(t.get("text") or "") > 3}
    title = (plan.get("meta", {}).get("title") or "").strip().lower()
    for name, other in _others(path):
        if title and (other.get("meta", {}).get("title") or "").strip().lower() == title:
            continue  # a re-edit of the same video (v2 / v3) is not a copy
        oo = _opening(other)
        if mine[0] and mine[0] == oo[0]:
            errors.append(f"opening: same opening type '{mine[0]}' as projects/{name} — every video must open differently")
        elif not mine[0] and mine[1:] == oo[1:]:
            errors.append(f"opening: same opening as projects/{name} ({mine[1]} + {mine[3]}) — every video must open differently")
        r = difflib.SequenceMatcher(None, myseq, _seq(other)).ratio()
        if len(myseq) >= 8 and r >= 0.6:
            errors.append(f"originality: devices come in nearly the same order as projects/{name} ({r:.0%} alike) — "
                          f"build this video's own structure, don't copy another plan")
        same = mytexts & {re.sub(r"[^a-z ]", "", (t.get("text") or "").lower()).strip() for s in other.get("scenes", [])
                          for t in s.get("text_blocks", [])}
        same = sorted(x for x in same if x)
        if same:
            warnings.append(f"originality: same on-screen lines as projects/{name}: " + ", ".join(f"'{x}'" for x in same[:5]))
    # camera ---------------------------------------------------------------------------------------------------
    moves = Counter((s.get("camera") or {}).get("move", "push_in") for s in _shots(scenes) for s in s[:1])
    if len(_shots(scenes)) >= 6 and moves:
        mv, c = moves.most_common(1)[0]
        if c > CAMERA_SHARE_MAX * sum(moves.values()):
            errors.append(f"camera: `{mv}` on {c} of {sum(moves.values())} shots — vary it (push_in, pull_out, pan_lr, pan_rl, tilt_up, crops)")
    # signature density: one card device per shot, and not more than SIG_PER_MIN per minute -----------------
    words = sum(len(words_of(s.get("text", ""))) for s in scenes)
    minutes = max(0.5, words / 177)
    sig = [t.get("style") for s in scenes for t in s.get("text_blocks", []) if t.get("style") in SIGNATURE]
    cap = max(3, round(SIG_PER_MIN * minutes))
    if len(sig) > cap:
        errors.append(f"too many signature devices: {len(sig)} in {minutes:.1f} min (max {cap}) — fewer, bigger moments read better")
    for shot in _shots(scenes):
        cards = [t.get("style") for s in shot for t in s.get("text_blocks", []) if t.get("style") in CARD_STYLES]
        if len(cards) > 1:
            errors.append(f"{shot[0].get('id')}: {len(cards)} card devices in one shot ({', '.join(cards)}) — one per shot")
        texts = sum(len(s.get("text_blocks", [])) for s in shot)
        if texts > 6:
            warnings.append(f"{shot[0].get('id')}: {texts} texts in one shot — busy; the layout fix keeps only 3 at once")
    # weather in the right place ------------------------------------------------------------------------------
    for s in scenes:
        for L in s.get("layers", []):
            if L.get("asset") == "fx-builtin-clouds" and float(L.get("feet_y", 0.1)) > 0.3:
                warnings.append(f"{s.get('id')}: clouds at feet_y {L.get('feet_y')} — clouds belong in the sky (feet_y ≈ 0.1); the engine keeps them there")
    # pauses & ending room -------------------------------------------------------------------------------------
    _cta_re = re.compile(
        r"\b(comment\s+(?:below|down|what|which|your)|leave\s+a\s+comment|drop\s+(?:a|your)\s+comment|"
        r"type\s+(?:below|down|in\s+the\s+comments|['\"“0-9])|vote\s+(?:below|now|in)|"
        r"pause\s+(?:the\s+video|here|right\s+here|now))\b",
        re.I,
    )
    for s in scenes[:-1]:
        p = float(s.get("pause_after", 0) or 0)
        if p > 2.0:
            errors.append(f"{s.get('id')}: pause_after {p} s > 2.0 s — only the last scene may exceed 2.0 s")
        if _cta_re.search(s.get("text", "")) and p < 1.0:
            warnings.append(f"{s.get('id')}: viewer CTA should have pause_after >= 1.0 s")
    last = scenes[-1]
    if float(last.get("pause_after", 0) or 0) < 3.0:
        errors.append(f"{last.get('id')}: last scene needs pause_after >= 3.0 s")
    # prop spam & fresh bespoke asset percentage locks (2026-12-10 user rule) ------------------------------------
    prop_counts = Counter()
    for s in scenes:
        sc_assets = [L.get("asset") for L in s.get("layers", []) if L.get("role") in ("hero", "support")]
        if len(sc_assets) != len(set(sc_assets)):
            errors.append(f"{s.get('id')}: duplicate asset layered in same scene")
        sup_cnt = sum(1 for L in s.get("layers", []) if L.get("role") == "support")
        if sup_cnt > 2:
            errors.append(f"{s.get('id')}: {sup_cnt} props in one scene (max 2 meaningful props per scene)")
        for L in s.get("layers", []):
            if L.get("role") == "support" and str(L.get("asset", "")).startswith("pr-"):
                prop_counts[L["asset"]] += 1
    max_prop = max(6, round(len(scenes) * 0.06))
    for aid, cnt in prop_counts.most_common():
        if cnt > max_prop:
            errors.append(f"prop spam: `{aid}` used {cnt} times (max {max_prop} across {len(scenes)} scenes)")
    non_builtin = [a for a in (plan.get("assets") or []) if not str(a.get("id", "")).startswith(("bg-builtin-", "fx-builtin-"))]
    if non_builtin and not (plan.get("meta") or {}).get("all_reused_ok"):
        new_assets = [a for a in non_builtin if not a.get("reused") or a.get("bespoke")]  # bespoke = made for THIS video (same as pro_gate)
        new_share = len(new_assets) / len(non_builtin)
        if new_share < 0.35:
            errors.append(f"bespoke art share too low: {len(new_assets)}/{len(non_builtin)} ({new_share:.0%} new vs target >= 35% script-specific assets)")


if __name__ == "__main__":
    import sys
    print(report_text(check(Path(sys.argv[1]))))
