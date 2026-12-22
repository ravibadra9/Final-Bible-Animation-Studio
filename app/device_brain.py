"""Device brain (2026-12-10): picks one of the 69 engine devices L48-L128 for a sentence BY ITS MEANING.

Why: the director knew only ~30 old text styles; the 128 L devices (docs/reference/DEVICE_CATALOG.md §L-S1) were locked
but never chosen. Each engine component (engine/src/BrainDevices*.tsx) draws sample words (e.g. "ANCIENT EMPIRES")
when its fields are empty, and some draw FIXED topic words (e.g. "RED SEA PARTED"). So a device is offered only when
  1. the sentence's meaning fits it (sentence types from director.detect_types + cue words),
  2. the sentence's own words can fill EVERY field it shows (no sample text ever reaches the screen),
  3. a device with fixed words is used only when the script is about that topic (`topic`),
  4. it was not used before in this video (no repeats; `callback` devices excepted),
  5. at least GAP_S seconds passed since the last brain device (no cramming).
`stage`: "solo" = the device owns the frame (own shot, no hero, no props: zero overlap);
         "hero" = one hero may stand opposite, no props, no other text.
`off` devices need things we do not have (real portraits, video clips, channel back-catalogue) or show junk words.

Used by app/director.py (offer) and app/pro_gate.py (REGISTRY: required fields, topic, stage).
"""
from __future__ import annotations

import re

WPS = 177 / 60
GAP_S = 7.5           # seconds of speech between two brain devices (was 14.0 -> blocked too many L devices)
BASIC = {"label", "emote", "keyword", "stack", "quiet", "caption_bar", "big_word", "quote_badge", "verse_card",
         "bubble", "number", "ui", "subscribe"}

# ------------------------------------------------------------------ sentence readers
REF_RE = re.compile(r"\b((?:[1-3] )?[A-Z][a-z]+\.? \d{1,3}:\d{1,3}(?:[-–]\d{1,3})?)")
STOPW = set("""a an the and or but of to in on at for with by from as is are was were be been being it its this that these those
he she they we you i his her their our your my me him them us not no so if then than there here what who why how when where
which do does did done have has had will would can could should shall may might must just also very really even""".split())


def _words(t):
    return re.findall(r"[A-Za-z0-9'’]+", t)


LEAD = set("""a an the and or but so then also just even in on at by from that this these those it its his her their our your my
he she they we you i who which what when there here is are was were be""".split())
PRON = re.compile(r"^(he|she|they|we|you|i|it|that's|there|this|let's|if|did|do|does|was|is|are)\b", re.I)
MARK = r"(?:\b[A-E]|\bOne|\bTwo|\bThree|\bFour|\bFive|\bFirst(?:ly)?|\bSecond(?:ly)?|\bThird(?:ly)?|\bFourth|\bFinally|\bLast(?:ly)?)\s*[,:)]\s*"


def _clean(p, n=22):
    """A label a viewer can read: trimmed of leading / trailing glue words, inner 'of / in / and' kept, whole words."""
    ws = _words(p)
    while ws and ws[0].lower() in LEAD:
        ws = ws[1:]
    while ws and ws[-1].lower() in STOPW:
        ws = ws[:-1]
    out = []
    for w in ws:
        if len(" ".join(out + [w])) > n:
            break
        out.append(w)
    while out and out[-1].lower() in STOPW:
        out.pop()
    return " ".join(out).upper().strip()


def _ok(*xs):
    return all(x and len(x) >= 3 for x in xs)


def ref_of(s):
    r = s.get("ref") or ""
    m = REF_RE.search(r or s["text"])
    return (m.group(1) if m else r).strip()


def pair_of(t):
    """Two sides of a contrast: 'not X but Y', 'X versus Y', 'either X or Y', 'X or Y?'."""
    if re.search(r"[\"“”]", t):
        return None
    pats = [r"\bnot\s+(.{3,40}?),?\s+but\s+(.{3,40}?)(?:[.,;!?]|$)", r"(.{3,40}?)\s+(?:vs\.?|versus)\s+(.{3,40}?)(?:[.,;!?]|$)",
            r"\beither\s+(.{3,40}?),?\s+or\s+(.{3,40}?)(?:[.,;!?]|$)", r"\b(?:is it|was it|did he|do we)\s+(.{3,30}?)\s+or\s+(.{3,30}?)\?"]
    for p in pats:
        m = re.search(p, t, re.I)
        if m:
            a, b = _clean(m.group(1), 20), _clean(m.group(2), 20)
            if _ok(a, b) and a != b and len(m.group(1).split()) <= 7 and len(m.group(2).split()) <= 7:
                return [a, b]
    return None


def parts_of(t):
    """The parts of a REAL list, or None. Accepts: markers (A, B, C / First, Second / One, Two), a colon list,
    anaphora ('before X, before Y, before Z') or >= 2 commas of short parallel parts. Never quotes or clauses."""
    if re.search(r"[\"“”]", t) or t.strip().endswith("?"):
        return None
    if len(re.findall(MARK, t)) >= 2:
        parts = [x for x in re.split(MARK, t) if x.strip(" .,;")]
        return [x.strip(" .,;") for x in parts]
    ana = re.findall(r"\b(before|without|not|no|every|all|from|in|by)\b\s+[^,;.]+", t, re.I)
    heads = [a.lower() for a in re.findall(r"(?:^|[,;]\s*)(before|without|not|no|every|all|from|in|by)\b", t, re.I)]
    if heads and len(heads) >= 3 and len(set(heads)) == 1:
        return [x.strip(" .,;") for x in re.findall(r"(?:^|[,;]\s*)(" + heads[0] + r"\b[^,;.]+)", t, re.I)]
    if ":" in t:
        body = t.split(":", 1)[1]
    elif t.count(",") >= 2:
        body = t
    else:
        return None
    parts = [x.strip(" .!?") for x in re.split(r",|;|\band\b|\bor\b", body) if x.strip(" .!?")]
    if ":" not in t and any(len(_words(x)) > 4 for x in parts):
        return None  # plain comma lists: short parallel parts only (a sentence with commas is not a list)
    return parts


def list_of(t, lo, hi):
    parts = parts_of(t)
    if not parts:
        return None
    if any(len(_words(x)) > 6 or PRON.match(x.strip()) for x in parts):
        return None  # a clause ('he grew up in church'), not a list item
    items = [_clean(x, 22) for x in parts]
    items = [i for i in items if len(i) >= 3 and i.lower() not in NUMW]
    if lo <= len(items) <= hi and len(set(items)) == len(items) and len(items) == len(parts):
        return items
    return None


NUMW = set("one two three four five six seven eight nine ten first second third fourth last".split())


def header_of(t):
    """The thing a list is about: the words before its colon ('the Trinity: ...' -> 'THE TRINITY'), else a phrase."""
    if ":" in t:
        h = _words(t.split(":")[0])[-4:]
        arts = [i for i, w in enumerate(h) if w.lower() in ("the", "a", "an", "these", "this", "his", "our")]
        h = h[arts[-1]:] if arts else h
        c = _clean(" ".join(h), 26)
        if len(c) >= 4:
            return c
    return phrase(t)


def core_of(t):
    """The main clause left after an anaphora list ('..., the Son was already with the Father')."""
    rest = re.split(r"[,;]", t)[-1]
    c = _clean(rest, 32)
    return c if len(c) >= 6 and not re.match(r"(?i)(before|without|not|no|every)\b", rest.strip()) else ""


def years_of(t):
    m = re.search(r"\b(\d{2,4})\s+(years?|days|generations)\b", t, re.I)
    return (int(m.group(1)), m.group(2).upper()) if m else None


def split_at(t, words):
    m = re.search(r"\b(" + words + r")\b", t, re.I)
    if not m:
        return None
    a, b = _clean(t[:m.start()], 22), _clean(t[m.end():], 22)
    return [a, b] if _ok(a, b) and a != b else None


def phrase(t, n=26):
    """The first full clause, cleaned ('Strong crying and tears.' -> 'STRONG CRYING AND TEARS')."""
    for part in re.split(r"[.;:!?,]", t):
        c = _clean(part, n)
        if len(c) >= 6 and not PRON.match(part.strip()):
            return c
    return _clean(t, n)


def title_of(ctx):
    t = (ctx.get("chapter_title") or "").strip()
    t = re.sub(r"^(chapter|part)\s*\d+\s*[:.\-–]\s*", "", t, flags=re.I)
    return _clean(t.split(":")[0], 28) if t else ""


# ------------------------------------------------------------------ recipes: sentence -> fields (None = cannot fill)
def _m_pair(s):
    p = (s.get("m") or {}).get("pair") or []
    if len(p) == 2 and all(str(x).strip() for x in p):
        return [str(p[0]).upper().strip()[:22], str(p[1]).upper().strip()[:22]]
    return None


def _m_items(s, lo, hi):
    its = [str(x).upper().strip()[:22] for x in ((s.get("m") or {}).get("items") or []) if str(x).strip()]
    if lo <= len(its) <= hi and len(set(its)) == len(its):
        return its
    if len(its) > hi:
        its = its[:hi]
        if len(set(its)) == len(its):
            return its
    return None


def _m_title(s, n=26):
    t = ((s.get("m") or {}).get("title") or "").strip()
    return t.upper()[:n] if len(t) >= 3 else ""


def r_pair(s, ctx):
    p = _m_pair(s) or pair_of(s["text"])
    return {"items": p, "text": _m_title(s) or phrase(s["text"])} if p else None


def r_duel(s, ctx):
    p = _m_pair(s) or pair_of(s["text"])
    if not p:
        return None
    return {"items": p, "text": _m_title(s) or phrase(s["text"]),
            "sub": "TRUE vs FALSE" if re.search(r"\b(true|false|fake|real)\b", s["text"], re.I) else "SIDE BY SIDE",
            "defs": [p[0], "VS", p[1], "VERDICT"]}


