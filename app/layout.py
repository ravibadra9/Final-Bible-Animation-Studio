"""Layout geometry, checks and safety fixes for a resolved timeline (frame fractions, like the engine).

Why: the pilot renders showed text and props leaving the frame, texts overlapping each other or faces, props that flash
by too fast, and empty boards before anything appears. Every box here mirrors how engine/src draws it, so the checker
sees what the viewer will see.
- check(tl)  -> list of issues {scene, t, kind, level, msg}
- fix(tl)    -> list of fixes applied in place (used by resolve.py for every project, so mistakes cannot reach a render)
usage: python layout.py <project_dir>   (reads build/timeline.json made by resolve.py --no-fix and prints the issues)"""
import json, math, re, sys
from pathlib import Path

W, H = 1920, 1080
CHAR = 0.70           # Montserrat 900 capitals: average glyph width per font size
CHAR_MIX = 0.58       # mixed case
M_X, M_Y = 0.025, 0.035  # safe margins (fraction of frame)
MIN_ON = 45           # a prop / character must stay on screen ≥ 1.5 s (user 2026-12-04: props vanished too fast at 0.8 s)
BUSY_WIN, BUSY_N = 15, 3  # ≥3 things entering within 0.5 s = too fast to read
BLANK = 8             # nothing visible on an empty board after 0.27 s = dead air (render scan: 21 blanks before this)
LAG = {"rise": 6, "slide_l": 6, "slide_r": 6, "slide_up": 6, "drop": 6, "pop": 3, "fade": 6, "ghost": 8, "peek": 6, "grow": 8, "draw": 6}


def first_visible(sc):
    """Frame at which something besides the background is clearly visible (entrance animations included)."""
    v = []
    for L in sc["layers"]:
        if L["role"] in ("bg", "fx"):
            continue
        v.append(0 if L["enter"] == "cut" else L["enterFrame"] + LAG.get(L["enter"], 4))
    for t in sc["texts"]:
        f = (t.get("itemFrames") or [t["frame"]])[0] if t["style"] in ("checklist", "numbered") else t["frame"]
        v.append(f + (0 if t.get("anim") == "cut" else 3))
    return min(v + [sc["dur"]])
PLAIN_BG = {"grid", "bible_page", "desk", "night", "glory", "speedlines", "library"}
FULLFRAME = {"choice", "recap", "stops", "roadmap", "chapter_card", "pause", "sticky", "ruler", "distance", "bible_map", "orbit",
             "pyramid", "measure", "bars", "golden_thread", "myth_bible", "compare", "artifact", "guess", "size_compare", "cross_section", "rank_list", "split", "document", "title_card", "science", "depth", "world_card",
             "hemisphere_split", "horizon_arc", "waterline_split", "presence_meter", "blur_list", "rail_timeline", "aging_tally", "rec_evidence", "hex_trio", "rainbow_arch", "text_cage",
             "l71_hex_callback", "l72_halo_pill", "l73_you_hat_stack", "l74_mosaic_split", "l75_halo_wreath", "l76_phase_loop", "l77_slice_triptych", "l78_speech_verse", "l79_neon_pyramid", "l80_puppeteer_globe", "l81_setup_payoff", "l82_serpentine_road", "l83_chiasm_board", "l84_spotlight_numeral", "l85_chamfer_ticker", "l86_tri_arch_portal", "l87_scholar_gallery", "l88_orbital_core", "l89_dark_checklist", "l90_venn_montage",
             "l91_sunburst_stack", "l92_green_inventory_scan", "l93_proof_waterfall_morph", "l94_threat_scale_echo", "l95_phone_tick_lineage", "l96_ophanim_mono_coat", "l97_doc_clip_court_bench", "l98_dark_icon_tempt_grid", "l99_comic_aura_switchback", "l100_virtue_badge_kw_outro", "l101_tricolor_prophetic_ribbons", "l102_selfref_debate_header",
             "l103_chapter_staircase", "l104_giant_finger_miracles", "l105_handshake_angel_flank", "l106_dim_word_swarm",
             "l107_map_walk_citation", "l108_whiteboard_flight", "l109_rose_mono_spirit_trio", "l110_watch_quad_braid",
             "l111_parable_cross_parade", "l112_center_duel_pedestals", "l113_spotlight_freq_duel", "l114_strike_shields_lightning",
             "l115_retention_distance_shorts", "l116_hebrew_virtue_halo", "l117_hyssop_hue_strobe", "l118_silhouette_threat_arrows",
             "l119_parallax_codex_tunnel", "l120_word_symbol_morph", "l121_temporal_mirror_wipe", "l122_scripture_pulse_ekg",
             "l123_celestial_astrolabe_dial", "l124_optical_verse_magnifier", "l125_prophecy_domino_chain", "l126_voice_harmonic_halo",
             "l127_blueprint_pop_temple", "l128_ink_wash_myth_dissolve",
             "crowd", "curved_text", "explosion", "film_strip", "flag_char", "fx", "map_title", "page_curl", "particles", "scribble"}
# signature batch 2 (2026-12-04): card devices dim the held painting and must stay up long enough to read (pace rule:
# a shot holds ≥ 4 s); overlays sit on the shot and need the normal 1.5 s
CARD_DEVICES = {"golden_thread": 150, "myth_bible": 120, "compare": 120, "artifact": 120, "guess": 150}
OVERLAY_DEVICES = {"pov": 60, "hidden_lamp": 45}


def _clean(t):
    s = re.sub(r"[\[\]]", "", t.get("text") or "")
    return s if t.get("case") == "mixed" else s.upper()


def _title_w(text, size, mixed=False):
    words = [w for w in text.split() if w]
    if not words:
        return 0
    return (sum(len(w) for w in words) * (CHAR_MIX if mixed else CHAR) + (len(words) - 1) * 0.22) * size