def r_list3(s, ctx):
    it = _m_items(s, 3, 3) or list_of(s["text"], 3, 3)
    return {"items": it, "text": _m_title(s) or header_of(s["text"])} if it else None


def r_list34(s, ctx):
    it = _m_items(s, 3, 4) or list_of(s["text"], 3, 4)
    return {"items": it, "text": _m_title(s) or header_of(s["text"])} if it else None


def r_list35(s, ctx):
    it = _m_items(s, 3, 5) or list_of(s["text"], 3, 5)
    return {"items": it, "text": _m_title(s) or header_of(s["text"])} if it else None


def r_list45(s, ctx):
    it = _m_items(s, 4, 5) or list_of(s["text"], 4, 5)
    return {"items": it, "text": _m_title(s) or header_of(s["text"])} if it else None


def r_list_defs(s, ctx):
    it = _m_items(s, 3, 3) or list_of(s["text"], 3, 3)
    if not it:
        return None
    hdr = _m_title(s) or header_of(s["text"])
    return {"items": it, "defs": [], "text": hdr, "sub": hdr, "ref": ref_of(s).upper() or hdr}


def r_you(s, ctx):
    if not re.search(r"\byou(r)?\b", s["text"], re.I) or s["text"].strip().endswith("?"):
        return None
    it = _m_items(s, 2, 3) or list_of(s["text"], 2, 3)
    return {"items": ["YOU"] + it} if it else None


def r_verse(s, ctx):
    ref = ref_of(s)
    if not ref:
        return None
    body = s["text"].strip('"“” ')
    return {"text": body[:110], "ref": ref.upper(), "sub": phrase(body, 30)}


def r_verse_long(s, ctx):
    ref = ref_of(s)
    if not ref or len(_words(s["text"])) < 12:
        return None
    return {"text": ref.upper(), "sub": s["text"].strip('"“” ')[:120]}


def r_dial(s, ctx):
    if s["speaker"] in ("NARRATOR", "VERSE"):
        return None
    short_ = [c for c in re.split(r"(?<=[.!?])\s+", s["text"]) if 2 <= len(_words(c)) <= 6]
    return {"text": (short_[-1].strip(" .!").upper() if short_ else phrase(s["text"], 30))}


def r_emo(s, ctx):
    return {"text": phrase(s["text"], 30)}


def r_threat(s, ctx):
    if not re.search(r"\b(enemy|enemies|threat|danger|attack|kill|destroy|satan|devil|demons?)\b", s["text"], re.I):
        return None
    return {"text": phrase(s["text"], 24)}


def r_cage(s, ctx):
    m = re.search(r"\b(?:called|labell?ed|branded|reduced to|nothing but|merely|just|only)\s+(?:a|an)\s+([A-Za-z]{3,14})\b", s["text"], re.I)
    if not m or m.group(1).lower() in STOPW:
        return None
    return {"text": m.group(1).upper(), "sub": phrase(s["text"], 30)}


def r_boundary(s, ctx):
    if not re.search(r"\b(beyond|boundary|limit|line|crossed?|forbidden|outside)\b", s["text"], re.I):
        return None
    return {"text": phrase(s["text"], 24), "sub": "BEYOND THE LINE"}


def r_hidden(s, ctx):
    p = split_at(s["text"], r"hidden|beneath|underneath|deeper|really means|behind it")
    if not p and (s.get("m") or {}).get("type") in ("DEFINE", "CORRECTION", "CONTRAST"):
        p = _m_pair(s)
    return {"items": p} if p else None


def r_years(s, ctx):
    y = years_of(s["text"])
    if not y or y[0] < 3:
        return None
    return {"text": y[1], "fromN": 0, "to": y[0]}


def r_then_now(s, ctx):
    if not re.search(r"\b(today|now|modern|nowadays)\b", s["text"], re.I) or not re.search(
            r"\b(then|ancient|roman|rome|first century|back then|years ago|in those days|israel|bible times)\b", s["text"], re.I):
        return None
    p = _m_pair(s) or split_at(s["text"], r"today|now|nowadays|modern")
    if not p:
        return None
    return {"items": ["BACK THEN", "TODAY"], "defs": p, "text": p[1], "sub": p[0]}


def r_myth(s, ctx):
    m = s.get("m") or {}
    if re.search(r"\b(people think|many believe|most people|myth|misconception|popular|assume|we've been told|you've heard)", s["text"], re.I):
        p = _m_pair(s) or split_at(s["text"], r"but|actually|in fact|however|the truth")
        if p:
            return {"items": p, "text": p[1], "sub": "WHAT THE TEXT SAYS", "ref": ref_of(s) or "CHECK THE TEXT"}
    if m.get("type") == "CORRECTION" and len(m.get("pair") or []) == 2:
        p = _m_pair(s)
        return {"items": p, "text": p[1], "sub": "WHAT THE TEXT SAYS", "ref": ref_of(s) or "CHECK THE TEXT"}
    return None


def r_setup(s, ctx):
    if re.search(r"\b(promis|prophes|foretold|predicted)", s["text"], re.I) and re.search(r"\b(fulfil|came true|later|happened)", s["text"], re.I):
        p = _m_pair(s) or split_at(s["text"], r"fulfil\w*|came true|later|happened")
        if p:
            return {"items": ["THE SETUP", "THE PAYOFF"], "sub": " → ".join(p)}
    if (s.get("m") or {}).get("type") == "CAUSE":
        p = _m_pair(s)
        if p:
            return {"items": ["THE CAUSE", "THE EFFECT"], "sub": " → ".join(p)}
    return None


def r_word(s, ctx):
    m = re.search(r"\b(?:Hebrew|Greek|Aramaic)\b[^\"“]*?[\"“']?([A-Za-z]{3,16})[\"”']?", s["text"])
    mean = re.search(r"means? [\"“]?([\w ]{3,24})", s["text"])
    if not m or not mean or m.group(1).lower() in ("word", "the", "is", "means"):
        return None
    return {"text": m.group(1).upper(), "original": m.group(1), "translit": mean.group(1).strip().upper(),
            "items": [m.group(1).upper(), mean.group(1).strip().upper(), ref_of(s).upper() or "ROOT WORD"]}


def r_chapter(s, ctx):
    if not ctx.get("chapter_first") or not ctx.get("chapter_no") or not title_of(ctx):
        return None
    return {"text": title_of(ctx), "number": ctx["chapter_no"]}


def r_chapter_dial(s, ctx):
    if not ctx.get("chapter_first") or not ref_of(s) or not title_of(ctx):
        return None
    return {"text": title_of(ctx), "ref": ref_of(s).upper(), "sub": "SCRIPTURE ANCHOR"}


def r_takeaway(s, ctx):
    m = s.get("m") or {}
    if re.search(r"\b(so|that's why|this means|the point|remember|in short|bottom line)\b", s["text"], re.I) or m.get("type") in ("SUMMARY", "VERDICT"):
        return {"text": _m_title(s, 34) or _clean(s["text"], 34), "sub": "KEY TAKEAWAY"}
    return None


def r_items_topic(n_lo, n_hi):
    def r(s, ctx):
        it = _m_items(s, n_lo, n_hi) or list_of(s["text"], n_lo, n_hi)
        return {"items": it, "text": _m_title(s) or header_of(s["text"])} if it else None
    return r


def r_text_topic(s, ctx):
    return {"text": _m_title(s, 24) or phrase(s["text"], 24)}


def r_three(s, ctx):
    """Exactly three options / theories / views, and the sentence says so or meaning.json has 3 items."""
    it = _m_items(s, 3, 3)
    if not it:
        if not (re.search(r"\b(three|3)\b", s["text"], re.I) or len(re.findall(MARK, s["text"])) >= 2):
            return None
        it = list_of(s["text"], 3, 3)
    return {"items": it, "text": _m_title(s) or header_of(s["text"])} if it else None


def r_time3(s, ctx):
    if not re.search(r"\b(century|centuries|years?|BC|AD|era|age|generation|before|after|then|later)\b", s["text"]):
        return None
    it = _m_items(s, 3, 3) or list_of(s["text"], 3, 3)
    return {"items": it, "text": _m_title(s) or core_of(s["text"]) or header_of(s["text"])} if it else None


def r_orbit(s, ctx):
    it = _m_items(s, 3, 5) or list_of(s["text"], 3, 5)
    core = _m_title(s) or core_of(s["text"])
    return {"items": it, "text": core} if it and core else None


def r_hier(s, ctx):
    if not re.search(r"\b(rank|hierarchy|above|below|highest|lowest|greater|greatest|over them|under|first|step)\b", s["text"], re.I):
        return None
    it = _m_items(s, 3, 4) or list_of(s["text"], 3, 4)
    return {"items": it} if it else None


def r_sequence(s, ctx):
    m = s.get("m") or {}
    if not (re.search(r"\b(led to|leads to|caused|so that|which led|step|stage|journey|chain|one after another|then)\b", s["text"], re.I) or m.get("type") in ("CAUSE", "LIST", "PARALLEL")):
        return None
    it = _m_items(s, 3, 5) or list_of(s["text"], 3, 5)
    return {"items": it} if it else None


def r_codex(s, ctx):
    """Word study OR scripture verse for ParallaxCodexTunnel (L119)."""
    w = r_word(s, ctx)
    if w:
        return {"items": w["items"], "text": w["text"], "sub": w["translit"], "ref": ref_of(s).upper() or "WORD STUDY"}
    ref = ref_of(s)
    if ref:
        return {"items": [ref.upper(), _m_title(s) or phrase(s["text"], 22)], "text": _m_title(s) or phrase(s["text"], 24),
                "sub": (s.get("m") or {}).get("core", "")[:40] or "READ THE TEXT", "ref": ref.upper()}
    return None


def r_percent(s, ctx):
    vals = [int(x) for x in re.findall(r"\b(\d{1,2})\s*(?:%|percent)", s["text"])]
    it = list_of(s["text"], 3, 4)
    if len(vals) < 3 or not it or len(it) != len(vals):
        return None
    return {"items": it, "values": vals, "defs": [f"{v}%" for v in vals], "text": phrase(s["text"])}


# ------------------------------------------------------------------ the registry
# fits: sentence types (director.detect_types) the device means; any one is enough.
D = lambda **kw: kw  # noqa: E731
REGISTRY = {
    # L48-L70 (BrainDevicesL49.tsx)
    "hemisphere_split": D(L="L49", fits={"CON", "ARG", "Q"}, recipe=r_pair, stage="solo", need=["items"]),
    "horizon_arc": D(L="L50", fits={"CLAIM", "ARG", "GOD", "CON"}, recipe=r_boundary, stage="solo", need=["text", "sub"]),
    "waterline_split": D(L="L51", fits={"WORD", "CLAIM", "ARG", "CAUSE"}, recipe=r_hidden, stage="solo", need=["items"]),
    "blur_list": D(L="L58", fits={"LIST", "SUM", "ARG"}, recipe=r_list35, stage="hero", need=["items"]),
    "rail_timeline": D(L="L60", fits={"TIME", "LIST"}, recipe=r_time3, stage="solo", need=["items"]),
    "aging_tally": D(L="L61", fits={"NUM", "TIME"}, recipe=r_years, stage="solo", need=["text", "to"]),
    "rec_evidence": D(L="L64", fits={"ARG", "CLAIM", "LIST"}, recipe=r_list3, stage="solo", need=["items"]),
    "hex_trio": D(L="L48", fits={"LIST", "Q", "ARG"}, recipe=r_three, stage="solo", need=["items"]),
    "rainbow_arch": D(L="L66", fits={"GOD", "CLAIM", "SUM"}, recipe=r_text_topic, stage="solo", need=["text"],
                      topic=r"promise|covenant|rainbow"),
    "text_cage": D(L="L70", fits={"CON", "CLAIM", "ARG"}, recipe=r_cage, stage="solo", need=["text", "sub"]),
    "presence_meter": D(L="L57", fits={"GOD", "EMO", "LIST", "SUM"}, recipe=r_list3, stage="solo", need=["items"]),
    # L71-L90 (BrainDevicesL71.tsx)
    "l71_hex_callback": D(L="L71", fits={"SUM"}, recipe=r_list3, stage="solo", need=["items"], callback=True),
    "l72_halo_pill": D(L="L72", fits={"VERSE"}, recipe=r_verse, stage="hero", need=["text", "ref"]),
    "l73_you_hat_stack": D(L="L73", fits={"CTA", "SUM", "CLAIM", "EMO"}, recipe=r_you, stage="solo", need=["items"]),
    "l74_mosaic_split": D(L="L74", fits={"EMO", "ACT", "CON", "ARG"}, recipe=r_pair, stage="solo", need=["items"]),
    "l76_phase_loop": D(L="L76", fits={"SUM", "TIME", "CAUSE", "CON"}, recipe=r_pair, stage="solo", need=["items", "text"]),
    "l77_slice_triptych": D(L="L77", fits={"LIST", "CON", "PER", "CLAIM", "GOD"}, recipe=r_three, stage="solo", need=["items"]),
    "l78_speech_verse": D(L="L78", fits={"VERSE", "DIAL"}, recipe=r_verse, stage="hero", need=["text", "ref"]),
    "l79_neon_pyramid": D(L="L79", fits={"LIST", "GOD", "ARG"}, recipe=r_hier, stage="solo", need=["items"]),
    "l81_setup_payoff": D(L="L81", fits={"TIME", "CAUSE", "SUM", "CLAIM"}, recipe=r_setup, stage="solo", need=["items", "sub"]),
    "l82_serpentine_road": D(L="L82", fits={"LIST", "TIME", "PLACE", "CAUSE"}, recipe=r_sequence, stage="solo", need=["items"]),
    "l83_chiasm_board": D(L="L83", fits={"WORD", "LIST", "ARG", "SUM"}, recipe=r_list45, stage="solo", need=["items", "text"]),
    "l84_spotlight_numeral": D(L="L84", fits=None, recipe=r_chapter, stage="solo", need=["text", "number"]),
    "l85_chamfer_ticker": D(L="L85", fits={"SUM", "CAUSE", "CLAIM", "ARG"}, recipe=r_takeaway, stage="hero", need=["text", "sub"]),
    "l86_tri_arch_portal": D(L="L86", fits={"Q", "LIST", "ARG"}, recipe=r_three, stage="solo", need=["items"]),
    "l88_orbital_core": D(L="L88", fits={"LIST", "ARG", "SUM", "GOD", "TIME", "CLAIM"}, recipe=r_orbit, stage="solo", need=["items", "text"]),
    "l89_dark_checklist": D(L="L89", fits={"LIST", "SUM", "ARG"}, recipe=r_list45, stage="hero", need=["items", "text"]),
    "l90_venn_montage": D(L="L90", fits={"LIST", "SUM"}, recipe=r_pair, stage="solo", need=["items", "text"],
                          topic=r"(gospels?|acts|letters|epistles).*(new testament)|physical.*spiritual"),
    # L91-L102 (BrainDevicesL91.tsx)
    "l91_sunburst_stack": D(L="L91", fits={"NUM", "LIST"}, recipe=r_percent, stage="solo", need=["items", "values", "defs"]),
    "l92_green_inventory_scan": D(L="L92", fits={"LIST", "OBJ", "CLAIM"}, recipe=r_list34, stage="solo", need=["items"]),
    "l93_proof_waterfall_morph": D(L="L93", fits={"WORD"}, recipe=r_word, stage="solo", need=["items", "original", "translit"]),
    "l94_threat_scale_echo": D(L="L94", fits={"LIST", "ARG", "EMO", "CAUSE"}, recipe=r_list3, stage="solo", need=["items"]),
    "l95_phone_tick_lineage": D(L="L95", fits={"NUM", "LIST", "TIME", "SUM"}, recipe=r_items_topic(4, 6), stage="solo", need=["items"]),
    "l96_ophanim_mono_coat": D(L="L96", fits={"GOD"}, recipe=r_text_topic, stage="solo", need=["text"],
                               topic=r"knows everything|all-knowing|omniscien|sees everything|past.*future"),
    "l98_dark_icon_tempt_grid": D(L="L98", fits={"LIST", "ACT"}, recipe=r_list3, stage="solo", need=["items"],
                                  topic=r"wilderness|tempt|forty days|40 days"),
    "l99_comic_aura_switchback": D(L="L99", fits={"EMO", "ACT"}, recipe=r_text_topic, stage="solo", need=[],
                                   topic=r"courage|endur|steadfast|never gave up"),
    "l101_tricolor_prophetic_ribbons": D(L="L101", fits={"TIME", "LIST", "CAUSE", "SUM"}, recipe=r_list_defs, stage="solo", need=["items", "text"]),
    # L103-L118 (BrainDevicesL103.tsx)
    "l104_giant_finger_miracles": D(L="L104", fits={"GOD", "LIST", "ACT"}, recipe=r_text_topic, stage="solo", need=["text"],
                                    topic=r"red sea.*(bush|manna)|(bush|manna).*red sea"),
    "l105_handshake_angel_flank": D(L="L105", fits={"GOD", "LIST"}, recipe=r_text_topic, stage="solo", need=["text"],
                                    topic=r"covenant.*(bless|strength)|(hand|arm) of (god|the lord)"),
    "l106_dim_word_swarm": D(L="L106", fits={"WORD", "CLAIM"}, recipe=r_text_topic, stage="solo", need=[], topic=r"\bperish"),
    "l107_map_walk_citation": D(L="L107", fits={"PLACE", "TIME"}, recipe=r_verse, stage="solo", need=["text"],
                                topic=r"troas|philippi|berea|athens"),
    "l108_whiteboard_flight": D(L="L108", fits={"LIST", "ARG", "SUM"}, recipe=r_list_defs, stage="solo", need=["items", "text", "sub", "ref"]),
    "l109_rose_mono_spirit_trio": D(L="L109", fits={"GOD", "PER"}, recipe=r_text_topic, stage="solo", need=["text"], topic=r"transfigur"),
    "l110_watch_quad_braid": D(L="L110", fits={"TIME", "LIST", "CAUSE"}, recipe=r_items_topic(4, 4), stage="solo", need=["items"]),
    "l111_parable_cross_parade": D(L="L111", fits={"LIST", "SUM", "CLAIM"}, recipe=r_items_topic(3, 4), stage="solo", need=["items"]),
    "l112_center_duel_pedestals": D(L="L112", fits={"CON", "ARG"}, recipe=r_duel, stage="solo", need=["items", "defs", "text", "sub"]),
    "l113_spotlight_freq_duel": D(L="L113", fits={"CON", "GOD"}, recipe=r_text_topic, stage="solo", need=[],
                                  topic=r"fear god.*(afraid|fear not)|(afraid|fear not).*fear god"),
    "l114_strike_shields_lightning": D(L="L114", fits={"LIST", "ARG"}, recipe=r_text_topic, stage="solo", need=[],
                                       topic=r"ten commandments|free will"),
    "l115_retention_distance_shorts": D(L="L115", fits={"NUM", "PLACE", "CON"}, recipe=r_text_topic, stage="solo", need=["text"],
                                        topic=r"\b\d+\s+(?:miles?|years?|days?|centuries)\b|distance|far from|gap"),
    "l116_hebrew_virtue_halo": D(L="L116", fits={"WORD", "EMO"}, recipe=r_text_topic, stage="solo", need=["text"],
                                 topic=r"mishnah|humility.*(submi|bow)"),
    "l117_hyssop_hue_strobe": D(L="L117", fits={"OBJ", "VERSE"}, recipe=r_text_topic, stage="solo", need=["text"], topic=r"hyssop"),
    "l118_silhouette_threat_arrows": D(L="L118", fits={"EMO", "ACT", "CON"}, recipe=r_threat, stage="solo", need=["text"]),
    # L119-L128 studio originals (BrainDevicesSig.tsx)
    "l119_parallax_codex_tunnel": D(L="L119", fits={"WORD", "VERSE"}, recipe=r_codex, stage="solo", need=["items", "text"]),
    "l120_word_symbol_morph": D(L="L120", fits={"WORD", "GOD"}, recipe=r_text_topic, stage="solo", need=["text"],
                                topic=r"redeem.*cross|cross.*redeem"),
    "l121_temporal_mirror_wipe": D(L="L121", fits={"CON", "CLAIM", "TIME"}, recipe=r_then_now, stage="solo", need=["items", "defs"]),
    "l122_scripture_pulse_ekg": D(L="L122", fits={"EMO"}, recipe=r_emo, stage="hero", need=["text"]),
    "l123_celestial_astrolabe_dial": D(L="L123", fits=None, recipe=r_chapter_dial, stage="solo", need=["text", "ref", "sub"]),
    "l124_optical_verse_magnifier": D(L="L124", fits={"VERSE"}, recipe=r_verse_long, stage="solo", need=["text", "sub"]),
    "l125_prophecy_domino_chain": D(L="L125", fits={"CAUSE", "LIST", "TIME"}, recipe=r_sequence, stage="solo", need=["items"]),
    "l126_voice_harmonic_halo": D(L="L126", fits={"DIAL"}, recipe=r_dial, stage="hero", need=["text"]),
    "l127_blueprint_pop_temple": D(L="L127", fits={"PLACE", "OBJ", "LIST"}, recipe=r_items_topic(3, 3), stage="solo", need=["items", "text"],
                                   topic=r"temple|tabernacle|ark|holy|church|sanctuary|house|altar"),
    "l128_ink_wash_myth_dissolve": D(L="L128", fits={"CON", "ARG", "CLAIM"}, recipe=r_myth, stage="solo", need=["items", "text", "sub", "ref"]),
    # off: need real portraits / documentary clips / channel back-catalogue, or draw fixed junk words
    "l75_halo_wreath": D(L="L75", off="draws fixed 'PHASE #8 HEAVEN / PHASE #1 EDEN' words"),
    "l80_puppeteer_globe": D(L="L80", off="draws a fixed '20 YEARS' label"),
    "l87_scholar_gallery": D(L="L87", off="needs real archival portraits"),
    "l97_doc_clip_court_bench": D(L="L97", off="needs a real documentary clip"),
    "l100_virtue_badge_kw_outro": D(L="L100", off="draws fixed 'MOST VIEWED NEXT / 3-Month Deep Study' words"),
    "l102_selfref_debate_header": D(L="L102", off="draws a fixed hell-debate question list"),
    "l103_chapter_staircase": D(L="L103", off="draws fixed 'CH 1 · Adopted In Christ' text"),
}
for _k, _v in REGISTRY.items():
    _v.setdefault("topic", None)
    _v.setdefault("callback", False)
    _v["style"] = _k