def text_box(t, W=W, H=H):
    """(x0, y0, x1, y1) in frame fractions, or None when the style fills the frame on purpose."""
    st, mixed = t["style"], t.get("case") == "mixed"
    u = min(W, H) / 1080
    txt = _clean(t)
    w = h = 0.0
    if st in ("keyword", "number"):
        S = 150 if st == "number" else 62 if t.get("size") == "small" else 100
        w = (_title_w(txt, S, mixed) + 48) * u
        h = (S * 1.05 + 20 + (40 if t.get("above") else 0) + 46 * len((t.get("sub") or "").split("\n") if t.get("sub") else [])) * u
        if t.get("sub"):
            w = max(w, (max(len(x) for x in t["sub"].split("\n")) * 42 * CHAR_MIX + 48) * u)
    elif st == "big_word":
        w, h = _title_w(txt, 230, mixed) * u, 245 * u
    elif st == "counter":
        num = f"{int(t.get('to') or 0):,}"
        w, h = _title_w(f"{num} {txt}", 130) * u, 140 * u
    elif st == "chapter_title":
        w = max(_title_w((t.get("ref") or "").upper(), 170), _title_w(txt, 76)) * u; h = (180 + 90) * u
    elif st == "stack":
        w, h = (len(txt) * 54 * CHAR_MIX + 36) * u, (54 * 1.25 + 12) * u
    elif st == "label":
        F = 88 if t.get("size") == "big" else 44
        w = (len(txt) * (F * CHAR + 2) + 48) * u
        h = (F * 1.3 + 18 + 50 * len(t.get("traits") or []) + (62 if t.get("trait") else 0)) * u
    elif st == "icon_bar":
        n = max(1, len(t.get("icons") or t.get("items") or ["car", "plane", "ship"]))
        sz = min(130 * u, (W * 0.72) / n)
        w, h = n * sz + (n - 1) * 20 * u + (120 * u if t.get("eqText") else 0), sz + 16 * u
    elif st == "bubble":
        if t.get("edge"):
            x0 = -0.04 if t["edge"] == "left" else 0.54
            return (max(0, x0), 0.16, min(1, x0 + 0.5), 0.84)
        small = t.get("size") == "small"
        fs, maxw, pad = (34, 0.2 * W, 20) if small else (50, 0.36 * W, 32)
        tw = len(t.get("text") or "") * fs * 0.52
        lines = max(1, math.ceil(tw / maxw))
        w = min(maxw, max(0.06 * W, tw)) + 2 * pad
        h = lines * fs * 1.3 + 2 * (10 if small else 18) + 34
    elif st == "verse_card":
        if t.get("plain"):  # printed Bible page: 0.56 wide around its x (engine Text.tsx)
            x = t.get("x", 0.5)
            return (x - 0.28, 0.2, x + 0.28, 0.8)
        side = t["x"] < 0.4 or t["x"] > 0.6
        cw, fs = (0.44 * W, 42) if side else (0.62 * W, 54)
        chars = len(t.get("text") or "")
        lines = max(1, math.ceil(chars * fs * 0.5 / (cw - 112)))
        w, h = cw, 122 + lines * fs * 1.42 + 40
        cy = t["y"] if side else 0.52
        return (t["x"] - w / W / 2, cy - h / H / 2, t["x"] + w / W / 2, cy + h / H / 2)
    elif st in ("checklist", "numbered"):
        its = t.get("items") or []
        w = 70 + 18 + max([len(i) for i in its] or [4]) * 44 * CHAR_MIX + 36 + (110 if t.get("shape") == "tag" else 0)
        h = len(its) * 94
    elif st == "dict":
        w = max(_title_w(txt, 96), 0.38 * W); h = 110 + 60 * len(t.get("defs") or []) + (60 if t.get("original") else 0)
    elif st == "note":
        w, h = 0.42 * W, len((t.get("text") or "").split("\n")) * 103 + 104
    elif st == "tiles":
        n = max(1, len(t.get("tiles") or []))
        tw = min(W * 0.26, (W * 0.84) / n - 30)
        w, h = n * tw + (n - 1) * 40, tw * 0.72 + 70
    elif st == "emote":
        w, h = 120, 150
    elif st == "caption_bar":
        top = t.get("edge") == "top"
        bh = 71 if t.get("size") == "small" else 96  # pill since 2026-12-14 (font 44/60 × 1.6)
        y0 = t["y"] if top else t["y"] - bh / H / 2
        return (0.0, y0, 1.0, y0 + bh / H)
    elif st == "progress":
        n = max(1, len(t.get("items") or []))
        w, h = n * min(380, (W * 0.84) / n - 16) + (n - 1) * 16, 90
    elif st == "date_stamp":
        w, h = len(txt) * 30 * CHAR + 2 * len(txt) + 40, 62
    elif st == "map_inset":
        w, h = 0.3 * W, 0.36 * H
    elif st == "clock":
        R = (t.get("r") or 0.13) * H; w, h = 2 * R, 2 * R + (60 if t.get("text") else 0)
        return (t["x"] - w / W / 2, t["y"] - R / H, t["x"] + w / W / 2, t["y"] - R / H + h / H)
    elif st == "morph":
        w, h = max(len(t.get("original") or "") * 70, _title_w(txt, 110)), 160 + (50 if t.get("sub") else 0)
    elif st == "mascot":
        w, h = 240, 300 if t.get("text") else 230
    elif st == "hidden_lamp":
        w = h = (t.get("r") or 0.05) * H
    elif st == "pov":  # the viewfinder corners sit at the edges on purpose; its caption is a real box
        y = t.get("y", 0.86)
        return (0.25, y - 0.06, 0.75, y + 0.06)
    elif st == "shelf":  # Ref 10 J1: blocks + icons standing on them; the row drifts ±2 % of the width
        sw, bh = (0.7 if t.get("size") == "small" else 0.9), (0.12 if t.get("size") == "small" else 0.17)
        return (t["x"] - sw / 2 - 0.02, t["y"] - bh / 2 - bh * 0.75, t["x"] + sw / 2 + 0.02, t["y"] + bh / 2)
    elif st == "shape":  # Ref 10 J26 polygon, radius r of the height
        R = float(t.get("r") or 0.22) * H * 1.1
        w = h = 2 * R
    elif st == "subscribe":  # Ref 10 J19
        w, h = 0.42 * W, (230 if t.get("text") else 160) * u
    elif st == "quiet":  # Ref 10 J18/J20 thin wide-spaced line
        S = 92 if t.get("size") == "big" else 34 if t.get("size") == "small" else 52
        w, h = (len(txt) * S * 0.72 + 40) * u, S * 1.4 * u
    elif st in ("acronym", "evidence", "equation", "quote_badge", "word_study", "count_tiles", "branch"):
        w, h = {"acronym": (0.8 * W, 330), "evidence": (0.62 * W, 520), "equation": (0.55 * W, 110), "quote_badge": (0.5 * W, 160),
                "word_study": (0.38 * W, 330), "count_tiles": (0.55 * W, 300), "branch": (0.45 * W, 0.34 * H)}[st]
    elif st == "stamp":  # GeoDevices2.Stamp: centred, rotated -12 deg (box grown 12 % for the tilt)
        fs = {"l": 150, "s": 80}.get(t.get("size"), 112)
        w, h = (len(txt) * fs * CHAR + 60) * 1.12 * u, (fs * 1.1 + 40) * 1.12 * u
    elif st == "sticker":  # GeoDevices2.Sticker: n round badges side by side, centred
        sz = {"l": 340, "s": 160}.get(t.get("size"), 230)
        n = max(1, len(t.get("icons") or [1]))
        w, h = (n * sz + (n - 1) * 0.12 * sz) * u, sz * 1.1 * u
    elif st == "word_swap":  # GeoDevices3.WordSwap: old word (struck) + new word under it
        S = {"l": 130, "s": 70}.get(t.get("size"), 100)
        w = (max(len(txt), len(str(t.get("strike_to") or ""))) * S * CHAR * 1.05 + 40) * u
        h = S * 2.2 * u
    elif st == "year_slam":  # GeoDevices.YearSlam: big year + optional sub line
        S = {"s": 150, "l": 300}.get(t.get("size"), 230)
        w, h = (len(txt) * S * 0.62 + 40) * u, (S * 1.05 + (60 if t.get("sub") else 0)) * u
    elif st == "signpost":  # GeoDevices4.Signpost (wood): (x, y) = foot of the post
        sw = (max(len(txt), len(str(t.get("sub") or "")) * 0.7) * 64 * 0.62 + 100) * u
        sh = (64 * 1.25 + 32 + (55 if t.get("sub") else 0) + 300) * u
        return (t["x"] - sw / W / 2, t["y"] - sh / H, t["x"] + sw / W / 2, t["y"])
    elif st == "typewriter":
        S = {"l": 88, "s": 50}.get(t.get("size"), 66)
        lines = max(1, math.ceil((len(txt) * S * 0.62 * u) / (0.82 * W)))
        w, h = min(0.86 * W, max(0.24 * W, len(txt) * S * 0.62 * u + 40 * u)), lines * S * 1.2 * u + 24 * u
    elif st == "reasons":
        its = t.get("items") or []
        w, h = 0.48 * W, (140 + max(1, len(its)) * 78) * u
    elif st == "timeline":
        y = t.get("y", 0.66)
        return (0.08, max(0.05, y - 0.12), 0.92, min(0.95, y + 0.12))
    elif st == "badge":
        sz = {"l": 300, "s": 170}.get(t.get("size"), 230)
        n = max(1, len(t.get("items") or [1]))
        w, h = (n * sz * 1.2) * u, sz * 1.15 * u
    elif st == "chart":
        sz = {"l": 640, "s": 420}.get(t.get("size"), 530)
        w, h = sz * u, (sz + (80 if t.get("text") else 0)) * u
    elif st == "acronym_geo":
        S = {"l": 96, "s": 56}.get(t.get("size"), 76)
        w, h = (len(txt) * S * 0.72 + 40) * u, S * 1.35 * u
    elif st == "checklist_geo":
        its = t.get("items") or []
        w, h = 0.72 * W, ((90 if txt else 0) + max(1, len(its)) * 118) * u
    elif st == "ui":
        y = t.get("y", 0.85)
        x = t.get("x", 0.5)
        return (max(0.04, x - 0.38), max(0.04, y - 0.08), min(0.96, x + 0.38), min(0.96, y + 0.08))
    else:
        return None  # full-frame templates: checked as "exclusive" separately
    return (t["x"] - w / W / 2, t["y"] - h / H / 2, t["x"] + w / W / 2, t["y"] + h / H / 2)