def topic_hit(topic, low):
    """Topic words match whole words only ('ark' must not hit 'darkness')."""
    return re.search(r"\b(?:" + topic + r")", low) is not None


def usable():
    return {k: v for k, v in REGISTRY.items() if not v.get("off")}


class Brain:
    """Offers at most one brain device per sentence; remembers what was used (no repeats, no cramming)."""

    def __init__(self, script_text: str):
        self.used = set()
        self.last_t = -99.0
        self.script_low = script_text.lower()
        self.log = []

    def offer(self, s, types, t_sec, ctx):
        """s: script sentence; types: detect_types(); t_sec: start time; ctx: chapter_first/chapter_no/chapter_title/k."""
        if ctx.get("k", 0) == 0 or t_sec - self.last_t < GAP_S:
            return None
        if s.get("cues") and any(str(c).startswith(("[[CHOICE", "[[RECAP", "[[COMPARE")) for c in s["cues"]):
            return None  # the script asked for one of our signature cards: keep it
        low = s["text"].lower()
        best = None
        for style, d in usable().items():
            if style in self.used:  # every brain device once a video (owner: no repeats)
                continue
            chapter_dev = d["fits"] is None
            if chapter_dev and not ctx.get("chapter_first"):
                continue
            if not chapter_dev and not (set(types) & d["fits"]):
                continue
            if d["topic"] and not topic_hit(d["topic"], low):
                continue
            try:
                fields = d["recipe"](s, ctx)
            except Exception:  # noqa: BLE001
                fields = None
            if not fields or any(not fields.get(f) and fields.get(f) != 0 for f in d["need"]):
                continue
            score = (3 if d["topic"] else 0) + (2 if types and types[0] in (d["fits"] or set()) else 0) + (2 if chapter_dev else 0)
            if best is None or score > best[0]:
                best = (score, style, fields)
        if not best:
            return None
        _, style, fields = best
        self.used.add(style)
        self.last_t = t_sec
        d = REGISTRY[style]
        blk = dict({"style": style, "at_word": 0, "brain": d["L"], "stage": d["stage"]}, **fields)
        self.log.append((ctx.get("k"), style, d["L"], s["text"][:70]))
        return blk


def check_block(tb, scene_text=""):
    """Errors for one text block that uses a brain device (used by pro_gate)."""
    d = REGISTRY.get(tb.get("style"))
    if not d:
        return []
    if d.get("off"):
        return [f"{tb['style']} ({d['L']}) is switched off: {d['off']}"]
    errs = []
    for f in d["need"]:
        v = tb.get(f)
        if v is None or v == "" or v == []:
            errs.append(f"{tb['style']} ({d['L']}) has no '{f}': the engine would show its sample words")
    if d["topic"] and not topic_hit(d["topic"], scene_text.lower()):
        errs.append(f"{tb['style']} ({d['L']}) draws fixed topic words but this sentence is not about /{d['topic']}/")
    return errs


# ------------------------------------------------------------------ more drawable props (more image prompts)
# Concrete things a viewer can SEE. Words already in data/vg/lexicon.json objects win; these add new bespoke props.
CONCRETE = """altar anchor apple arrow axe bag banner barley basket beard bed bell blanket boat bone bones bottle bow bowl
box bracelet branch bread brick bridge bucket bull bush camel candle candlestick cart chain chair chariot cheese
chest cloak cloud coat coin coins column cord crown cup curtain dagger donkey door dove dragon drum dust eagle egg
eye fig figs fire fish flag flame flask flower flute fruit gate gem goat gold grain grapes hammer harp hat helmet
hook horn horse house incense jar jewel key knife ladder lamb lamp lantern leaf letter lily lion loaf locust locusts
map mask mirror money moon nail nails necklace needle net oar oil olive ox palm pearl pen pig pillar pillow plow
pot purse ram raven ring robe rock rod roof rope rose sack sail salt sandal sandals scale scales scroll seed seeds
serpent sheep shield ship sickle silver skull snake spear staff star stone stones sun sword table tablet tablets
tent thorn thorns throne tomb torch tower tree trumpet tunic veil vine wall water whale wheat wheel wine wing
wings wolf wood yoke book books phone clock candle crown""".split()


# ------------------------------------------------------------------ last pass (after retention / editor passes)
SWAP = ["quiet", "keyword", "stack"]
ESSENTIAL = {"ui", "subscribe", "choice", "recap", "guess", "golden_thread", "myth_bible", "compare", "artifact", "clock", "map_inset"}


def finish(plan):
    """Run LAST on the plan (director main, after retention + editor_pass):
    1. a brain-device scene keeps only its device: later passes' texts (engagement ui, signature cards) move to the
       next scene without a device; labels / emotes there are dropped (zero overlap);
    2. no main text device twice in a row: the second one becomes a different basic device (verse_card -> quote_badge).
    Returns a list of what changed."""
    sc, log = plan["scenes"], []
    is_brain = lambda s: any(t["style"] in REGISTRY for t in s.get("text_blocks", []))  # noqa: E731
    for i, s in enumerate(sc):
        if not is_brain(s):
            continue
        keep = [t for t in s["text_blocks"] if t["style"] in REGISTRY][:1]
        extra = [t for t in s["text_blocks"] if t not in keep and t["style"] in ESSENTIAL]
        s["text_blocks"] = keep
        for t in extra:  # engagement asks / our signature cards move to the next calm scene; other extras are dropped
            nxt = next((x for x in sc[i + 1:i + 4] if not is_brain(x)
                        and len([y for y in x["text_blocks"] if y["style"] not in ("label",)]) <= 1), None)
            if nxt is None:
                log.append(f"{s['id']}: dropped {t['style']} (no calm scene near)")
                continue
            nxt["text_blocks"] = [y for y in nxt["text_blocks"] if y["style"] != "emote"] + [dict(t, at_word=0)]
            log.append(f"{s['id']}: moved {t['style']} to {nxt['id']}")
    # a pinned top question bar (retention) never shares the top band with a small top item ('?' bubble, date stamp)
    TOP = ("emote", "date_stamp")
    shots, cur = [], None
    for s in sc:
        if not s.get("cont"):
            cur = []
            shots.append(cur)
        cur.append(s)
    for shot in shots:
        bars = [i for i, s in enumerate(shot) if any(t["style"] == "caption_bar" and t.get("edge", "top") == "top" for t in s["text_blocks"])]
        if not bars:
            continue
        for i, s in enumerate(shot[:bars[-1] + 1]):
            for t in list(s["text_blocks"]):
                if t["style"] not in TOP or (t.get("y") or 0.1) > 0.25:
                    continue
                if i in bars:
                    s["text_blocks"].remove(t)
                    log.append(f"{s['id']}: dropped {t['style']} under the top question bar")
                else:
                    w = _words(s["text"])
                    t["exit"] = {"type": "fade", "at_word": max(0, len(w) - 1)}
                    log.append(f"{s['id']}: {t['style']} leaves before the top question bar")

    def main_of(s):
        return next((t for t in s.get("text_blocks", []) if t["style"] not in ("label", "emote")), None)
    for i in range(1, len(sc)):
        a, b = main_of(sc[i - 1]), main_of(sc[i])
        if not a or not b or a["style"] != b["style"] or b["style"] in REGISTRY:
            continue
        nxt = main_of(sc[i + 1]) if i + 1 < len(sc) else None
        old = b["style"]
        if old == "verse_card":
            b["style"] = "quote_badge"
            b["text"] = (b.get("text") or "")[:60]
            b.setdefault("rot", -3)
        elif old in BASIC or old in ("quote_badge",):
            new = next((x for x in SWAP if x != old and (not nxt or x != nxt["style"])), "quiet")
            b["style"] = new
            if old == "caption_bar":
                b.pop("edge", None)
                b.update(x=0.62, y=0.22, text=(b.get("text") or "")[:28])
        else:
            continue
        log.append(f"{sc[i]['id']}: {old} -> {b['style']} (no repeat)")
    return log