def _zoom(scene):
    fr = scene["camera"].get("frame") or None
    mv = scene["camera"].get("move", "hold")
    s = 1.06 if mv in ("pan_lr", "pan_rl", "tilt_up") else max(1.0, float(scene["camera"].get("amount") or 1.0)) if mv == "push_in" else 1.0
    return (fr["x"], fr["y"], fr["zoom"]) if fr else (0.5, 0.5, 1.0), s


def _apply(b, scene, behind=True):
    """Where a box inside the painting ends up on screen (camera.frame crop, then the camera's own scale)."""
    (fx, fy, z), s = _zoom(scene)
    if not behind:
        return b
    x0, y0, x1, y1 = (fx + (b[0] - fx) * z, fy + (b[1] - fy) * z, fx + (b[2] - fx) * z, fy + (b[3] - fy) * z)
    return (0.5 + (x0 - 0.5) * s, 0.5 + (y0 - 0.5) * s, 0.5 + (x1 - 0.5) * s, 0.5 + (y1 - 0.5) * s)


def layer_box(L):
    w = L["h"] * L["aspect"] * H / W
    x0, x1 = L["x"] - w / 2, L["x"] + w / 2
    if L.get("motion") in ("walk_r", "walk_l"):  # travels across: include where it ends up
        pass
    return (x0, L["feetY"] - L["h"], x1, L["feetY"])


def _inter(a, b):
    w = min(a[2], b[2]) - max(a[0], b[0]); h = min(a[3], b[3]) - max(a[1], b[1])
    return w * h if w > 0 and h > 0 else 0.0


def _area(a):
    return max(0, a[2] - a[0]) * max(0, a[3] - a[1])


def _span_t(t, dur):
    return t["frame"], (t["exitFrame"] if t.get("exitFrame") is not None else dur)


def _span_l(L, dur):
    a = 0 if L["enter"] == "cut" else L["enterFrame"]
    return a, (L["exitFrame"] if L.get("exitFrame") is not None else dur)


def _face(L):
    x0, y0, x1, y1 = layer_box(L)
    w, h = x1 - x0, y1 - y0
    return (x0 + 0.2 * w, y0, x1 - 0.2 * w, y0 + 0.28 * h)


def _limits(tl):
    return (M_X, 0.15 if tl.get("letterbox") else M_Y, 1 - M_X, 0.85 if tl.get("letterbox") else 1 - M_Y)


def check(tl):
    out, fps = [], tl["fps"]
    w_tl, h_tl = tl.get("width", W), tl.get("height", H)
    lim = _limits(tl)
    prev_bg = None
    for sc in tl["scenes"]:
        dur, sid = sc["dur"], sc["id"]
        def add(kind, level, msg, f=0):
            out.append({"scene": sid, "t": round((sc["from"] + f) / fps, 1), "kind": kind, "level": level, "msg": msg})
        texts = [(t, text_box(t, w_tl, h_tl)) for t in sc["texts"]]
        layers = [L for L in sc["layers"] if L["role"] not in ("bg", "fx")]
        # 1. out of frame -------------------------------------------------------------
        for t, b in texts:
            if not b:
                continue
            bb = _apply(b, sc, t.get("behind"))
            if t["style"] == "caption_bar":  # full-width bar on purpose: only its height must fit
                bb = (lim[0], bb[1], lim[2], bb[3])
            if bb[0] < lim[0] - 0.005 or bb[2] > lim[2] + 0.005 or bb[1] < lim[1] - 0.005 or bb[3] > lim[3] + 0.005:
                add("out_of_frame", "error", f"text '{t['text'][:24]}' leaves the frame", t["frame"])
        for t, b in texts:  # compare: same width estimate as engine Compare (it shortens the bars so the label fits)
            if t["style"] != "compare":
                continue
            vals = t.get("values") or [1, 1]
            def lab(v):
                n = f"{round(v):,}" if abs(v) >= 100 else (f"{v:.0f}" if float(v).is_integer() else f"{v:.1f}")
                s = f"{n} {t.get('text') or ''}".strip().upper()
                return ((len(s) - s.count(" ")) * CHAR + s.count(" ") * 0.22) * 54
            room = (0.95 - 0.12) * 1920 - 24
            longest = max(lab(v) for v in vals[:2])
            if room - longest < 0.35 * 1920:
                add("out_of_frame", "warn", f"compare label '{t.get('text') or ''}' is long: bars get short"
                    f"{' and the number shrinks' if room - longest < 0.25 * 1920 else ''} — use a shorter unit", t["frame"])
        for L in layers:
            if L["role"] == "fg":
                continue
            bb = _apply(layer_box(L), sc)
            bottom_ok = L["kind"] == "ch" or L["enter"] == "peek"
            if bb[0] < -0.01 or bb[2] > 1.01 or bb[1] < -0.01 or (bb[3] > 1.01 and not bottom_ok):
                add("out_of_frame", "error", f"{L['label']} leaves the frame ({'left' if bb[0] < -0.01 else 'right' if bb[2] > 1.01 else 'top' if bb[1] < -0.01 else 'bottom'})", L["enterFrame"])
        # 2. overlaps ------------------------------------------------------------------
        full = [t for t, b in texts if b is None and t["style"] in FULLFRAME]
        for i, (t1, b1) in enumerate(texts):
            for t2, b2 in texts[i + 1:]:
                a1, e1 = _span_t(t1, dur); a2, e2 = _span_t(t2, dur)
                if min(e1, e2) - max(a1, a2) <= 3:
                    continue
                if b1 and b2:
                    ov = _inter(b1, b2)
                    if ov > 0.08 * min(_area(b1), _area(b2)):
                        add("overlap", "error", f"texts overlap: '{t1['text'][:18]}' + '{t2['text'][:18]}'", max(a1, a2))
                elif (b1 is None and t1 in full) or (b2 is None and t2 in full):
                    t_other = t2 if b1 is None else t1
                    if t_other["style"] not in ("caption_bar", "subscribe", "ui", "hidden_lamp"):
                        add("overlap", "error", f"text '{t_other['text'][:18]}' on top of a full-frame graphic", max(a1, a2))
        for i, L1 in enumerate(layers):
            if L1["role"] == "fg":
                continue
            la1, le1 = _span_l(L1, dur)
            bb1 = _apply(layer_box(L1), sc)
            for L2 in layers[i + 1:]:
                if L2["role"] == "fg" or L1.get("parent") is not None or L2.get("parent") is not None:
                    continue  # a held prop sits on its holder on purpose (LK3)
                la2, le2 = _span_l(L2, dur)
                if min(le1, le2) - max(la1, la2) <= 3:
                    continue
                bb2 = _apply(layer_box(L2), sc)
                if _inter(bb1, bb2) > 0.18 * min(_area(bb1), _area(bb2)):
                    add("cutout_overlap", "error", f"{L1['label']} overlaps {L2['label']}", max(la1, la2))
        for L in layers:
            if L["kind"] != "ch" or L.get("silhouette"):
                continue
            fb = _apply(_face(L), sc); la, le = _span_l(L, dur)
            for t, b in texts:
                if not b or t.get("behind"):
                    continue
                ta, te = _span_t(t, dur)
                if min(le, te) - max(la, ta) > 3 and _inter(b, fb) > 0.25 * _area(fb):
                    add("over_face", "error", f"text '{t['text'][:20]}' covers the face of {L['label']}", max(la, ta))
            for P in layers:
                if P["kind"] != "pr" or P.get("parent") is not None:
                    continue
                pa, pe = _span_l(P, dur)
                if min(le, pe) - max(la, pa) > 3 and _inter(_apply(layer_box(P), sc), fb) > 0.3 * _area(fb):
                    add("over_face", "error", f"{P['label']} covers the face of {L['label']}", max(la, pa))
        for P in layers:
            if P["kind"] != "pr" or P["role"] == "fg" or P.get("parent") is not None:
                continue
            pa, pe = _span_l(P, dur)
            pb = _apply(layer_box(P), sc)
            for t, b in texts:
                if not b or t.get("behind") or t["style"] in ("caption_bar", "hidden_lamp", "pov") or t.get("onLabel") == P["label"]:
                    continue  # onLabel: the text sits INSIDE this object on purpose (T12, brain cards `on`)
                if t["style"] == "label" and abs(P["x"] - t["x"]) < 0.14 and -0.05 <= t["y"] - P["feetY"] <= 0.14:
                    continue
                ta, te = _span_t(t, dur)
                tb = _apply(b, sc, t.get("behind"))
                if min(pe, te) - max(pa, ta) > 3 and _inter(tb, pb) > 0.07 * min(_area(tb), _area(pb)):
                    add("text_prop_overlap", "error", f"text '{(t.get('text') or t['style'])[:18]}' overlaps prop {P['label']}", max(ta, pa))
        # 3. too fast ------------------------------------------------------------------
        for L in layers:
            a, e = _span_l(L, dur)
            if 0 < e - a < MIN_ON and L["role"] != "fg":
                add("too_fast", "warn", f"{L['label']} is on screen only {(e - a) / fps:.2f} s", a)
            ps = [p["frame"] for p in (L.get("poses") or [])]
            for p1, p2 in zip(ps, ps[1:]):
                if p2 - p1 < 15:
                    add("too_fast", "warn", f"{L['label']} changes pose twice within {(p2 - p1) / fps:.2f} s", p2)
        ent = sorted([L["enterFrame"] for L in layers if L["enter"] != "cut"] + [t["frame"] for t in sc["texts"] if t.get("anim") != "cut"])
        for k in range(len(ent) - BUSY_N + 1):
            if ent[k + BUSY_N - 1] - ent[k] < BUSY_WIN:
                add("too_fast", "warn", f"{BUSY_N}+ things appear within 0.5 s", ent[k]); break
        bg = next((L for L in sc["layers"] if L["role"] == "bg"), None)
        bgk = (bg or {}).get("label")
        if dur < 21 and bgk != prev_bg:
            add("too_fast", "warn", f"whole shot lasts only {dur / fps:.2f} s", 0)
        prev_bg = bgk
        # 4. empty board --------------------------------------------------------------
        if bg and (bg.get("builtin") in PLAIN_BG):
            first = first_visible(sc)
            if first > BLANK:
                add("blank", "error", f"empty {bg['builtin']} board for {first / fps:.1f} s before anything appears", 0)
    out += check_more(tl)
    out += pace(tl)
    return out