# ------------------------------------------------------------------ abstract word -> drawable symbol (more DIFFERENT props)
# Theology scripts name few objects. Each idea gets ONE clear symbol (ink-style prop), so a held shot can show what the
# sentence means instead of the same praying hands again. word stem -> (prop name, what to draw)
CONCEPTS = {
    "time": ("hourglass", "an hourglass with falling sand"), "eternal": ("infinity-loop", "a golden infinity loop of light"),
    "forever": ("infinity-loop", "a golden infinity loop of light"), "trinity": ("light-triangle", "a triangle of three joined light rings"),
    "relationship": ("joined-hands", "two hands clasped together"), "human": ("footprints", "a pair of dusty footprints"),
    "body": ("human-silhouette", "a simple human silhouette outline"), "mind": ("brain", "a glowing human brain"),
    "weak": ("broken-staff", "a cracked wooden staff"), "tears": ("tear-drop", "one large tear drop"),
    "cry": ("tear-drop", "one large tear drop"), "dark": ("storm-cloud", "a dark storm cloud"),
    "morning": ("sunrise", "a sun rising over a hill"), "dawn": ("sunrise", "a sun rising over a hill"),
    "name": ("wax-seal", "a red wax seal with a stamped mark"), "voice": ("sound-waves", "curved sound waves from a mouth"),
    "word": ("quill", "a feather quill over ink"), "begin": ("seed-sprout", "a seed sprouting two leaves"),
    "life": ("seed-sprout", "a seed sprouting two leaves"), "death": ("wilted-flower", "a wilted flower"),
    "sin": ("chain", "a heavy iron chain"), "free": ("broken-chain", "a snapped iron chain"),
    "power": ("lightning-bolt", "a lightning bolt"), "strong": ("lightning-bolt", "a lightning bolt"),
    "truth": ("lamp-light", "a lit oil lamp shining"), "lie": ("cracked-mask", "a cracked theatre mask"),
    "trap": ("snare", "a rope snare trap"), "question": ("question-scroll", "a scroll with a big question mark"),
    "answer": ("key-light", "a glowing key"), "clue": ("magnifying-glass", "a magnifying glass"),
    "proof": ("magnifying-glass", "a magnifying glass"), "evidence": ("evidence-box", "an open evidence box"),
    "love": ("heart-glow", "a glowing red heart"), "fear": ("shaking-candle", "a candle flame bending in wind"),
    "faith": ("mustard-seed", "a tiny mustard seed in a palm"), "hope": ("anchor", "a ship anchor"),
    "peace": ("dove-olive", "a dove holding an olive leaf"), "obey": ("bowed-head", "a bowed head silhouette"),
    "will": ("crossroads", "a crossroads signpost"), "choice": ("crossroads", "a crossroads signpost"),
    "king": ("royal-crown", "a golden crown"), "royal": ("royal-crown", "a golden crown"), "son": ("royal-signet", "a royal signet ring"),
    "father": ("father-chair", "a carved father's chair"), "spirit": ("wind-swirl", "a swirl of wind with light"),
    "heaven": ("open-sky", "clouds parting with light"), "earth": ("earth-globe-small", "a small earth globe"),
    "star": ("star", "a bright star"), "student": ("backpack", "a student backpack"), "church": ("church-pew", "a wooden church pew"),
    "university": ("lecture-desk", "a lecture desk with books"), "argument": ("debate-podium", "a debate podium"),
    "doubt": ("fog-cloud", "a grey fog cloud"), "believe": ("open-door", "an open door with light"),
    "prayer": ("prayer-mat", "a woven prayer mat"), "pray": ("incense-smoke", "rising incense smoke"),
    "sorrow": ("broken-pot", "a broken clay pot"), "blood": ("blood-drops", "three red drops"), "cup": ("cup", "a clay cup"),
    "forgive": ("open-hands", "two open hands"), "cross": ("wooden-cross", "a rough wooden cross"),
    "glory": ("light-rays", "golden light rays"), "humble": ("towel-basin", "a towel and water basin"),
    "servant": ("towel-basin", "a towel and water basin"), "contradiction": ("split-coin", "a coin split in two"),
    "mystery": ("locked-box", "a locked wooden box"), "secret": ("locked-box", "a locked wooden box"),
    "history": ("old-scroll", "an old rolled scroll"), "promise": ("rainbow-arc", "a small rainbow arc"),
    "law": ("stone-tablets", "two stone tablets"), "judge": ("gavel", "a wooden gavel"), "army": ("army-banner", "a war banner"),
}


def concepts_in(text, have=()):
    """(prop dict, anchor word) for ideas in the sentence that have a symbol; skips ids in `have`."""
    out, seen = [], set(have)
    for w in _words(text):
        lw = w.lower()
        for stem_, (name, draw) in CONCEPTS.items():
            if lw.startswith(stem_) and f"pr-{name}-01" not in seen:
                seen.add(f"pr-{name}-01")
                out.append(({"id": f"pr-{name}-01", "words": [stem_], "draw": draw, "accent": "", "real_height": 0.2}, w))
                break
    return out


# ------------------------------------------------------------------ doc: python -I app/device_brain.py --doc
def write_doc(path):
    import json as _json
    from pathlib import Path as _P
    root = _P(__file__).resolve().parent.parent
    g = _json.loads((root / "data" / "visual_grammar.json").read_text(encoding="utf-8"))
    names = {d["id"]: d["name"] for d in g.get("locked_devices_l", [])}
    eng = {d["L"] for d in REGISTRY.values()}
    rows = []
    for st, d in sorted(REGISTRY.items(), key=lambda kv: int(kv[1]["L"][1:])):
        if d.get("off"):
            rows.append(f"| {d['L']} | {names.get(d['L'], '')} | `{st}` | OFF | — | {d['off']} |")
            continue
        fits = "chapter start" if d["fits"] is None else ", ".join(sorted(d["fits"]))
        rows.append(f"| {d['L']} | {names.get(d['L'], '')} | `{st}` | {d['stage']} | {fits} | "
                    f"{'topic: `' + d['topic'] + '`' if d['topic'] else 'any topic'}; needs {', '.join(d['need']) or '—'} |")
    no_engine = [f"{i} {n}" for i, n in names.items() if i not in eng]
    txt = f"""# Device Brain — which L device fits which sentence (generated: `python -I app/device_brain.py --doc`)

All 128 L devices are LOCKED in `docs/reference/DEVICE_CATALOG.md` (§L, L2-L4, S1) and `data/visual_grammar.json`
(`locked_devices_l`). This table is how the director USES the ones the engine can draw (`engine/src/BrainDevices*.tsx`).
The director (`app/director.py`) asks `app/device_brain.py` for every sentence; a device is chosen only when
the sentence MEANS it (sentence type), its own words fill every field (no engine sample text), a topic device only
on its topic, never twice a video, at least {GAP_S:.0f} s after the last one. `app/pro_gate.py` fails any plan that breaks this.

Stage: **solo** = the device owns its own shot (no person, no props, no other text — zero overlap);
**hero** = one person may stand opposite, no props, no other text. Sentence types: see `docs/VISUAL_GRAMMAR.md`.

| L | Name | engine style | stage | sentence types it means | when / needs |
|---|---|---|---|---|---|
""" + "\n".join(rows) + f"""

## Meaning grammar — every other sentence (owner 2026-12-10: "never a picture just to fill space")
`meaning_of()` reads the sentence; `meaning_options()` gives its device + siblings that say the same thing (so the
no-repeat rule picks a sibling, never a filler title). Grammar devices may return in a video, never within
{GRAMMAR_GAP} main devices. Story shots with a Bible character on screen get NO title (the picture tells it).

| Meaning | Example | Device → siblings |
|---|---|---|
| YEAR | "In 586 BC …" | `year_slam` → `date_stamp` |
| CORRECTION | "not X but Y", "That's not X. That's Y" | `word_swap` → `equation` ≠ → `stack` |
| VERDICT | "That's not acting." | `stamp` |
| CAUSE | "… because …", "that's why" | `branch` → `stack` (X → Y) |
| DEFINE | "Abba means Father", "X is not Y" | `equation` → `dict` |
| POINT | "Number one is …", "Clue number three." | `number` → `stack` |
| OPTIONS | "A, … B, … C, …" | `checklist` → `numbered` → `stack` |
| PARALLEL | "Same God. Real relationship." | `stack` built line by line → `checklist` |
| QUOTE | Paul calls the law "our tutor …" | `quote_badge` → `bubble` |
| WHEN | "Last week, …", "Back in the canteen" | `date_stamp` |
| ASK | "Type one if …", "type Amen" | `number` (what to type) / `stamp` AMEN (the prompt itself: app/retention.py) |
| EVIDENCE | claim with a Bible reference | `evidence` |
| plain claim | — | keyword / stack titled with the IDEA whose symbol prop is on screen (`idea_title`) |

Filler icons (?, ✗, ✓, ♥, →, number tiles) appear only on a word that means them (`director.FILLER_TRIG`, `IDIOMS`).
Coverage check (`coverage()`, in `app/pro_gate.py`): generic titles ≤ 20 % of sentences; every device must have a
size box in `app/layout.py text_box` (else overlaps could not be caught).

## L devices with no engine component (composition / camera / layout locks — used by the editor rules, not by this picker)
{len(no_engine)} devices: """ + "; ".join(no_engine) + """.
They are applied as composition rules (`data/visual_grammar.json` `editor_brain_rules`, `docs/VISUAL_GRAMMAR.md`), e.g.
silhouette hook, rack focus, foreground crowd, pose swap. To make one pickable: build its component in
`engine/src/BrainDevices*.tsx`, add a `case` in `engine/src/Text.tsx`, then a REGISTRY entry here.

## Add a new device (any agent)
1. Engine component + `case "<style>"` in `engine/src/Text.tsx` (+ the style in `app/planfile.py` TEXT_STYLES, `app/layout.py` FULLFRAME).
2. REGISTRY entry: `L`, `fits` (sentence types), `recipe` (fills fields from the sentence or returns None), `stage`,
   `need` (fields the component shows sample text for when empty), `topic` if it draws fixed words.
3. `python -I app/device_brain.py --doc`, then re-run a test script: `app/pro_gate.py` must PASS.
"""
    _P(path).write_text(txt, encoding="utf-8")
    return len(rows), len(no_engine)



# ------------------------------------------------------------------ meaning grammar (2026-12-10, owner: "every sentence gets
# the visual that matches its meaning — a list becomes a list device, a contrast a split screen, a verse a Bible page").
# GRAMMAR devices are the channel's visual vocabulary: they may come back in a video (like the references do) but never
# within 4 main devices of each other. Showpiece devices (L devices, signature cards) stay once a video.
GRAMMAR_DEVICES = {"year_slam", "word_swap", "stamp", "branch", "equation", "evidence", "verse_card", "number", "count_tiles",
                   "word_study", "dict", "bubble", "checklist", "numbered", "date_stamp", "quote_badge", "ui"}
# Extra rich non-L template devices (each used at most 1x per video via pro_gate cap=1 / editor_pass)
MEANING_STYLES = GRAMMAR_DEVICES | {"stack", "sticky", "pyramid", "orbit", "reasons", "split", "document", "timeline",
                                    "typewriter", "badge", "pause", "shape", "shelf", "bars", "measure", "distance", "ruler",
                                    "progress", "quote_badge", "ui", "subscribe", "date_stamp", "mascot", "choice",
                                    "recap", "guess", "golden_thread", "myth_bible", "compare", "artifact", "clock",
                                    "map_inset", "morph", "pov", "hidden_lamp"}
ORD = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7", "first": "1", "second": "2",
       "third": "3", "fourth": "4", "fifth": "5"}
TIME_START = re.compile(r"^\s*(last (?:week|night|year|month|friday|sunday)|back (?:in|at) [\w ]{3,20}?|that (?:night|day|morning)|"
                        r"the same night|the next (?:day|morning)|years later|centuries later|\w+ (?:thousand|hundred) years ago|"
                        r"(?:in|at) (?:the )?(?:morning|evening|dawn|midnight)|it's past midnight|then at the \w+ hour)\b", re.I)
GRAMMAR_GAP = 3  # same window as the editor-variety check
CAUSE_RE = re.compile(r"\b(because|so that|therefore|that's why|which is why|this is why|led to|leads to|as a result|which means)\b", re.I)
VERDICT_WORDS = r"proof|proven|true|false|exactly|guilty|innocent|impossible|finished|confirmed|real|wrong|lie"


def meaning_of(s, types):
    """The finer meaning of a sentence (for the visual and for the coverage check)."""
    t = s["text"]
    if re.search(r"\b(type|comment)\b.{0,40}\b(one|two|three|amen|yes|no|[ABC])\b|\bcomment below\b|\btell me below\b", t, re.I):
        return "ASK"
    if re.match(r"^\s*((?:clue|reason|point|step|mark)\s+)?(number\s+(one|two|three|four|five|six|seven)|(first|second|third|fourth|fifth)(ly)?|(one|two|three|four|five))\s*[,:]?\s+(is\s+)?", t, re.I) \
            and not re.match(r"^\s*(one|two|three) (of|more|day|night|man|god)\b", t, re.I):
        return "POINT"
    if len(re.findall(MARK, t)) >= 2:
        return "OPTIONS"
    if re.search(r"[\"“]([^\"”]{8,60})[\"”]", t) and (types or [""])[0] not in ("VERSE", "DIAL"):
        return "QUOTE"
    if TIME_START.match(t):
        return "WHEN"
    frags = [f for f in re.split(r"(?<=[.!])\s+", t.strip()) if f]
    if 2 <= len(frags) <= 3 and all(1 <= len(_words(f)) <= 5 for f in frags):
        return "PARALLEL"
    if re.search(r"\b(that's not|it's not|this is not|wasn't|isn't)\s+([^.]{2,30})\.\s+(that's|it's|this is|it was|he's)\s+([^.]{2,30})", t, re.I):
        return "CORRECTION"
    if re.search(r"\b\d{3,4}\s*(BC|AD|B\.C\.|A\.D\.)\b|\bin (the year )?\d{4}\b", t):
        return "YEAR"
    if re.search(r"\bnot\s+.{2,30}?,?\s+but\s+", t, re.I) or re.search(r"\b(isn't|wasn't|is not|was not)\s+\w+.{0,20}[,;—-]\s*(it's|it was|he's|he was)\b", t, re.I):
        return "CORRECTION"
    if re.search(r"\b(that's not|this is not|it's not|that is not|this isn't|that isn't)\s+[a-z]+\.?$", t.strip(), re.I) \
            or re.search(r"^\s*(" + VERDICT_WORDS + r")[.!]", t, re.I):
        return "VERDICT"
    if CAUSE_RE.search(t) and len(_words(t)) >= 7:
        return "CAUSE"
    if re.search(r"\b(means|is called|equals)\b", t, re.I) or re.search(r"\b\w{3,}\s+(is not|isn't)\s+\w{3,}", t, re.I):
        return "DEFINE"
    if types and types[0] == "VERSE":
        return "VERSE"
    if t.strip().endswith("?"):
        return "QUESTION"
    if ref_of(s):
        return "EVIDENCE"
    return types[0] if types else "CLAIM"