def pace(tl):
    """Editor-level checks over the whole video (v3): held shots, depth layers, motion/weather, labels under props."""
    import statistics
    fps, out = tl["fps"], []
    def add(sid, f, kind, level, msg):
        out.append({"scene": sid, "t": round(f / fps, 1), "kind": kind, "level": level, "msg": msg})
    shots = [sc for sc in tl["scenes"] if not any(t["style"] in ("chapter_card", "verse_card") for t in sc["texts"])]
    if shots:
        med = statistics.median(sc["dur"] / fps for sc in shots)
        if med < 4.0:
            add(shots[0]["id"], 0, "pace", "error", f"shots too short: median {med:.1f} s (hold a shot 4–6 s and add elements inside it)")
    for sc in tl["scenes"]:
        bg = next((L for L in sc["layers"] if L["role"] == "bg"), None)
        if sc.get("map"):
            continue
        painting = bg is not None and not bg.get("builtin")
        if sc["dur"] < 45 and painting:
            add(sc["id"], sc["from"], "pace", "warn", f"shot only {sc['dur'] / fps:.1f} s on a painting")
        n = len({L["label"] for L in sc["layers"] if L["role"] != "bg"})
        if painting and sc["dur"] >= 90 and n < 3:
            add(sc["id"], sc["from"], "layers", "warn", f"only {n} layer(s) over the painting (aim 3–4: ambient/mid, hero, support, fg/fx)")
    for sc in tl["scenes"]:  # signature devices: long enough on screen, and on a painting (depth stays behind the scrim)
        bg = next((L for L in sc["layers"] if L["role"] == "bg"), None)
        for t in sc["texts"]:
            need = CARD_DEVICES.get(t["style"]) or OVERLAY_DEVICES.get(t["style"])
            if not need:
                continue
            a, e = _span_t(t, sc["dur"])
            if e - a < need:
                add(sc["id"], sc["from"] + a, "pace", "error", f"`{t['style']}` is on screen only {(e - a) / fps:.1f} s (needs ≥ {need / fps:.1f} s: hold the shot)")
            if t["style"] in CARD_DEVICES and (bg is None or bg.get("builtin")):
                add(sc["id"], sc["from"] + a, "layers", "warn", f"`{t['style']}` sits on a plain board; put it on a painting so the scrim keeps depth behind it")
    is_geo = tl.get("format") == "geoglobe"
    for ch in tl.get("chapters") or []:
        if is_geo:
            continue
        scs = [sc for sc in tl["scenes"] if ch["from"] <= sc["from"] < ch["to"]]
        moving = sum(1 for sc in scs for L in sc["layers"] if L["role"] == "fx" or L.get("motion") in
                     ("boat", "boat_storm", "walk_r", "walk_l", "cloud", "float", "sway", "shake", "spin_away", "drift"))
        moving += sum(1 for sc in scs if sc.get("map"))
        if scs and moving < 3:
            add(scs[0]["id"], scs[0]["from"], "motion", "error", f"chapter '{ch['title']}' has only {moving} moving/weather layers (aim ≥ 3)")
    under = sum(1 for sc in tl["scenes"] for t in sc["texts"] if t["style"] in ("label", "stack") and any(
        L["kind"] == "pr" and abs(L["x"] - t["x"]) < 0.1 and 0 <= t["y"] - L["feetY"] < 0.12 for L in sc["layers"]))
    if tl["scenes"] and not is_geo and under < 3:
        add(tl["scenes"][0]["id"], 0, "labels", "warn", f"only {under} labels under props (reference: icon + label under it, e.g. MORE WEALTH)")
    return out