def meaning_visual(s, types, pos):
    """A grammar device for the sentence's meaning, or None (the director then uses its own branches).
    pos: tx, ty (text spot opposite the hero)."""
    t, m = s["text"], meaning_of(s, types)
    tx, ty = pos["tx"], pos["ty"]
    if m == "YEAR":
        y = re.search(r"\b(\d{3,4})\s*(BC|AD|B\.C\.|A\.D\.)?", t)
        if not y:
            return None
        era = (y.group(2) or "").replace(".", "")
        return {"style": "year_slam", "text": f"{y.group(1)} {era}".strip(), "sub": phrase(t.replace(y.group(0), ""), 24),
                "size": "s", "at_word": y.group(1), "x": tx, "y": 0.34}
    if m == "CORRECTION":
        mm = re.search(r"\b(?:that's not|it's not|this is not|wasn't|isn't)\s+([^.]{2,30})\.\s+(?:that's|it's|this is|it was|he's)\s+([^.]{2,30})", t, re.I) or \
            re.search(r"\bnot\s+(.{2,30}?),?\s+but\s+(.{2,30}?)(?:[.,;!?]|$)", t, re.I) or \
            re.search(r"\b(?:isn't|wasn't|is not|was not)\s+(.{2,24}?)[,;—-]\s*(?:it's|it was|he's|he was)\s+(.{2,24}?)(?:[.,;!?]|$)", t, re.I)
        if not mm:
            return None
        a, b = _clean(mm.group(1), 18), _clean(mm.group(2), 18)
        if not _ok(a, b):
            return None
        bw = [w for w in _words(mm.group(2)) if w.lower() not in STOPW] or _words(mm.group(2))
        aw = [w for w in _words(mm.group(1)) if w.lower() not in STOPW] or _words(mm.group(1))
        return {"style": "word_swap", "text": a, "strike_to": b, "item_words": bw[:1], "size": "s",
                "at_word": aw[0], "x": tx, "y": 0.3}
    if m == "VERDICT":
        mm = re.search(r"\b(?:that's not|this is not|it's not|that is not|this isn't|that isn't)\s+([a-z]+)", t, re.I)
        word = ("NOT " + mm.group(1).upper()) if mm else re.match(r"\s*(\w+)", t).group(1).upper()
        if len(word) > 14:
            return None
        return {"style": "stamp", "text": word, "tone": "red", "rot": -12, "size": "s", "at_word": _words(t)[-1], "x": tx, "y": 0.3}
    if m == "CAUSE":
        mm = CAUSE_RE.search(t)
        a, b = phrase(t[:mm.start()], 20), phrase(t[mm.end():], 20)
        if not _ok(a, b) or a == b:
            return None
        return {"style": "branch", "text": a, "items": [b], "at_word": mm.group(1).split()[0], "x": tx, "y": 0.5}
    if m == "DEFINE":
        mm = re.search(r"([\w' ]{3,30}?)\s+(means|is called|equals)\s+(.{3,30}?)(?:[.,;!?]|$)", t, re.I)
        neg = None if mm else re.search(r"\b([\w']{3,}(?:\s[\w']{3,})?)\s+(is not|isn't)\s+([\w' ]{3,24}?)(?:[.,;!?]|$)", t, re.I)
        g = mm or neg
        if not g:
            return None
        a, b = _clean(g.group(1), 16), _clean(g.group(3), 18)
        if not _ok(a, b):
            return None
        return {"style": "equation", "text": a, "shape": "≠" if neg else "=", "items": [b], "at_word": g.group(2).split()[0],
                "x": tx, "y": ty}
    if m == "ASK":  # show WHAT to type (the engagement prompt itself is placed by app/retention.py, spaced >= 60 s)
        opt = re.search(r"\b(?:type|comment)\s+(one|two|three|amen|yes|no|[ABC])\b", t, re.I)
        if not opt:
            return None
        o = opt.group(1).lower()
        if o in ORD:
            cond = re.search(r"\bif\s+(.+)$", t, re.I)
            return {"style": "number", "text": ORD[o], "sub": phrase(cond.group(1), 26).lower() if cond else "type it below",
                    "at_word": opt.group(1), "x": tx, "y": 0.34}
        return {"style": "stamp", "text": o.upper() if o != "no" else "YES OR NO", "tone": "red", "rot": -10, "size": "s",
                "at_word": opt.group(1), "x": tx, "y": 0.3}
    if m == "POINT":
        mm = re.match(r"^\s*(?:(?:clue|reason|point|step|mark)\s+)?(?:number\s+)?(\w+?)(?:ly)?\s*[,:.]?\s+(?:is\s+)?(.+)$", t, re.I)
        n = ORD.get(mm.group(1).lower()) if mm else None
        if not n:
            return None
        return {"style": "number", "text": n, "sub": phrase(mm.group(2), 26).lower(), "at_word": 0, "x": tx, "y": 0.34}
    if m == "OPTIONS":
        parts = parts_of(t.split("?")[-1]) or parts_of(t)
        items = [_clean(x, 20) for x in (parts or [])]
        items = [i for i in items if len(i) >= 2][:4]
        if len(items) < 2:
            return None
        return {"style": "checklist", "text": "", "items": items, "item_words": [_words(x)[0] for x in parts[:len(items)]],
                "at_word": _words(parts[0])[0], "x": tx, "y": 0.42}
    if m == "QUOTE":
        q = re.search(r"[\"“]([^\"”]{8,60})[\"”]", t).group(1)
        return {"style": "quote_badge", "text": q[:40] + ("…" if len(q) > 40 else ""), "at_word": _words(q)[0], "x": tx, "y": 0.3, "rot": -3}
    if m == "WHEN":
        w = _clean(TIME_START.match(t).group(1), 26)
        return {"style": "date_stamp", "text": w, "at_word": 0, "x": 0.16, "y": 0.1} if len(w) >= 4 else None
    if m == "PARALLEL":
        frags = [f.strip(" .!") for f in re.split(r"(?<=[.!])\s+", t.strip()) if f]
        items = [_clean(f, 22) or f.upper() for f in frags]
        if sum(len(i) for i in items) + 3 * len(items) > 30:
            return {"style": "checklist", "text": "", "items": items, "build": True, "item_words": [_words(f)[0] for f in frags],
                    "at_word": _words(frags[0])[0], "x": tx, "y": 0.42}
        return {"style": "stack", "text": " · ".join(items), "items": items, "build": True,
                "item_words": [_words(f)[0] for f in frags], "at_word": _words(frags[0])[0], "x": tx, "y": 0.42}
    if m == "EVIDENCE" and types and types[0] in ("CLAIM", "ARG", "SUM", "GOD"):
        return {"style": "evidence", "ref": "SCRIPTURE SAYS", "number": 0, "text": phrase(t, 26), "sub": _clean(t, 70).capitalize(),
                "trait": ref_of(s).upper(), "at_word": 0, "x": 0.64 if tx > 0.5 else 0.36, "y": 0.45}
    return None


# a main text that SHOWS the sentence's meaning (coverage check); generic titles only count when the meaning is a
# question (a question title) or a feeling (a quiet line)
GENERIC = {"keyword", "stack", "quiet", "caption_bar", "big_word"}


def coverage(plan):
    """How many sentences show their meaning. Returns (share_generic, rows) — row: (id, meaning, how)."""
    rows = []
    for s in plan["scenes"]:
        tbs = [t for t in s.get("text_blocks", []) if t["style"] not in ("label", "emote")]
        main = tbs[0] if tbs else None
        txt = s.get("text", "")
        q, emo = txt.strip().endswith("?"), s.get("intent") == "emotion_peak"
        named_pic = any(L.get("role") in ("hero", "support", "mid") and L.get("enter", {}).get("type") not in (None, "cut")
                        for L in s.get("layers", []))
        new_paint = any(L.get("role") == "bg" and not str(L.get("asset", "")).startswith("bg-builtin") for L in s.get("layers", []))
        if main is None:
            how = "picture" if (named_pic or new_paint or s.get("cont")) else "nothing"
        elif main["style"] in REGISTRY or (main["style"] in MEANING_STYLES and not (main["style"] == "stack" and not main.get("items") and not main.get("build"))):
            how = "meaning"
        elif (s.get("meaning") or {}).get("title") and (main.get("text") or "").upper().strip() == s["meaning"]["title"].upper().strip():
            how = "meaning"  # the words the AI meaning pass chose for this sentence
        elif main["style"] in GENERIC and (q or emo):
            how = "meaning"  # a question title / an emotional quiet line IS the meaning
        elif main["style"] in GENERIC and title_means(main, txt, s):
            how = "meaning"  # the title names a person / place, or the same idea as the symbol on screen
        elif main["style"] == "stack" and main.get("items"):
            how = "meaning"  # parallel lines built one by one
        elif main["style"] == "stack" and main.get("build"):
            how = "generic"
        else:
            how = "generic" if main["style"] in GENERIC else "meaning"
        rows.append((s["id"], txt[:60], how, main["style"] if main else "-"))
    gen = sum(1 for r in rows if r[2] == "generic")
    return gen / max(1, len(rows)), rows


def meaning_options(s, types, pos):
    """The meaning visual + other devices that SAY THE SAME THING, best first (so the no-repeat rule picks a sibling
    instead of falling back to a generic title). pos: tx, ty, hero_x."""
    if s.get("m"):  # the AI meaning pass decided: never guess from words on top of it
        b = meaning_from_entry(s, pos)
    else:
        b = meaning_visual(s, types, pos)
    if not b:
        return []
    out, st = [b], b["style"]
    tx, ty, hx = pos["tx"], pos["ty"], pos.get("hero_x", 0.24)
    items = b.get("items") or []
    base = {"at_word": b.get("at_word", 0)}
    if st in ("stack", "checklist") and items:
        short_ = sum(len(i) for i in items) + 3 * len(items) <= 30
        for alt in ("checklist", "numbered", "sticky", "reasons", "checklist_geo", "stack"):
            if alt != st and (alt != "stack" or short_):
                out.append(dict(base, style=alt, text=(" · ".join(items) if alt == "stack" else _m_title(s)), items=items, build=True,
                                item_words=b.get("item_words", []), x=tx, y=0.42))
        if len(items) == 3:
            out.append(dict(base, style="pyramid", text="", items=items, item_words=b.get("item_words", []), x=tx, y=0.45))
        if len(items) >= 2:
            out.append(dict(base, style="badge", text="", items=items[:3], item_words=b.get("item_words", [])[:3], x=tx, y=0.38, size="s"))
    elif st == "number":
        out.append(dict(base, style="reasons", text=b.get("sub", "").upper() or f"POINT #{b['text']}", number=int(b["text"]) if str(b["text"]).isdigit() else 1,
                        items=[b.get("sub", "").upper() or f"KEY POINT #{b['text']}"], x=tx, y=0.42))
        out.append(dict(base, style="stack", text=f"#{b['text']} · {b.get('sub', '').upper()}", items=[f"#{b['text']}", b.get("sub", "").upper()],
                        build=True, x=tx, y=0.42))
    elif st == "quote_badge":
        out.append(dict(base, style="typewriter", text=b["text"], x=tx, y=0.36, size="s"))
        out.append(dict(base, style="bubble", text=b["text"], x=min(0.8, hx + 0.22), y=0.22, size="small"))
    elif st == "branch":
        out.append(dict(base, style="progress", text="", items=[b["text"], items[0]], number=2, x=0.5, y=0.84))
        out.append(dict(base, style="stack", text=f"{b['text']} → {items[0]}", items=[b["text"], "→ " + items[0]], build=True, x=tx, y=0.42))
    elif st == "equation" and b.get("shape") == "=":
        out.append(dict(base, style="dict", text=items[0], original=b["text"], defs=[items[0]], x=tx, y=0.42))
        out.append(dict(base, style="word_study", text=b["text"], sub=items[0], trait=items[0], x=tx, y=0.42))
    elif st == "word_swap":
        out.append(dict(base, style="split", text=f"{b['text']} vs {b['strike_to']}", items=[f"NOT {b['text']}", b["strike_to"]], traits=["red", "blue"], x=0.5, y=0.5))
        out.append(dict(base, style="equation", text=b["text"], shape="≠", items=[b["strike_to"]], x=tx, y=ty))
        out.append(dict(base, style="stack", text=f"NOT {b['text']} · {b['strike_to']}", items=["NOT " + b["text"], b["strike_to"]],
                        build=True, x=tx, y=0.42))
    elif st == "year_slam":
        out.append(dict(base, style="date_stamp", text=b["text"], x=0.16, y=0.1))
    elif st == "evidence":
        out.append(dict(base, style="document", text=b["text"], sub=b.get("trait", ""), items=[b.get("sub", "")], x=0.5, y=0.5))
    elif st == "stamp":
        out.append(dict(base, style="badge", text="", items=[b["text"]], x=tx, y=0.34, size="s"))
    return out