def fix(tl):
    """Safety fixes in place. Returns a list of what was changed (each is also a check() issue that is now gone)."""
    done = pre_fix(tl) + move_fix(tl)
    fps = tl["fps"]
    lbox = logo_box(tl)
    w_tl, h_tl = tl.get("width", W), tl.get("height", H)
    lim = _limits(tl)
    for sc in tl["scenes"]:
        dur = sc["dur"]
        (fx, fy, z), s = _zoom(sc)
        k = z * s
        layers = [L for L in sc["layers"] if L["role"] not in ("bg", "fx", "fg")]
        # A. layers back inside the visible frame (inverse of the camera crop)
        for L in layers:
            x0, y0, x1, y1 = layer_box(L)
            vis0 = fx + (0.5 + (lim[0] - 0.5) / s - fx) / z; vis1 = fx + (0.5 + (lim[2] - 0.5) / s - fx) / z
            vtop = fy + (0.5 + (lim[1] - 0.5) / s - fy) / z; vbot = fy + (0.5 + (lim[3] - 0.5) / s - fy) / z
            w, h = x1 - x0, y1 - y0
            changed = False
            if w > (vis1 - vis0) or (L["kind"] != "ch" and h > vbot - vtop):
                sc_ = min((vis1 - vis0) / w if w > (vis1 - vis0) else 1, (vbot - vtop) / h if (L["kind"] != "ch" and h > vbot - vtop) else 1) * 0.98
                L["h"] *= sc_; w *= sc_; h *= sc_; changed = True
            if L["x"] - w / 2 < vis0:
                L["x"] = vis0 + w / 2; changed = True
            if L["x"] + w / 2 > vis1:
                L["x"] = vis1 - w / 2; changed = True
            if L["feetY"] - h < vtop:
                L["feetY"] = vtop + h; changed = True
            if L["kind"] != "ch" and L["enter"] != "peek" and L["feetY"] > vbot:
                L["feetY"] = vbot; changed = True
            if changed:
                done.append(f"{sc['id']}: moved {L['label']} inside the frame")
        # B. min time on screen for props / characters
        for L in layers:
            a, e = _span_l(L, dur)
            if 0 < e - a < MIN_ON:
                if L.get("exitFrame") is not None and L["exitFrame"] < dur:
                    L["exitFrame"] = min(dur, a + MIN_ON)
                elif L["enter"] != "cut":
                    L["enterFrame"] = max(4, dur - MIN_ON)
                done.append(f"{sc['id']}: {L['label']} now stays ≥0.8 s")
        # B2. entrances spread out: never 3 things within 0.5 s (each gets ~0.27 s to be seen)
        ents = sorted([(L["enterFrame"], 0, L) for L in layers if L["enter"] != "cut"] +
                      [(t["frame"], 1, t) for t in sc["texts"] if t.get("anim") != "cut"], key=lambda e: e[0])
        last2 = []
        moved = 0
        for f0, isT, it in ents:
            if len(last2) == 2 and f0 - last2[0] < BUSY_WIN:
                nf = last2[0] + BUSY_WIN
                if nf < dur - 12:
                    if isT:
                        it["frame"] = nf
                    else:
                        it["enterFrame"] = nf
                    f0 = nf; moved += 1
            last2 = (last2 + [f0])[-2:]
        if moved:
            done.append(f"{sc['id']}: spread {moved} entrance(s) so they can be read")
        # C. texts inside the frame, off faces, not on top of each other
        texts = [t for t in sc["texts"] if text_box(t, w_tl, h_tl)]
        for t in texts:
            b = text_box(t, w_tl, h_tl)
            if b[2] - b[0] > lim[2] - lim[0] and t["style"] in ("keyword",) and t.get("size") != "small":
                t["size"] = "small"; b = text_box(t, w_tl, h_tl); done.append(f"{sc['id']}: '{t['text'][:18]}' made smaller to fit")
            dx = max(0, lim[0] - b[0]) - max(0, b[2] - lim[2]); dy = max(0, lim[1] - b[1]) - max(0, b[3] - lim[3])
            if t["style"] != "caption_bar" and (abs(dx) > 1e-4 or abs(dy) > 1e-4):
                t["x"] += dx; t["y"] += dy; done.append(f"{sc['id']}: '{t['text'][:18]}' moved inside the frame")
        chars = [L for L in layers if L["kind"] == "ch" and not L.get("silhouette")]
        def faces_hit(t, b):
            ta, te = _span_t(t, dur)
            for L in chars:
                la, le = _span_l(L, dur)
                fb = _apply(_face(L), sc)
                if min(le, te) - max(la, ta) > 3 and _inter(b, fb) > 0.25 * _area(fb):
                    return True
            return False
        placed = []
        for t in sorted(texts, key=lambda x: (0 if x["style"] == "caption_bar" else 1, x["frame"])):
            if t["style"] == "caption_bar":
                placed.append(t); continue
            b = text_box(t, w_tl, h_tl)
            def bad(bx):
                if t.get("behind") is not True and faces_hit(t, bx):
                    return True
                if lbox and _inter(bx, lbox) > 0.02 * _area(lbox):  # the channel logo's corner is a no-go zone
                    return True
                for o in placed:
                    oa, oe = _span_t(o, dur); ta, te = _span_t(t, dur)
                    ob = text_box(o, w_tl, h_tl)
                    if ob and min(oe, te) - max(oa, ta) > 3 and _inter(bx, ob) > 0.08 * min(_area(bx), _area(ob)):
                        return True
                return False
            if bad(b):
                hgt = b[3] - b[1]
                cands = sorted({round(y, 3) for y in [t["y"] + d * hgt * 1.1 for d in (1, -1, 2, -2, 3, -3)] + [0.15, 0.3, 0.7, 0.85]},
                               key=lambda y: abs(y - t["y"]))
                for y in cands:
                    nb = (b[0], y - hgt / 2, b[2], y + hgt / 2)
                    if nb[1] >= lim[1] and nb[3] <= lim[3] and not bad(nb):
                        done.append(f"{sc['id']}: '{t['text'][:18]}' moved to y={y:.2f} (was overlapping)"); t["y"] = y; break
                else:  # no free place: the earlier text leaves when this one arrives
                    for o in placed:
                        ob = text_box(o, w_tl, h_tl)
                        if ob and _inter(b, ob) > 0 and (o.get("exitFrame") is None or o["exitFrame"] > t["frame"]):
                            o["exitFrame"], o["exit"] = t["frame"], o.get("exit") or "fade"
                            done.append(f"{sc['id']}: '{o['text'][:18]}' leaves when '{t['text'][:18]}' arrives")
            placed.append(t)
        # D. no empty board: the first element arrives within 0.2 s
        bg = next((L for L in sc["layers"] if L["role"] == "bg"), None)
        if bg and bg.get("builtin") in PLAIN_BG and first_visible(sc) > BLANK:
            f0 = first_visible(sc)
            big = sorted([L for L in layers if L["enter"] != "cut"], key=lambda L: -L["h"] * L["aspect"])
            tx = [t for t in sc["texts"] if t["style"] not in ("checklist", "numbered")]
            if big:
                big[0]["enterFrame"] = 2
            elif tx:
                min(tx, key=lambda t: t["frame"])["frame"] = 2
            done.append(f"{sc['id']}: main element now arrives at once (board was empty {f0 / fps:.1f} s)")
    done += post_fix(tl)
    done += snap_held(tl)
    return done


def snap_held(tl):
    """LK3 (app/linker.py): after every move, a held prop goes back into its holder's hand (same offset as planned)."""
    done = []
    for sc in tl["scenes"]:
        by = {L["label"]: L for L in sc["layers"]}
        for c in sc["layers"]:
            P = by.get(c.get("parentLabel")) if c.get("parent") is not None else None
            if not P or not c.get("parentOffset"):
                continue
            nx, ny = round(P["x"] + c["parentOffset"][0], 4), round(P["feetY"] + c["parentOffset"][1], 4)
            if (nx, ny) != (c["x"], c["feetY"]):
                c["x"], c["feetY"] = nx, ny
                done.append(f"{sc['id']}: {c['label']} back in the hand of {P['label']}")
            c["exitFrame"], c["enterFrame"] = P.get("exitFrame"), P["enterFrame"]
    return done


# ---------------------------------------------------------------------------------------------------------------------
# 2026-12-05 review of an agent's video ("Why Jesus Didn't Ask for Help"): what slipped through the checks above
#  - up to 6 texts on screen at once (clock + POV + SILENT + map + 2 labels)       -> MAX_TEXTS groups at a time
#  - prophecy / choice cards drawn over the presenter's face for 9 s              -> characters under a card fade out
#  - a crown prop sitting on the channel logo                                       -> nothing inside the logo's box
#  - a verse faded out 2.5 s before the next text came: blank page               -> a text stays until the next arrives
#  - the Bible-page verse ran across the presenter's face                          -> it moves beside the presenter
#  - paintings with nothing on them for ~1 s at a cut                              -> the first element arrives at once
#  - soldiers walking over Jesus' face                                             -> the front figure steps aside
MAX_TEXTS = 3          # text groups visible at the same time (all labels = 1 group, a stack = 1 group)
GAP = 30               # a text that leaves ≥ 1 s before the next one arrives stays until then
CARDS = set(CARD_DEVICES) | {"choice", "recap"}
NOT_COUNTED = {"hidden_lamp", "pov", "caption_bar"}
BIG_TEXT = {"verse_card", "word_study", "evidence", "quote_badge", "acronym", "note", "dict", "equation"}