def title_means(tb, sentence, scene):
    """A plain title is NOT filler when it names a person / place said in the sentence, or the same idea as a prop
    that enters in this scene (keyword + its picture = the channel's 'idea card')."""
    words = [w.lower() for w in _words(tb.get("text") or "")]
    if not words or tb.get("style") == "caption_bar" or len(words) > 3:
        return False  # a whole sentence on a bar is a subtitle, not a visual
    proper = {w.lower() for w in _words(sentence)[1:] if w[:1].isupper() and w.lower() not in STOPW}
    if proper & set(words):
        return True
    props = " ".join(str(L.get("asset", "")) for L in scene.get("layers", []) if L.get("role") in ("support", "mid", "hero"))
    for w in words:
        for stem_, (name, _) in CONCEPTS.items():
            if w.startswith(stem_) and name in props:
                return True
        if len(w) >= 4 and w.rstrip("s") in props:
            return True
    return False


def idea_title(sentence, scene_assets):
    """The idea of the sentence that has its symbol on screen, as a title (keyword + its picture)."""
    for w in _words(sentence):
        lw = w.lower()
        for stem_, (name, _) in CONCEPTS.items():
            if lw.startswith(stem_) and any(name in a for a in scene_assets):
                return w.upper(), w
        if len(lw) >= 4 and any(f"pr-{lw.rstrip('s')}" in a for a in scene_assets):
            return w.upper(), w
    return None


if __name__ == "__main__":
    import sys as _s
    _s.stdout.reconfigure(encoding="utf-8")
    if "--doc" in _s.argv:
        from pathlib import Path as _P
        print(write_doc(_P(__file__).resolve().parent.parent / "docs" / "DEVICE_BRAIN.md"))


# ------------------------------------------------------------------ AI MEANING PASS (2026-12-10, owner: "meaning ko samjhe ki
# sentence ki buniyaad kya hai" — word rules see 'cup' and draw a clay cup; the sentence means the suffering of the cross).
# An AI agent READS every sentence and writes projects/<slug>/meaning.json (guide: docs/MEANING_PASS.md). The director
# follows it; the word rules above are only the backup. app/pro_gate.py fails a plan without it, or one that shows an
# `avoid` thing.
MEANING_TYPES = {
    # meaning type -> (director sentence type, grammar meaning or None)
    "STORY": ("ACT", None), "ANALOGY": ("CLAIM", "ANALOGY"), "CLAIM": ("CLAIM", None), "QUESTION": ("Q", "QUESTION"),
    "CAUSE": ("CAUSE", "CAUSE"), "CORRECTION": ("CON", "CORRECTION"), "CONTRAST": ("CON", "CONTRAST"),
    "DEFINE": ("WORD", "DEFINE"), "VERSE": ("VERSE", None), "QUOTE": ("CLAIM", "QUOTE"), "EMOTION": ("EMO", None),
    "LIST": ("LIST", "OPTIONS"), "OPTIONS": ("LIST", "OPTIONS"), "PARALLEL": ("SUM", "PARALLEL"), "POINT": ("SUM", "POINT"),
    "YEAR": ("TIME", "YEAR"), "WHEN": ("TIME", "WHEN"), "PERSON": ("PER", None), "PLACE": ("PLACE", None),
    "NUMBER": ("NUM", None), "VERDICT": ("CLAIM", "VERDICT"), "ASK": ("CTA", "ASK"), "CTA": ("CTA", None),
    "EVIDENCE": ("ARG", "EVIDENCE"), "HOOK": ("HOOK", None), "SUMMARY": ("SUM", None), "GOD": ("GOD", None),
    "DIAL": ("DIAL", None),
}


def load_meaning(path, sentences):
    """Attach meaning.json entries to the director's sentences (s['m']). Returns a list of problems."""
    import json as _json
    from pathlib import Path as _P
    p = _P(path)
    if not p.exists():
        return ["no meaning.json — run the AI meaning pass (docs/MEANING_PASS.md)"]
    data = _json.loads(p.read_text(encoding="utf-8"))
    by_id = {e["id"]: e for e in data.get("sentences", [])}
    probs = []
    for k, s in enumerate(sentences):
        sid = f"s{k + 1:03d}"
        e = by_id.get(sid)
        if not e:
            probs.append(f"{sid}: no meaning entry")
            continue
        st = (e.get("starts") or "").lower().strip()
        if st and not s["text"].lower().lstrip('"“ ').startswith(st.lstrip('"“ ')):
            probs.append(f"{sid}: meaning entry is for another sentence ('{e.get('starts')}' vs '{s['text'][:30]}')")
            continue
        if e.get("type") not in MEANING_TYPES:
            probs.append(f"{sid}: unknown type '{e.get('type')}'")
            continue
        s["m"] = e
    return probs


def _anchor(sentence, phrase_):
    """The sentence word where a phrase (or its first real word) is said, else 0."""
    ws = _words(sentence)
    for w in [x for x in _words(phrase_ or "") if x.lower() not in STOPW]:
        for x in ws:
            if x.lower() == w.lower() or (len(w) > 4 and x.lower().startswith(w.lower()[:5])):
                return x
    return 0


def meaning_from_entry(s, pos):
    """The grammar device the AI meaning entry asks for (None = let the director's own branch / brain decide)."""
    m = s.get("m") or {}
    g = MEANING_TYPES.get(m.get("type"), (None, None))[1]
    t, tx, ty = s["text"], pos["tx"], pos["ty"]
    pair, items, title = m.get("pair") or [], m.get("items") or [], (m.get("title") or "").upper()
    if g in ("CORRECTION",) and len(pair) == 2:
        return {"style": "word_swap", "text": _clean(pair[0], 18) or pair[0].upper(), "strike_to": _clean(pair[1], 18) or pair[1].upper(),
                "item_words": [_anchor(t, pair[1])] if _anchor(t, pair[1]) else [], "size": "s", "at_word": _anchor(t, pair[0]), "x": tx, "y": 0.3}
    if g == "CONTRAST" and len(pair) == 2:
        return {"style": "stack", "text": f"{pair[0].upper()} · {pair[1].upper()}", "items": [pair[0].upper(), pair[1].upper()], "build": True,
                "item_words": [_anchor(t, pair[0]), _anchor(t, pair[1])], "at_word": _anchor(t, pair[0]), "x": tx, "y": 0.42}
    if g == "CAUSE" and len(pair) == 2:
        return {"style": "branch", "text": pair[0].upper(), "items": [pair[1].upper()], "at_word": _anchor(t, pair[1]), "x": tx, "y": 0.5}
    if g == "DEFINE" and len(pair) == 2:
        return {"style": "equation", "text": pair[0].upper(), "shape": "≠" if m.get("neg") else "=", "items": [pair[1].upper()],
                "at_word": _anchor(t, pair[1]), "x": tx, "y": ty}
    if g in ("OPTIONS", "PARALLEL") and len(items) >= 2:
        st = "checklist" if g == "OPTIONS" or sum(len(i) for i in items) + 3 * len(items) > 30 else "stack"  # long lines stack vertically
        return {"style": st, "text": "" if st == "checklist" else " · ".join(i.upper() for i in items), "items": [i.upper() for i in items],
                "build": True, "item_words": [_anchor(t, i) for i in items], "at_word": _anchor(t, items[0]), "x": tx, "y": 0.42}
    if g == "POINT" and m.get("number"):
        return {"style": "number", "text": str(m["number"]), "sub": (m.get("title") or "").lower(), "at_word": 0, "x": tx, "y": 0.34}
    if g == "VERDICT" and title:
        return {"style": "stamp", "text": title[:14], "tone": "red", "rot": -12, "size": "s", "at_word": _anchor(t, title) or _words(t)[-1], "x": tx, "y": 0.3}
    if g == "QUOTE" and title:
        return {"style": "quote_badge", "text": m["title"][:44], "at_word": _anchor(t, title), "x": tx, "y": 0.3, "rot": -3}
    if g == "WHEN" and title:
        return {"style": "date_stamp", "text": title[:26], "at_word": 0, "x": 0.16, "y": 0.1}
    if g == "YEAR" and title:
        return {"style": "year_slam", "text": title[:10], "sub": (m.get("core") or "")[:24].upper(), "size": "s", "at_word": 0, "x": tx, "y": 0.34}
    if g == "ASK" and title:
        if m.get("number"):
            return {"style": "number", "text": str(m["number"]), "sub": title.lower()[:26], "at_word": 0, "x": tx, "y": 0.34}
        return {"style": "stamp", "text": title[:14], "tone": "red", "rot": -10, "size": "s", "at_word": _anchor(t, title), "x": tx, "y": 0.3}
    if g == "EVIDENCE" and title:
        return {"style": "evidence", "ref": "SCRIPTURE SAYS" if ref_of(s) else "THE EVIDENCE", "number": 0, "text": title[:26],
                "sub": (m.get("core") or "")[:70], "trait": ref_of(s).upper(), "at_word": 0,
                "x": 0.64 if tx > 0.5 else 0.36, "y": 0.45}  # beside the presenter, never over the face
    return None