def _group(t):
    return t["style"] if t["style"] in ("label", "stack") else id(t)


def _visible_at(t, f, dur):
    a, e = _span_t(t, dur)
    return a <= f < e


def logo_box(tl):
    lg = tl.get("logo") or None
    if not lg:
        return None
    w = (lg.get("widthPct") or 14) / 100
    h = w * (lg.get("aspect") or 1.0) * 16 / 9
    if lg.get("x") is not None and lg.get("y") is not None:
        x0, y0 = lg["x"], lg["y"]
    else:
        m = (lg.get("marginPct") or 1.5) / 100
        x0 = 1 - m - w if "right" in (lg.get("corner") or "top_right") else m
        y0 = m if "top" in (lg.get("corner") or "top_right") else 1 - m - h
    return (x0 - 0.01, y0 - 0.01, x0 + w + 0.01, y0 + h + 0.01)


def _chars(sc):
    return [L for L in sc["layers"] if L["role"] not in ("bg", "fx", "fg") and L["kind"] == "ch" and not L.get("silhouette")]


def pre_fix(tl):
    """Before the overlap fixes: close text gaps, move the Bible-page verse off faces."""
    done = []
    for sc in tl["scenes"]:
        dur = sc["dur"]
        texts = [t for t in sc["texts"] if t["style"] not in NOT_COUNTED]
        for t in texts:  # a text that leaves long before the next one arrives stays until then (no dead air)
            e = t.get("exitFrame")
            if e is None or e >= dur - 3:
                continue
            others = [o for o in texts if o is not t and _visible_at(o, e + GAP // 2, dur)]
            nxt = [o["frame"] for o in sc["texts"] if o is not t and o["frame"] >= e]  # a pinned bar counts as "next" too (2026-12-10)
            if not others and (not nxt or min(nxt) - e > GAP):
                t["exitFrame"] = min(nxt) if nxt else None
                done.append(f"{sc['id']}: '{t['text'][:18]}' stays until the next text (no empty gap)")
        for t in sc["texts"]:  # Bible page beside the presenter, not across the face
            if t["style"] != "verse_card" or not t.get("plain"):
                continue
            ta, te = _span_t(t, dur)
            faces = [_apply(_face(L), sc) for L in _chars(sc) if min(_span_l(L, dur)[1], te) - max(_span_l(L, dur)[0], ta) > 3]
            if not faces:
                continue
            for x in (t.get("x", 0.5), 0.62, 0.38, 0.66, 0.34):
                b = (x - 0.28, 0.2, x + 0.28, 0.8)
                if b[0] >= M_X and b[2] <= 1 - M_X and not any(_inter(b, fb) > 0.1 * _area(fb) for fb in faces):
                    if x != t.get("x", 0.5):
                        t["x"] = x
                        done.append(f"{sc['id']}: Bible-page verse moved to x={x} (was over a face)")
                    break
    return done


def move_fix(tl):
    """Before the text fixes: figures step off each other's faces, and nothing sits in the logo's corner."""
    done = []
    lb = logo_box(tl)
    for sc in tl["scenes"]:
        dur, sid = sc["dur"], sc["id"]
        (fx, fy, z), s = _zoom(sc)
        layers = [L for L in sc["layers"] if L["role"] not in ("bg", "fx", "fg")]
        # 3. a figure in front never covers another figure's face: the smaller one steps aside
        chars = _chars(sc)
        for i, A in enumerate(chars):
            for B in chars[i + 1:]:
                fa, fb = _apply(_face(A), sc), _apply(_face(B), sc)
                ba, bb = _apply(layer_box(A), sc), _apply(layer_box(B), sc)
                (a0, a1), (b0, b1) = _span_l(A, dur), _span_l(B, dur)
                if min(a1, b1) - max(a0, b0) <= 3:
                    continue
                order = sc["layers"]
                front, back = (B, A) if order.index(B) > order.index(A) else (A, B)  # later in the list = drawn on top
                fbk, bfr = _apply(_face(back), sc), _apply(layer_box(front), sc)
                bbk = _apply(layer_box(back), sc)
                face_hit = _inter(bfr, fbk) > 0.3 * _area(fbk)
                body_hit = _inter(bfr, bbk) > 0.22 * min(_area(bfr), _area(bbk))
                if not face_hit and not body_hit:
                    continue
                k = max(0.01, z * s)
                w = (bfr[2] - bfr[0]) / k
                moved = False
                steps = ((fbk[2] - bfr[0] + 0.01), -(bfr[2] - fbk[0] + 0.01)) if face_hit else ((bbk[2] - bfr[0] + 0.01), -(bfr[2] - bbk[0] + 0.01))
                for dx in sorted(steps, key=abs):  # the shorter step first
                    nx = front["x"] + dx / k
                    if M_X < nx - w / 2 and nx + w / 2 < 1 - M_X:
                        front["x"] = round(nx, 4)
                        done.append(f"{sid}: {front['label']} stepped aside (it overlapped {back['label']})")
                        moved = True
                        break
                if not moved and face_hit:  # no room to step aside: the covered figure is drawn in front instead
                    order.remove(back)
                    order.insert(order.index(front) + 1, back)
                    done.append(f"{sid}: {back['label']} now drawn in front of {front['label']} (its face was covered)")
        # 4. nothing inside the logo's box
        w_tl, h_tl = tl.get("width", W), tl.get("height", H)
        if lb:
            right = (lb[0] + lb[2]) / 2 > 0.5
            for L in layers:
                b = _apply(layer_box(L), sc)
                if _inter(b, lb) > 0.02 * _area(lb):
                    dx = (lb[0] - b[2]) if right else (lb[2] - b[0])
                    L["x"] = round(L["x"] + dx / max(0.01, z * s), 4)
                    done.append(f"{sid}: {L['label']} moved out of the logo's corner")
            for t in sc["texts"]:
                b = text_box(t, w_tl, h_tl)
                if not b or t["style"] in NOT_COUNTED:
                    continue
                if _inter(b, lb) > 0.02 * _area(lb):
                    dx = (lb[0] - b[2]) if right else (lb[2] - b[0])
                    if M_X <= b[0] + dx and b[2] + dx <= 1 - M_X:
                        t["x"] = round(t["x"] + dx, 4)
                    else:
                        t["y"] = round(t["y"] + (lb[3] - b[1]), 4)
                    done.append(f"{sid}: '{t['text'][:18]}' moved out of the logo's corner")
    return done


def post_fix(tl):
    done = []
    lb = logo_box(tl)
    w_tl, h_tl = tl.get("width", W), tl.get("height", H)
    lim = _limits(tl)
    for sc in tl["scenes"]:
        dur, sid = sc["dur"], sc["id"]
        (fx, fy, z), s = _zoom(sc)
        layers = [L for L in sc["layers"] if L["role"] not in ("bg", "fx", "fg")]
        # 1. not more than MAX_TEXTS groups at once: the oldest leaves when a new one arrives
        texts = sorted([t for t in sc["texts"] if t["style"] not in NOT_COUNTED], key=lambda t: t["frame"])
        for t in texts:
            vis = [o for o in texts if o is not t and o["frame"] <= t["frame"] and _visible_at(o, t["frame"], dur)]
            groups = {}
            for o in vis:
                groups.setdefault(_group(o), []).append(o)
            if _group(t) in groups:
                continue  # one more label / stack item joins its group
            while len(groups) >= MAX_TEXTS:
                old_k = min(groups, key=lambda k: min(o["frame"] for o in groups[k]))
                for o in groups.pop(old_k):
                    o["exitFrame"], o["exit"] = t["frame"], o.get("exit") or "fade"
                done.append(f"{sid}: an older text leaves when '{t['text'][:18] or t['style']}' arrives (max {MAX_TEXTS} at once)")
        # 2. a card / FULLFRAME device has the screen to itself: non-exempt overlapping texts leave cleanly
        for t in sc["texts"]:
            is_ff = (t["style"] in CARDS) or (t["style"] in FULLFRAME and text_box(t) is None)
            if not is_ff:
                continue
            ta, te = _span_t(t, dur)
            for o in list(sc["texts"]):
                if o is t or o["style"] in ("hidden_lamp", "caption_bar", "subscribe", "ui"):
                    continue
                oa, oe = _span_t(o, dur)
                if min(oe, te) - max(oa, ta) <= 3:
                    continue
                if oa < ta:
                    o["exitFrame"], o["exit"] = ta, o.get("exit") or "fade"
                    done.append(f"{sid}: '{(o['text'] or o['style'])[:18]}' leaves when `{t['style']}` arrives")
                elif t["style"] in FULLFRAME:
                    sc["texts"].remove(o)
                    done.append(f"{sid}: removed overlapping '{(o['text'] or o['style'])[:18]}' inside `{t['style']}`")
            if t["style"] in CARDS:
                for L in _chars(sc):
                    la, le = _span_l(L, dur)
                    fb = _apply(_face(L), sc)
                    cx, cy = (fb[0] + fb[2]) / 2, (fb[1] + fb[3]) / 2
                    if not (0.04 < cx < 0.96 and 0.1 < cy < 0.88) or le <= ta or la >= te:
                        continue
                    if la <= ta:
                        L["exitFrame"] = ta
                    else:
                        L["enterFrame"] = te if te < dur else L["enterFrame"]
                        if te >= dur:
                            L["exitFrame"] = L["enterFrame"]
                    done.append(f"{sid}: {L['label']} fades out under the `{t['style']}` card (its face was covered)")
        # 2b. Separate any overlapping active ch/pr cutouts horizontally or exit older prop cleanly
        vis_layers = sorted([L for L in layers if L["role"] != "fg" and L.get("parent") is None], key=lambda x: _span_l(x, dur)[0])
        for i, L1 in enumerate(vis_layers):
            la1, le1 = _span_l(L1, dur)
            for L2 in vis_layers[i + 1:]:
                la2, le2 = _span_l(L2, dur)
                if min(le1, le2) - max(la1, la2) <= 3:
                    continue
                bb1, bb2 = _apply(layer_box(L1), sc), _apply(layer_box(L2), sc)
                if _inter(bb1, bb2) > 0.18 * min(_area(bb1), _area(bb2)):
                    # Try moving prop L2 to an open slot first; if both are props/older overlaps, fade older prop out
                    moved_ok = False
                    if L2["kind"] == "pr":
                        for cand_x in (0.18, 0.82, 0.28, 0.72, 0.38, 0.62):
                            old_x = L2["x"]
                            L2["x"] = round(fx + (cand_x - fx) / max(0.01, z), 3)
                            nb = _apply(layer_box(L2), sc)
                            hit_any = any(
                                o is not L2 and min(_span_l(o, dur)[1], le2) - max(_span_l(o, dur)[0], la2) > 3
                                and _inter(nb, _apply(layer_box(o), sc)) > 0.15 * min(_area(nb), _area(_apply(layer_box(o), sc)))
                                for o in vis_layers
                            )
                            hit_face = any(
                                o["kind"] == "ch" and not o.get("silhouette")
                                and min(_span_l(o, dur)[1], le2) - max(_span_l(o, dur)[0], la2) > 3
                                and _inter(nb, _apply(_face(o), sc)) > 0.25 * _area(_apply(_face(o), sc))
                                for o in vis_layers
                            )
                            hit_text = any(
                                tbox and t["style"] not in ("caption_bar", "hidden_lamp", "pov", "label") and not t.get("behind")
                                and min(_span_t(t, dur)[1], le2) - max(_span_t(t, dur)[0], la2) > 3
                                and _inter(nb, _apply(tbox, sc, t.get("behind"))) > 0.06 * min(_area(nb), _area(_apply(tbox, sc, t.get("behind"))))
                                for t in sc["texts"] for tbox in [text_box(t, w_tl, h_tl)]
                            )
                            hit_logo = bool(lb and _inter(nb, lb) > 0.02 * _area(lb))
                            if not hit_any and not hit_face and not hit_text and not hit_logo and 0.02 <= nb[0] and nb[2] <= 0.98:
                                moved_ok = True
                                done.append(f"{sid}: {L2['label']} moved cleanly to x={cand_x:.2f} (avoiding overlap)")
                                break
                            L2["x"] = old_x
                    if not moved_ok and L1["kind"] == "pr" and la1 < la2:
                        L1["exitFrame"], L1["exit"] = la2, "fade"
                        le1 = la2
                        done.append(f"{sid}: {L1['label']} fades out when {L2['label']} arrives")
                    elif not moved_ok and L2["kind"] == "pr":
                        L2["exitFrame"] = L2["enterFrame"]
                        done.append(f"{sid}: removed overlapping prop {L2['label']}")
        # 2c. Separate any text overlapping a prop (`kind == "pr"`): move prop first, else shift text, else fade older prop
        vis_props = [L for L in layers if L["kind"] == "pr" and L["role"] != "fg" and L.get("parent") is None]
        for P in sorted(vis_props, key=lambda x: _span_l(x, dur)[0]):
            pa, pe = _span_l(P, dur)
            if pe <= pa + 3:
                continue
            for t in sorted(sc["texts"], key=lambda x: x["frame"]):
                if t.get("behind") or t["style"] in ("caption_bar", "hidden_lamp", "pov") or t.get("onLabel") == P["label"]:
                    continue
                if t["style"] == "label" and abs(P["x"] - t["x"]) < 0.14 and -0.05 <= t["y"] - P["feetY"] <= 0.14:
                    continue
                b = text_box(t, w_tl, h_tl)
                if not b:
                    continue
                ta, te = _span_t(t, dur)
                if min(pe, te) - max(pa, ta) <= 3:
                    continue
                tb = _apply(b, sc, t.get("behind"))
                pb = _apply(layer_box(P), sc)
                if _inter(tb, pb) <= 0.06 * min(_area(tb), _area(pb)):
                    continue
                # 1) Try moving prop P to an open x (and slightly lower feetY/h if support/mid)
                old_x, old_fy, old_h = P["x"], P["feetY"], P["h"]
                p_moved = False
                tries = [(cx, old_fy, old_h) for cx in (0.16, 0.84, 0.24, 0.76, 0.34, 0.66, 0.46, 0.54)]
                if P["role"] != "hero":
                    tries += [(cx, 0.92, round(old_h * 0.82, 3)) for cx in (old_x, 0.18, 0.82, 0.30, 0.70, 0.50)]
                for cx, fy_c, h_c in tries:
                    P["x"], P["feetY"], P["h"] = round(fx + (cx - fx) / max(0.01, z), 3), fy_c, h_c
                    nb = _apply(layer_box(P), sc)
                    if nb[0] < 0.02 or nb[2] > 0.98 or nb[1] < 0.03 or nb[3] > 0.98:
                        continue
                    if lb and _inter(nb, lb) > 0.02 * _area(lb):
                        continue
                    bad_l = any(
                        o is not P and min(_span_l(o, dur)[1], pe) - max(_span_l(o, dur)[0], pa) > 3
                        and (_inter(nb, _apply(layer_box(o), sc)) > 0.14 * min(_area(nb), _area(_apply(layer_box(o), sc)))
                             or (o["kind"] == "ch" and not o.get("silhouette") and _inter(nb, _apply(_face(o), sc)) > 0.25 * _area(_apply(_face(o), sc))))
                        for o in layers if o["role"] != "fg"
                    )
                    bad_t = any(
                        tbox and t2["style"] not in ("caption_bar", "hidden_lamp", "pov", "label") and not t2.get("behind")
                        and min(_span_t(t2, dur)[1], pe) - max(_span_t(t2, dur)[0], pa) > 3
                        and _inter(nb, _apply(tbox, sc, t2.get("behind"))) > 0.06 * min(_area(nb), _area(_apply(tbox, sc, t2.get("behind"))))
                        for t2 in sc["texts"] for tbox in [text_box(t2, w_tl, h_tl)]
                    )
                    if not bad_l and not bad_t:
                        p_moved = True
                        done.append(f"{sid}: {P['label']} moved cleanly to x={cx:.2f} (avoiding '{(t.get('text') or t['style'])[:14]}')")
                        break
                if not p_moved:
                    P["x"], P["feetY"], P["h"] = old_x, old_fy, old_h
                    # 2) Try shifting text t vertically or horizontally (for compact / movable texts)
                    t_moved = False
                    if t["style"] in ("keyword", "stack", "quiet", "stamp", "quote_badge", "number", "mascot", "label", "date_stamp", "word_swap", "year_slam", "equation", "branch"):
                        old_tx, old_ty = t["x"], t["y"]
                        t_cands = [(old_tx, cy) for cy in (0.14, 0.18, 0.22, 0.26, 0.80, 0.85)] + [(cx, old_ty) for cx in (0.24, 0.76, 0.30, 0.70, 0.86, 0.14)]
                        for cx, cy in t_cands:
                            t["x"], t["y"] = cx, cy
                            nb = _apply(text_box(t, w_tl, h_tl), sc, t.get("behind"))
                            if nb[0] < lim[0] or nb[2] > lim[2] or nb[1] < lim[1] or nb[3] > lim[3]:
                                continue
                            if lb and _inter(nb, lb) > 0.02 * _area(lb):
                                continue
                            hit_p = any(
                                min(_span_l(o, dur)[1], te) - max(_span_l(o, dur)[0], ta) > 3
                                and _inter(nb, _apply(layer_box(o), sc)) > 0.06 * min(_area(nb), _area(_apply(layer_box(o), sc)))
                                for o in vis_props if _span_l(o, dur)[1] > _span_l(o, dur)[0] + 3
                            )
                            hit_c = any(
                                not o.get("silhouette") and min(_span_l(o, dur)[1], te) - max(_span_l(o, dur)[0], ta) > 3
                                and _inter(nb, _apply(_face(o), sc)) > 0.25 * _area(_apply(_face(o), sc))
                                for o in _chars(sc)
                            )
                            hit_o = any(
                                o is not t and obox and o["style"] not in ("caption_bar", "hidden_lamp", "pov")
                                and min(_span_t(o, dur)[1], te) - max(_span_t(o, dur)[0], ta) > 3
                                and _inter(nb, _apply(obox, sc, o.get("behind"))) > 0.08 * min(_area(nb), _area(_apply(obox, sc, o.get("behind"))))
                                for o in sc["texts"] for obox in [text_box(o, w_tl, h_tl)]
                            )
                            if not hit_p and not hit_c and not hit_o:
                                t_moved = True
                                done.append(f"{sid}: '{(t.get('text') or t['style'])[:14]}' moved to ({cx:.2f},{cy:.2f}) off {P['label']}")
                                break
                        if not t_moved:
                            t["x"], t["y"] = old_tx, old_ty
                    if not t_moved:
                        # 3) Last resort: if prop stays >= MIN_ON before text arrives, fade it out; else remove conflicting prop cleanly
                        if pa < ta and ta - pa >= MIN_ON and t["style"] != "label":
                            P["exitFrame"], P["exit"] = ta, "fade"
                            pe = ta
                            done.append(f"{sid}: {P['label']} fades out when '{(t.get('text') or t['style'])[:14]}' arrives")
                        elif t["style"] == "label":
                            t["exitFrame"] = t["frame"]
                            done.append(f"{sid}: dropped overlapping label '{t.get('text','')[:14]}'")
                        else:
                            P["exitFrame"] = P["enterFrame"]
                            done.append(f"{sid}: removed overlapping prop {P['label']} under '{(t.get('text') or t['style'])[:14]}'")
                        break
        # 4b. a big text card (verse, word study…) that still covers a background figure's face: that figure fades out
        for t in sc["texts"]:
            if t["style"] not in BIG_TEXT:
                continue
            bx = text_box(t, w_tl, h_tl)
            if not bx:
                continue
            ta, te = _span_t(t, dur)
            for L in _chars(sc):
                if L["role"] == "hero":
                    continue
                la, le = _span_l(L, dur)
                fb = _apply(_face(L), sc)
                if min(le, te) - max(la, ta) > 3 and _inter(bx, fb) > 0.25 * _area(fb):
                    L["exitFrame"] = ta if la <= ta else L["enterFrame"]
                    done.append(f"{sid}: {L['label']} fades out under '{t['text'][:18]}' (its face was covered)")
        # 5. no empty painting at a cut: something arrives within 0.6 s
        bg = next((L for L in sc["layers"] if L["role"] == "bg"), None)
        if bg and not bg.get("builtin") and first_visible(sc) > 18:
            f0 = first_visible(sc)
            big = sorted([L for L in layers if L["enter"] != "cut"], key=lambda L: -L["h"] * L["aspect"])
            tx = [t for t in sc["texts"] if t["style"] not in NOT_COUNTED]
            if big:
                big[0]["enterFrame"] = 2
            elif tx:
                min(tx, key=lambda t: t["frame"])["frame"] = 2
            done.append(f"{sid}: first element arrives at once (painting was empty {f0 / tl['fps']:.1f} s)")
    return done


def check_more(tl):
    out, fps = [], tl["fps"]
    lb = logo_box(tl)
    for sc in tl["scenes"]:
        dur, sid = sc["dur"], sc["id"]
        def add(kind, level, msg, f=0):
            out.append({"scene": sid, "t": round((sc["from"] + f) / fps, 1), "kind": kind, "level": level, "msg": msg})
        texts = [t for t in sc["texts"] if t["style"] not in NOT_COUNTED]
        for t in texts:
            g = {_group(o) for o in texts if _visible_at(o, t["frame"], dur)}
            if len(g) > MAX_TEXTS:
                add("clutter", "error", f"{len(g)} texts on screen at once (max {MAX_TEXTS})", t["frame"]); break
        for t in sc["texts"]:
            if t["style"] not in CARDS:
                continue
            ta, te = _span_t(t, dur)
            for L in _chars(sc):
                la, le = _span_l(L, dur)
                fb = _apply(_face(L), sc)
                cx, cy = (fb[0] + fb[2]) / 2, (fb[1] + fb[3]) / 2
                if 0.04 < cx < 0.96 and 0.1 < cy < 0.88 and min(le, te) - max(la, ta) > 6:
                    add("over_face", "error", f"`{t['style']}` card covers the face of {L['label']}", max(la, ta))
        if lb:
            for L in sc["layers"]:
                if L["role"] in ("bg", "fx", "fg"):
                    continue
                if _inter(_apply(layer_box(L), sc), lb) > 0.02 * _area(lb):
                    add("logo", "error", f"{L['label']} sits on the logo", _span_l(L, dur)[0])
            for t in texts:
                b = text_box(t)
                if b and _inter(b, lb) > 0.02 * _area(lb):
                    add("logo", "error", f"text '{t['text'][:18]}' sits on the logo", t["frame"])
        bg = next((L for L in sc["layers"] if L["role"] == "bg"), None)
        if bg and not bg.get("builtin") and first_visible(sc) > 18:
            add("blank", "warn", f"painting with nothing on it for {first_visible(sc) / fps:.1f} s at the cut", 0)
    if tl["scenes"]:  # the very first frame must show a picture (no black iris start, no keyhole)
        s0 = tl["scenes"][0]
        if s0.get("mask") == "circle":
            out.append({"scene": s0["id"], "t": 0.0, "kind": "opening", "level": "error",
                        "msg": "keyhole circle on the opening: most of the frame stays black — pick another opening (planner_rules 'Opening menu')"})
    return out


if __name__ == "__main__":
    tl = json.loads((Path(sys.argv[1]) / "build" / "timeline.json").read_text(encoding="utf-8"))
    iss = check(tl)
    from collections import Counter
    print(dict(Counter(f"{i['kind']}/{i['level']}" for i in iss)))
    for i in iss:
        print(f"{i['level']:5} {i['scene']} {i['t']:6.1f}s {i['kind']:13} {i['msg']}")
