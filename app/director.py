"""Visual Director (Phase 2) — script.md -> plan.json + image prompts, driven by data, not by an agent's taste.

    .venv/Scripts/python -I app/director.py projects/<name> [--opening pov_drop] [--copy-assets] [--format argument]

Brain = data/visual_grammar.json (what the 10 references show for each kind of sentence + our "beat them" recipe,
zones, targets) + data/vg/lexicon.json (spoken word -> picture). Every agent gets the same plan from the same script.

Steps (docs/VISUAL_GRAMMAR.md §10):
 1. script -> scenes (one per script line, long lines split at ", and/but/…"; same split as the older builders, so a
    voice made before stays in the never-pay-twice cache);
 2. each scene -> sentence types (main + second) from regex hints, lexicon hits and the type priority;
 3. theme pass: people / places / objects / numbers of the whole script, chapter icons, motifs;
 4. shots: a held painting until the place, time or chapter changes (or the hold gets too long);
 5. per scene: hero, 1-4 NAMED props entering on their word (icons only when nothing is named), text device from the
    type's recipe (variety rules of app/planfile.py respected), SFX on every entrance, camera, grade;
 6. placement in fixed zones (hero left / text right / prop row / logo + top no-go) with a box solver;
 7. assets: reuse every cut-out that already exists in projects/*/assets (0 credits), prompts for the rest;
 8. outputs: plan.json, prompts.csv, director/theme.json, director/decisions.md; then run app/density.py.
Nothing here is paid and nothing renders."""
import argparse, copy, csv, json, re, shutil, sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import device_brain  # noqa: E402  meaning -> L48-L128 engine devices (2026-12-10)
GRAMMAR = json.loads((ROOT / "data" / "visual_grammar.json").read_text(encoding="utf-8"))
LEX = json.loads((ROOT / "data" / "vg" / "lexicon.json").read_text(encoding="utf-8"))
WPS = 177 / 60  # words per second (narrator target pace: 177 WPM; script budget: minutes * 175)
MAX_WORDS = 26

# ---------------------------------------------------------------- style blocks (docs/IMAGE_STYLE.md)
CH_STYLE = ("Editorial 2D graphic-novel explainer illustration, bold dark charcoal-sepia vector-ink outlines (#231F20) with thick "
            "outer contour and finer inner line weight, pure white base fill (#FFFFFF) with clean warm taupe-grey two-tone cel "
            "shading (#D6CECC) in fabric folds and shadows, semi-realistic adult proportions, minimalist sculpted face with "
            "expressive brow ridge, horizontal slit eyelids, clean inked nose bridge and beard/jaw contour (no cartoon pupils or "
            "oversized eyeballs), crisp layered clothing drapery, high-contrast monochrome cut-out look.")
# Competitor-grade #231F20 ink + tactile natural shading props + lineless painterly atmospheric backgrounds (docs/IMAGE_STYLE.md)
PROP_STYLE = ("Editorial 2D graphic-novel explainer hero prop illustration, bold dark charcoal-sepia vector-ink outlines (#231F20) "
              "with varied contour line weight and crisp inner detail linework, saturated natural cel-shaded fills with sharp "
              "two-tone shadow planes and subtle specular highlight, high-contrast tactile cut-out look")
BG_STYLE = ("Atmospheric 2D painterly explainer background, soft gouache and vector-brush depth, clear saturated cinematic "
            "colours with bright atmospheric haze in far distance, NO black ink outlines on background objects so inked "
            "foreground cutouts pop cleanly. Draw EXACTLY the place and time described: day in crisp daylight; night as "
            "readable moonlit night (deep indigo sky, glowing moon, lit ground, never pitch black, never daylight); indoor "
            "stays indoor. Uncluttered lower third for characters/props, calm upper sky/wall for titles. No people, no text, "
            "no letters, no watermark. 16:9 wide.")
SCREEN = ("Isolated single subject, centred, full subject visible with a clean margin from left, top and right edges, on a "
          "perfectly flat solid pure green background (#00FF00, chroma-key green screen), no shadow on the background, no ground, "
          "no floor, no gradient, no other objects, even lighting. No text.")

STOP = set("""a an the and or but so of to in on at by for with from into onto over under as is are was were be been being it its
this that these those he she they we you i me him her them us his hers their our your my not no yes do does did done have has had
will would can could should may might must shall just only also very then than there here what who whom which when where why how
all any some every each one more most much many such own same other into about after before again because if while until up down
out off now even still yet ever never let lets let's s t don't didn't isn't wasn't that's it's he's she's here's there's what's
i'll i'm i've we'll we're you're you'll they're doesn't can't won't wouldn't""".split())
NUM_WORDS = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "twelve": 12,
             "forty": 40, "fifty": 50, "hundred": 100, "thousand": 1000, "million": 1000000, "billion": 10 ** 9}
EMO_WORDS = {"afraid": "dark", "fear": "dark", "terrified": "dark", "troubled": "night", "angry": "red", "furious": "red",
             "rage": "red", "weep": "night", "wept": "night", "tears": "night", "sad": "night", "grief": "night", "alone": "night",
             "despair": "dark", "shame": "dark", "blood": "red", "death": "dark", "joy": "glow", "glory": "glow", "hope": "glow",
             "love": "glow", "peace": "glow", "agony": "red", "anguish": "red", "lonely": "night", "dark": "dark"}
ACT_WORDS = set("""walk walked walks run ran runs fled flee fight fought build built kill killed kills cross crossed eat ate throw threw
fell fall falls lying lie lay kneel knelt pray prayed prays praying rose rise rises climb climbed carry carried break broke broken
pour poured wash washed write wrote strike struck bow bowed open opened shut sail sailed swallow swallowed nail nailed hang hung
die died dies born send sent took take takes gave give gives held hold holds stood stand sat sit grabbed grab ask asked asks""".split())
VERBS_POSE = [("face down", "prostrate"), ("lying", "prostrate"), ("pray", "praying"), ("kneel", "kneeling"), ("teach", "teaching"), ("point", "pointing"), ("weep", "weeping"),
              ("wept", "weeping"), ("cry", "weeping"), ("run", "running"), ("fled", "running"), ("sit", "sitting"), ("sat", "sitting"),
              ("walk", "walking"), ("wrestl", "fighting"), ("fight", "fighting"), ("look", "looking-up"), ("cross", "cross"),
              ("risen", "risen"), ("rose", "risen"), ("arms", "arms-open")]
SFX_POP = ["pop", "click", "swoosh_up", "whoosh_soft", "tick", "ding", "sparkle", "boing"]
SFX_FOR = {"sword": "sword_ring", "coin": "coin", "stone": "stone_roll", "nail": "hammer_clang", "hammer": "hammer_clang",
           "torch": "flame_whoosh", "fire": "flame_whoosh", "storm": "thunder", "crowd": "crowd_shout", "scroll": "paper_snap",
           "papyrus": "paper_snap", "bible": "page_turn", "god": "magic", "dove": "magic", "heart": "heartbeat", "skull": "thud",
           "chain": "hammer_clang", "glass": "glass", "dice": "click", "cross": "thud", "tomb": "stone_roll", "tablets": "stone_roll"}
FG_POOLS = {
    "EDEN": ["pr-fg-reeds-01", "pr-fg-olive-branch-01"],
    "DESERT": ["pr-fg-rock-mounds-01", "pr-fg-reeds-01"],
    "COSMOS": ["pr-fg-olive-branch-01", "pr-fg-crowd-heads-01"],
    "PAPER": ["pr-fg-bookshelf-01", "ch-fg-student-shoulder-01"],
    "CURSE": ["pr-fg-crowd-heads-01", "pr-fg-rock-mounds-01"],
    "EXILE": ["pr-fg-reeds-01", "pr-fg-rock-mounds-01"],
}
PAPER_BGS = ["bg-builtin-grid", "bg-builtin-library", "bg-builtin-desk", "bg-builtin-bible_page"]
FX_FOR = {"EDEN": ("rays", 0.4, 0.9), "COSMOS": ("stars", 0.12, 0.5), "GLORY": ("rays", 0.45, 1.0), "EXILE": ("clouds", 0.1, 1.0), "CURSE": ("clouds", 0.1, 1.0)}
CAMERAS = ["push_in", "pan_lr", "pull_out", "push_in", "pan_rl", "tilt_up", "drift"]
DEVICE_REFS = {"label": "R4/V1", "verse_card": "RA/R3", "bubble": "R1/R4", "numbered": "V1/V8", "checklist": "R4", "stack": "R1/R4",
               "keyword": "R1", "quiet": "R10/V5", "caption_bar": "V8", "equation": "RA/V1", "branch": "V5", "quote_badge": "V8",
               "number": "R4/V9", "count_tiles": "V1", "date_stamp": "ours", "word_study": "V9", "emote": "R1/R3", "big_word": "R4",
               "subscribe": "R10", "recap": "V7", "pov": "ours", "compare": "ours", "ui": "V7", "orbit": "V8", "map_inset": "ours"}


# ================================================================ helpers
def words_of(t):
    return re.findall(r"[A-Za-z0-9']+", t)


def stem(w):
    w = w.lower().strip("'")
    for suf in ("ies", "es", "s"):
        if len(w) > 4 and w.endswith(suf):
            return w[: -len(suf)]
    return w


def slug(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")[:28] or "thing"


SKIP_PROJECTS = re.compile(r"demo|test|reel|^ref\d|^sig-|^look-|^motion-|^free-voice|^geo|^device", re.I)
STYLE_CACHE = ROOT / "data" / "vg" / "style_cache.json"


def colour_share(path):
    """Share of strongly coloured pixels on the cut-out. The locked ink style is white + taupe (≈ 0); the older
    cartoon style (full colour skin / robes) is ≈ 0.3–0.9 (measured 2026-12-09 on 109 library figures)."""
    import numpy as np
    from PIL import Image
    im = Image.open(path).convert("RGBA")
    im.thumbnail((160, 160))
    a = np.array(im)
    m = a[..., 3] > 200
    if m.sum() < 50:
        return 1.0
    hsv = np.array(Image.fromarray(a[..., :3]).convert("HSV"))
    return float(((hsv[..., 1][m] > 90) & (hsv[..., 2][m] > 60)).mean())


def library_index(own=None):
    """Every usable image that already exists (id -> path). Reusing these costs 0 credits.
    Order of trust: library/master_* (curated) > the newest real projects; test / demo / stand-in projects are skipped.
    Characters must be in the locked ink style (colour share ≤ 0.2, our teal presenter excepted); props may carry
    one accent colour, so they are not filtered. The project's own images (own=…) always come first."""
    try:
        cache = json.loads(STYLE_CACHE.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        cache = {}
    try:  # images the owner delivered for this project (app/assets_intake.py index): trusted as they are
        delivered = {k for k, v in json.loads((own / "assets" / "index.json").read_text(encoding="utf-8")).items()
                     if v.get("status") in ("ok", "warn")} if own else set()
    except Exception:  # noqa: BLE001
        delivered = set()
    # only the images delivered for this project; other files there are copies the director made earlier
    cands = [p for p in (sorted((own / "assets" / "cut").glob("*.png")) + sorted((own / "assets").glob("*.jpg"))) if p.stem in delivered] if own else []
    own_set = set(cands)
    cands += list(sorted((ROOT / "library" / "master_cutouts").glob("*.png"))) + list(sorted((ROOT / "library" / "master_bgs").glob("*.jpg")))
    projs = sorted((d for d in ((ROOT / "projects").iterdir() if (ROOT / "projects").is_dir() else []) if d.is_dir() and not SKIP_PROJECTS.search(d.name)
                    and (own is None or d.resolve() != own.resolve())),
                   key=lambda d: -(d / "plan.json").stat().st_mtime if (d / "plan.json").exists() else 0)
    for d in projs:
        cands += sorted((d / "assets" / "cut").glob("*.png")) + sorted((d / "assets").glob("*.jpg"))
    idx = {}
    for p in cands:
        if p.stem in idx or not re.match(r"^(bg|ch|pr)-", p.stem):
            continue
        if p.suffix == ".png" and p.stat().st_size < 25000 and p.parent.name != "master_cutouts":
            continue  # skip stick-figure stand-in placeholders from old projects
        if p in own_set and p.stem in delivered:
            idx[p.stem] = p  # delivered by the owner for this project: trusted
            continue
        if p.parent.name != "master_cutouts" and p.suffix == ".png" and p.stem.startswith("ch-") and not p.stem.startswith("ch-presenter"):  # library/ is hand-checked (2026-12-23): trusted
            key = f"{p.relative_to(ROOT)}|{int(p.stat().st_mtime)}"
            if key not in cache:
                cache[key] = round(colour_share(p), 3)
            if cache[key] > 0.2:
                continue
        idx[p.stem] = p
    try:
        STYLE_CACHE.write_text(json.dumps(cache, indent=0), encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    return idx


# ================================================================ 1. script -> scenes
def split_long(t):
    if len(words_of(t)) <= MAX_WORDS or t.lstrip().startswith(("“", '"')):
        return [t]
    cands = [m.start() for m in re.finditer(r", (and|but|because|so|which|though|then) ", t)]
    if not cands:
        return [t]
    mid = len(t) / 2
    c = min(cands, key=lambda i: abs(i - mid))
    return [t[:c + 1].strip(), t[c + 2:].strip()]


def parse_script(path: Path):
    src = path.read_text(encoding="utf-8")
    title = (re.search(r"^#\s*(.+?)\s*(\(|$)", src, re.M) or [None, path.parent.name])[1].strip()
    cast_line = re.search(r"Cast:\s*(.+)", src)
    cast_names = re.findall(r"\b([A-Z]{3,})\s*\(([^)]*)\)", cast_line.group(1)) if cast_line else []
    pron = []
    if "PRONUNCIATIONS:" in src:
        for ln in src.split("PRONUNCIATIONS:", 1)[1].splitlines():
            m = re.match(r"\s*-?\s*([^→=:]+?)\s*(?:→|->|=|:)\s*(.+)", ln)
            if m and len(m.group(1)) < 40:
                pron.append({"from": m.group(1).strip(), "to": m.group(2).strip()})
        src = src.split("PRONUNCIATIONS:", 1)[0]
    # two script formats: "=== ACT …" / "--- CLUE …" headings with plain lines, or "### Chapter n — Title" with
    # "- `s001` (SPEAKER): text" bullets (the skill's 1-minute format)
    if "===" in src:
        body = "===" + src.split("===", 1)[1]
    elif "###" in src:
        body = "###" + src.split("###", 1)[1]
    else:
        body = src
    out, chapters, ch = [], [], None
    for raw in body.splitlines():
        line = raw.strip().strip("`").strip()
        if not line or re.fullmatch(r"-{3,}|={3,}", line):
            continue
        if line.startswith(("===", "---", "###")):
            head = re.sub(r"\[[^\]]*\]|\([^)]*\)", "", line.strip("=-# ")).strip(" —-")
            head = re.sub(r"^(ACT \d+|Chapter \d+|UNIT \d+/\d+|CLUE \d+/\d+)\s*[—:-]*\s*", "", head, flags=re.I).strip() or f"Part {len(chapters) + 1}"
            if not chapters or line.startswith(("===", "###")) or re.search(r"CLUE|CHAPTER|UNIT", line.upper()):
                ch = f"c{len(chapters) + 1:02d}"
                chapters.append({"id": ch, "title": head.title()[:40]})
            continue
        bullet = re.match(r"^-\s*`?s\d+`?\s*\(([A-Z]+)\)\s*:\s*(.+)$", line)
        forced_spk = None
        if bullet:
            forced_spk, line = bullet.group(1), bullet.group(2).replace("`", "")
        elif line.startswith(("#", "- ", "AUTO-SETTINGS", "**")) or re.match(r"^\d+\.\s", line) or ch is None:
            continue
        line = re.sub(r"</?(?:speak|break|prosody|emphasis|say-as|sub|phoneme|audio|p|s)\b[^>]*>", "", line, flags=re.I)
        cues = re.findall(r"\[\[([^\]]*)\]\]", line)
        text = re.sub(r"\s+", " ", re.sub(r"\[\[[^\]]*\]\]", "", line)).strip()
        if not words_of(text):
            continue
        m = re.match(r'^([A-Z][A-Z]+):\s*["“](.*)["”]$', text)
        if forced_spk:
            spk = forced_spk
        elif m:
            spk, text = m.group(1), m.group(2)
        elif text.startswith(('"', "“")):
            spk = "VERSE"
        else:
            spk = "NARRATOR"
        ref = next((re.sub(r"^(QUOTE|PILL|VERSE)\s*:\s*", "", c) for c in cues if re.match(r"(QUOTE|PILL|VERSE)\s*:", c)), "")
        parts = split_long(text) if spk == "NARRATOR" else [text]
        for j, p in enumerate(parts):
            out.append({"text": p, "speaker": spk, "chapter": ch, "cues": [f"[[{c}]]" for c in cues] if j == 0 else [],
                        "ref": ref if j == 0 else "", "pause": 0.8 if any(c.startswith("PAUSE") for c in cues) and j == len(parts) - 1 else 0,
                        "mood": next((c.split(":", 1)[1].strip() for c in cues if c.startswith("MOOD:")), "") if j == 0 else ""})
    return {"title": title, "cast": cast_names, "chapters": chapters, "scenes": out, "pron": pron}


# ================================================================ 2. types
HINTS = {k: [re.compile(p, re.I) for p in v if not p.startswith(("first ", "proper", "concrete", "fallback"))]
         for k, v in GRAMMAR["type_detector_hints"].items() if not k.startswith("_")}
PRIORITY = GRAMMAR["type_priority"]


def find_objects(text):
    """Lexicon objects named in the text, in spoken order: (obj, anchor_word)."""
    low = text.lower()
    ws = words_of(text)
    hits = []
    for ob in LEX["objects"]:
        for w in ob["words"]:
            if " " in w or "'" in w:
                i = low.find(w)
                if i >= 0:
                    anchor = next((x for x in ws if x.lower() in w.split()[-1] or w.split()[-1].startswith(stem(x))), None)
                    hits.append((i, ob, anchor or w.split()[0]))
                    break
            else:
                hit = next(((k, x) for k, x in enumerate(ws) if stem(x) == w or x.lower() in {w + e for e in ("s", "es", "ed", "d", "ing", "er", "ers")}
                            or (len(w) >= 6 and stem(x).startswith(w))), None)
                if hit:
                    hits.append((low.find(hit[1].lower()), ob, hit[1]))
                    break
    seen, out = set(), []
    for _, ob, a in sorted(hits, key=lambda h: h[0]):
        if ob["id"] not in seen:
            seen.add(ob["id"])
            out.append((ob, a))
    return out


def find_people(text, people):
    hits = []
    for p in people:
        m = re.search(r"\b" + re.escape(p["name"]) + r"\b(?!\s*\d)", text)
        if m:
            hits.append((m.start(), p, m.group(0)))
    return [(p, a) for _, p, a in sorted(hits, key=lambda h: h[0])]


def find_places(text):
    for pl in LEX["places"]:
        for w in pl["words"]:
            m = re.search(r"\b" + re.escape(w) + r"", text, re.I)
            if m:
                return pl, words_of(text[m.start():])[0]
    return None, None


def numbers_in(text):
    out = []
    text = re.sub(r"\b[A-Z][a-z]+\s+\d+(:\d+)?(-\d+)?", " ", text)  # Psalm 22, John 14:28 are references, not amounts
    ws = words_of(text)
    i = 0
    while i < len(ws):
        w = ws[i]
        if re.fullmatch(r"\d[\d,]*", w):
            out.append((w, w))
        elif w.lower() in NUM_WORDS:
            val, j = NUM_WORDS[w.lower()], i + 1
            while j < len(ws) and ws[j].lower() in NUM_WORDS and NUM_WORDS[ws[j].lower()] >= 100:
                val *= NUM_WORDS[ws[j].lower()]
                j += 1
            out.append((w, f"{val:,}" if val >= 1000 else w.upper()))
            i = j
            continue
        i += 1
    return out


def detect_types(sc, idx, cum_words, people):
    t, found = sc["text"], set()
    if sc["speaker"] == "VERSE":
        found.add("VERSE")
    elif sc["speaker"] != "NARRATOR":
        found.add("DIAL")
    if cum_words < 90:
        found.add("HOOK")
    for k, regs in HINTS.items():
        if k in ("HOOK", "VERSE") or k in found:
            continue
        if any(r.search(t) for r in regs):
            found.add(k)
    if "NUM" in found and not numbers_in(t):
        found.discard("NUM")
    if find_people(t, people):
        found.add("PER")
    if find_places(t)[0]:
        found.add("PLACE")
    if find_objects(t):
        found.add("OBJ")
    lw = {w.lower() for w in words_of(t)}
    if lw & set(EMO_WORDS):
        found.add("EMO")
    if lw & ACT_WORDS:
        found.add("ACT")
    if not found:
        found.add("CLAIM")
    order = [p for p in PRIORITY if p in found]
    return order[:2] if order else ["CLAIM"]


# ================================================================ 3. theme pass
def theme_pass(script, people):
    sc = script["scenes"]
    objs, pers, places, nums = Counter(), Counter(), Counter(), []
    by_ch = defaultdict(Counter)
    for s in sc:
        for ob, _ in find_objects(s["text"]):
            objs[ob["id"]] += 1
            by_ch[s["chapter"]][ob["id"]] += 1
        for p, _ in find_people(s["text"], people):
            pers[p["name"]] += 1
        pl, _ = find_places(s["text"])
        if pl:
            places[pl["id"]] += 1
        nums += [n for n, _ in numbers_in(s["text"])]
    icons = {c: (cnt.most_common(1)[0][0] if cnt else "pr-god-crown-emblem-01") for c, cnt in by_ch.items()}
    ch_objs = {c: [o for o, _ in cnt.most_common(6)] for c, cnt in by_ch.items()}
    prot = defaultdict(Counter)
    cast = {n.upper() for n, _ in script["cast"]}
    bible = Counter()
    for s in sc:
        for p, _ in find_people(s["text"], people):
            if "(modern)" not in p["sheet"] and p["name"].upper() not in cast:
                prot[s["chapter"]][p["name"]] += 1
                bible[p["name"]] += 1
    pers = bible
    cast_prot = defaultdict(Counter)
    for s in sc:
        for p, _ in find_people(s["text"], people):
            if p["name"].upper() in cast:
                cast_prot[s["chapter"]][p["name"]] += 1
    known = {w for o in LEX["objects"] for w in o["words"]} | {w.lower() for p in LEX["places"] for w in p["words"]} | {p["name"].lower() for p in people}
    unmapped = Counter()
    for s in sc:
        for w in words_of(s["text"]):
            lw = stem(w)
            if len(lw) > 3 and lw not in STOP and lw not in known and not any(lw.startswith(k) for k in known if len(k) >= 5) and not w[0].isupper():
                unmapped[lw] += 1
    return {"unmapped_words": [w for w, c in unmapped.most_common(30) if c >= 2],
            "objects": dict(objs.most_common()), "people": dict(pers.most_common()), "places": dict(places.most_common()),
            "numbers": nums, "chapter_icons": icons, "video_protagonist": bible.most_common(1)[0][0] if bible else None, "cast_protagonist": {c: v.most_common(1)[0][0] for c, v in cast_prot.items()}, "chapter_objects": ch_objs, "protagonist": {c: (v.most_common(1)[0][0] if not pers or v.most_common(1)[0][1] >= 2 * v.get(pers.most_common(1)[0][0], 0)
                                      else pers.most_common(1)[0][0]) for c, v in prot.items()}, "motif": objs.most_common(1)[0][0] if objs else None}


# ================================================================ device picker (variety rules of app/planfile.py)
class Picker:
    def __init__(self, minutes):
        self.minutes_ = minutes
        self.seq, self.kw, self.total = [], 0, 0
        self.sig_cap = max(3, int(2.5 * minutes * 0.8))
        self.sig_used = 0
        self.chapter_used = set()

    def ok(self, style):
        if style == "label":
            return True
        if self.seq and self.seq[-1] == style and style not in ("emote",):
            return False  # owner 2026-12-10: no device twice in a row
        if style in ("keyword", "stack", "quiet", "caption_bar") and style in self.seq[-2:]:
            return False  # basic titles must not come back within 2 devices
        if style in device_brain.GRAMMAR_DEVICES and style in self.seq[-device_brain.GRAMMAR_GAP:]:
            return False  # grammar device: may come back, never within 4 main devices
        if style not in device_brain.BASIC and style not in device_brain.GRAMMAR_DEVICES and getattr(self, "count", Counter())[style] >= 1:
            return False  # complex device: once per video (owner 2026-12-10: no repeats)
        if style in ("keyword", "stack", "quiet", "caption_bar") and getattr(self, "count", Counter())[style] + 1 > 0.16 * max(12, self.total + 1):
            return False
        return True

    def pick(self, options):
        """Editor's pick (2026-12-09): the device used least in the whole video, never one seen in the last 4 text
        devices, fresh in the chapter first. The old picker took the first allowed option, so 3-4 devices filled the video."""
        last = self.seq[-1] if self.seq else None
        cands = [o for o in options if self.ok(o)] \
            or [o for o in options if o in device_brain.BASIC and o != last] \
            or [x for x in ("stack", "quiet", "keyword") if x != last][:1]  # never a used complex device again
        options = options + [c for c in cands if c not in options]
        recent = self.seq[-4:]
        cnt = getattr(self, "count", None) or Counter()
        return min(cands, key=lambda o: ((o in recent) * 10 + (o in self.chapter_used) * 3 + cnt[o], options.index(o)))

    def chapter(self, ch):
        if ch != getattr(self, "_ch", None):
            self._ch, self.chapter_used = ch, set()

    def note(self, style):
        if not hasattr(self, "count"):
            self.count = Counter()
        self.count[style] += 1
        self.chapter_used.add(style)
        self.total += 1
        self.kw += style == "keyword"
        if style not in ("label", "emote"):  # a '?' over a head is not a main device (no-repeat window counts devices)
            self.seq.append(style)


# Owner 2026-12-10 "no picture just to fill space": a type icon only on a word that MEANS it (was: red X on every "but",
# check mark on "that", heart on "you"). Questions: the question word only when the line ends with "?".
IDIOMS = {"pr-heart": r"\bby heart\b|\blove[sd]? (a|an|to|it|that|the|this)\b", "pr-curved-arrow": r"because here's|because i\b"}
FILLER_TRIG = {"wrong": r"wrong|false|lie|lies|myth|mistake|error|untrue", "arrow": r"therefore|which led|led to",
               "check": r"true|correct|proof|proven|confirmed|right", "heart": r"love|loved|loves|heart",
               "question": r"why|who|how|what"}
# meaning types told with one big moving picture (Ref 2 look); STORY / PERSON / DIAL / ASK / CTA keep people on screen
PIC_TYPES = {"CLAIM", "ANALOGY", "CAUSE", "CORRECTION", "CONTRAST", "DEFINE", "EVIDENCE", "VERDICT", "QUOTE", "NUMBER", "YEAR",
             "WHEN", "PARALLEL", "LIST", "OPTIONS", "POINT", "SUMMARY", "GOD", "EMOTION", "QUESTION", "HOOK"}


def ambient_for(bg, world):
    """Ambient life for a painting: (fx kind, feet_y, height) or None (builtin boards and indoor rooms stay calm)."""
    b = (bg or "").lower()
    if b.startswith("bg-builtin") or any(w in b for w in ("canteen", "room", "house", "office", "library", "classroom", "court")):
        return None
    if any(w in b for w in ("storm", "flood")):
        return ("rain", 0.1, 1.0)
    if "night" in b:
        return ("stars", 0.12, 0.5)
    return ("clouds", 0.1, 1.0)


def pic_motion(thing):
    """The big picture is never still: how it moves follows what it is (latest video: boats rock, trees sway, light pulses)."""
    t = (thing or "").lower()
    for keys, mv in ((("boat", "ship", "ark", "raft"), "boat"), (("cloud", "sky", "smoke", "breath", "wind", "spirit", "dove"), "drift"),
                     (("light", "glow", "halo", "flame", "fire", "candle", "lamp", "star", "sun", "heart", "seal", "crown"), "pulse"),
                     (("tree", "reed", "plant", "flag", "banner", "leaf", "willow", "grass", "vine"), "sway"),
                     (("clock", "wheel", "coin", "globe", "dice"), "float")):
        if any(re.search(r"\b" + k, t) for k in keys):
            return mv
    return ["float", "sway", "drift"][len(t) % 3]


SIGNATURE = {"date_stamp", "map_inset", "clock", "morph", "choice", "mascot", "recap", "golden_thread", "myth_bible", "compare",
             "artifact", "guess", "pov", "hidden_lamp"}
CARDS = {"golden_thread", "myth_bible", "compare", "artifact", "guess", "choice", "recap", "map_inset", "clock", "pov"}


COMMON = set()  # filled per script by Director: words in many scenes (God, Jesus, prayer …)
WEAK = set("""says said say saying talking talk lying please believe believed think thought know knew looks look looked
going goes went come came comes make made makes take took takes give gave gives want wanted need needed seems seemed
really actually exactly simply still even every something anything nothing everything someone people thing things
way ways time times kind sort bit lot part fair sure first last next another same different whole real right wrong
well good great little small big long""".split())


def key_phrase(text, n=2):
    """The words worth showing: names, numbers, emotions, drawable nouns ('X of Y' kept together) — never filler verbs."""
    allw = words_of(text)
    lex = {w for o in LEX["objects"] for w in o["words"] if " " not in w}
    def score(i, w):
        lw = w.lower()
        if lw in STOP or lw in WEAK or len(w) < 3 or lw.endswith(("ing", "ly")):
            return -1
        sc = len(w) / 10
        if w[0].isupper() and i > 0:
            sc += 3
        if lw in COMMON:
            sc -= 3
        if stem(w) in lex or lw in EMO_WORDS:
            sc += 2
        if lw in NUM_WORDS or re.fullmatch(r"\d[\d,]*", w):
            sc += 2
        return sc
    ranked = sorted(((score(i, w), i) for i, w in enumerate(allw)), reverse=True)
    best = [i for sc, i in ranked if sc > 0][:n]
    if not best:
        return (allw[-1] if allw else "").upper(), (allw[-1] if allw else 0)
    if len(best) > 1 and max(best) - min(best) > 2:  # far-apart words make nonsense pairs ("MISTAKE SIDE"): keep the best one
        best = best[:1]
    i0 = min(best)
    words = [allw[i] for i in sorted(best)]
    if i0 + 2 < len(allw) and allw[i0 + 1].lower() == "of" and score(i0 + 2, allw[i0 + 2]) > 0:  # "drops of blood"
        words = allw[i0:i0 + 3]
    return " ".join(words).upper(), allw[i0]


def short(t, n=40):
    """The question part of a line (if any), cut at a word boundary."""
    qs = re.findall(r"[^.?!]*\?", t)
    t = (qs[-1] if qs else t).strip()
    if len(t) <= n:
        return t
    return t[:n].rsplit(" ", 1)[0] + "…"


def list_items(text):
    body = re.split(r":", text, 1)[-1]
    parts = [p.strip(" .!?") for p in re.split(r",|\band\b|\bor\b", body) if p.strip(" .!?")]
    items = [" ".join(w for w in words_of(p) if w.lower() not in STOP)[:22] for p in parts]
    items = [i for i in items if i][:5]
    return items if len(items) >= 2 else []


# ================================================================ main director
class Director:
    def __init__(self, proj: Path, opening=None, fmt=None):
        self.proj = proj
        self.script = parse_script(proj / "script.md")
        self.lib = library_index(proj)
        own_dir = proj.resolve()
        self.own = {k for k, v in self.lib.items() if own_dir in Path(v).resolve().parents}  # images made for THIS video
        self.people = list(LEX["people"])
        for name, desc in self.script["cast"]:
            if name not in ("NARRATOR", "VERSE") and not any(p["name"].upper() == name for p in self.people):
                self.people.append({"name": name.title(), "sheet": f"{name.title()}, {desc}", "poses": []})
        self.theme = theme_pass(self.script, self.people)
        df = Counter(w.lower() for s_ in self.script["scenes"] for w in set(words_of(s_["text"])))
        COMMON.clear()
        COMMON.update(w for w, c in df.items() if c > 0.05 * len(self.script["scenes"]))
        self.words_total = sum(len(words_of(s["text"])) for s in self.script["scenes"])
        self.minutes = self.words_total / 177
        self.pick = Picker(self.minutes)
        self.assets = {}
        self.decisions = []
        self.fmt = fmt or ("argument" if re.search(r"\bargument\b", (proj / "script.md").read_text(encoding="utf-8")[:2000]) else "journey")
        self.opening = opening or self.choose_opening()
        self.sfx_turn = 0
        self.cam_turn = 0
        self.subscribed = False
        self.last_opener = None
        self.carry = []
        self.last_interrupt = 0
        self.recent, self.shot_i = {}, 0
        self.last_person = None
        self.brain = device_brain.Brain((proj / "script.md").read_text(encoding="utf-8"))
        self.meaning_problems = device_brain.load_meaning(proj / "meaning.json", self.script["scenes"])  # AI meaning pass
        self.fresh_art = True      # props / backgrounds get NEW prompts (owner 2026-12-10: reuse only when needed)
        self.obj_seen = {}         # object id -> (chapter, shot) of its last appearance
        self.place_seen = {}       # place id -> chapter of its last painting
        self.reuse_reason = {}     # asset id -> why it may appear again
        self.obj_count = Counter()  # object id -> times shown

    # ---------------------------------------------------------- assets
    def fresh_id(self, aid):
        """A free id for a NEW image of the same thing (pr-cup-01 in the library -> pr-cup-02)."""
        m = re.match(r"(.+?)-(\d+)$", aid)
        base, n = (m.group(1), int(m.group(2))) if m else (aid, 1)
        while True:
            c = f"{base}-{n:02d}"
            if c in self.assets:
                n += 1
            elif c in self.own:
                return c  # a new image already delivered for this video: use it (never ask for it again)
            elif c in self.lib:
                n += 1
            else:
                return c

    def prop_id(self, oid, chapter):
        """Same object, same chapter = continuity (reuse allowed, with a reason). Another chapter = a new image
        (new angle / state). Library images of props are not reused in fresh-art mode: a new prompt instead."""
        last = self.obj_seen.get(oid)
        if last and last[0] == chapter and self.shot_i - last[1] <= 2:
            aid = last[2]
            self.reuse_reason[aid] = "same object again within 2 shots (continuity)"
        else:
            aid = oid
            if self.fresh_art and ((oid in self.lib and oid not in self.own) or (last and last[2] in self.assets)):
                aid = self.fresh_id(oid if not last else last[2])
        self.obj_seen[oid] = (chapter, self.shot_i, aid)
        return aid
    def use_asset(self, aid, kind, draw="", accent="", real_height=None, person=None):
        if aid in self.assets or aid.startswith(("bg-builtin-", "fx-builtin-")):
            return aid
        a = {"kind": kind, "cutout": kind in ("ch", "pr")}
        if real_height:
            a["real_height"] = real_height
        if aid in self.lib:
            a["reused"] = True
            if aid in self.own:
                a["bespoke"] = True  # made for this video (new art), already delivered
            a["source"] = str(self.lib[aid].relative_to(ROOT)).replace("\\", "/")
            a["prompt"] = f"(reused image: {a['source']})"
        elif kind == "ch":
            a["prompt"] = f"{CH_STYLE} {person or draw}, {draw if person else ''} full body, facing three-quarter right. {SCREEN}".replace(" ,", ",")
            a["facing"] = "right"
        elif kind == "pr":
            acc = f", ONE accent colour: {accent}" if accent else ""
            scr = SCREEN.replace("pure green background (#00FF00, chroma-key green screen)", "pure magenta background (#FF00FF, chroma-key screen)")                 if re.search(r"green|rainbow", f"{draw} {accent}", re.I) else SCREEN  # green subjects go on magenta
            a["prompt"] = f"{PROP_STYLE}{acc}. Single {draw}, simple readable silhouette, three-quarter view. {scr}"
        elif kind == "bg":
            a["prompt"] = f"{draw}. {BG_STYLE}"
            a["floor_y"] = 0.88
        a["batch"] = 1
        self.assets[aid] = a
        return aid

    POSE_CYCLE = ["standing", "walking", "teaching", "looking-up", "arms-open", "sitting", "pointing", "praying", "thinking", "kneeling"]

    def person_asset(self, p, text):
        """Owner 2026-12-10: one pose image must not carry a person all video. After 3 shots with the same image the
        person gets a NEW pose prompt (same character sheet, so the face stays the same)."""
        aid = self._person_asset(p, text)
        self.pose_uses = getattr(self, "pose_uses", Counter())
        if self.pose_uses[aid] >= 3:
            used = {a for a in self.pose_uses if a.startswith(f"ch-{slug(p['name'])}-")}
            for pose in self.POSE_CYCLE:
                cand = f"ch-{slug(p['name'])}-{pose}-01"
                if cand not in used or self.pose_uses[cand] < 3:
                    aid = self.use_asset(cand, "ch", person=p["sheet"], draw=pose.replace("-", " "))
                    break
        self.pose_uses[aid] += 1
        return aid

    def _person_asset(self, p, text):
        low = text.lower()
        pose = next((v for k, v in VERBS_POSE if k in low), None)
        have = [pid for pid in p["poses"] if pid in self.lib]  # existing images in the locked style
        if pose:
            for pid in have:
                if pose[:4] in pid:
                    return self.use_asset(pid, "ch", person=p["sheet"], draw=pose)
        if have and (not pose or pose in ("looking-up", "arms-open", "teaching", "pointing")):
            return self.use_asset(have[0], "ch", person=p["sheet"], draw="standing")
        aid = f"ch-{slug(p['name'])}-{pose or 'standing'}-01"
        if have and aid not in self.lib:
            return self.use_asset(have[0], "ch", person=p["sheet"], draw="standing")
        return self.use_asset(aid, "ch", person=p["sheet"], draw=(pose or "standing").replace("-", " "))

    def fit_height(self, aid, h, max_w=0.42):
        """Height that keeps the figure inside max_w of the frame width (16:9)."""
        p = self.lib.get(aid)
        if not p:
            return h
        try:
            from PIL import Image
            w_, h_ = Image.open(p).size
        except Exception:  # noqa: BLE001
            return h
        return round(min(h, max_w * (16 / 9) * h_ / max(1, w_)), 3)

    def presenter(self, pose=None):
        if pose is None:
            poses = ["explain", "point", "think", "shrug", "book", "count", "wave", "wow"]
            self._pres_i = getattr(self, "_pres_i", 0) + 1
            pose = poses[(self._pres_i - 1) % len(poses)]
        return self.use_asset(f"ch-presenter2-{pose}-01", "ch", person="our friendly storyteller presenter in a deep teal robe with a mustard-yellow sash", draw=pose)

    def choose_opening(self):
        used = set()
        title = self.script["title"].strip().lower()
        for p in (ROOT / "projects").glob("*/plan.json"):
            if p.parent == self.proj:
                continue
            try:
                m = json.loads(p.read_text(encoding="utf-8")).get("meta", {})
            except Exception:  # noqa: BLE001
                continue
            if (m.get("title") or "").strip().lower() != title and m.get("opening"):
                used.add(m["opening"])
        first = self.script["scenes"][0]["text"]
        pref = []
        if numbers_in(first):
            pref.append("number_hook")
        if first.strip().endswith("?"):
            pref.append("question_slam")
        if find_places(first)[0]:
            pref.append("pov_drop")
        if find_objects(first):
            pref.append("object_reveal")
        pref += ["question_slam", "number_hook", "object_reveal", "quote_open", "myth_hook", "cold_open", "pov_drop"]
        return next((o for o in pref if o not in used), "cold_open")

    def extra_objects(self, text):
        """Concrete things named in the sentence that the lexicon has no prop for: new bespoke props (more prompts)."""
        have = {w for o in LEX["objects"] for w in o["words"]}
        out, ws = [], words_of(text)
        for w in ws:
            lw = w.lower()
            base = lw[:-1] if lw.endswith("s") and lw[:-1] in device_brain.CONCRETE else lw
            if base in device_brain.CONCRETE and base not in have and stem(w) not in have and all(o["words"][0] != base for o, _ in out):
                out.append(({"id": f"pr-{base}-01", "words": [base], "draw": f"a {base}", "accent": "", "real_height": 0.2}, w))
        lex = find_objects(text)
        taken = {a.lower() for _, a in lex} | {a.lower() for _, a in out}
        out += [(o, a) for o, a in device_brain.concepts_in(text, have={o["id"] for o, _ in lex + out})
                if a.lower() not in taken]  # ideas -> one clear symbol each (never a 2nd picture for the same word)
        return out[:3]

    def meaning_props(self, s):
        """What the AI meaning pass says to show: [(object, anchor word)] — each a bespoke prop prompt."""
        out = []
        for it in (s["m"].get("show") or [])[:3]:
            thing = it.get("thing") if isinstance(it, dict) else str(it)
            if not thing or (getattr(self, "_pic_used", None) == (s["text"], thing)):
                continue
            ob = {"id": f"pr-{slug(thing)}-01", "words": [thing], "draw": (it.get("draw") if isinstance(it, dict) else "") or f"a {thing}",
                  "accent": (it.get("accent") if isinstance(it, dict) else "") or "", "real_height": (it.get("size") if isinstance(it, dict) else None) or 0.2}
            if isinstance(it, dict) and it.get("label"):
                ob["label"] = it["label"].upper()[:16]
            at = (device_brain._anchor(s["text"], it.get("at")) if isinstance(it, dict) and it.get("at") else 0) \
                or device_brain._anchor(s["text"], thing) or key_phrase(s["text"])[1]  # always a real word of the line
            out.append((ob, at))
        # no automatic 2nd prop: guessing from words brought back misreadings ('lawyer' -> stone tablets);
        # the meaning pass gives 2 meaningful things where they exist (docs/MEANING_PASS.md)
        return out

    def fresh(self, aid, gap=4):
        """A filler symbol may come back only after `gap` shots (no recycled props)."""
        return self.shot_i - self.recent.get(aid, -99) > gap

    # ---------------------------------------------------------- shots
    def plan_shots(self):
        sc = self.script["scenes"]
        shots, cur, cum = [], None, 0
        place = None
        ch_ids = [c["id"] for c in self.script["chapters"]]
        seen_ch, after_brain = set(), False
        for k, s in enumerate(sc):
            n = len(words_of(s["text"]))
            s["types"] = detect_types(s, k, cum, self.people)
            if s.get("m"):  # the AI meaning pass says what the sentence IS; word rules only fill the second type
                mt = device_brain.MEANING_TYPES[s["m"]["type"]][0]
                if s["speaker"] == "VERSE":
                    mt = "VERSE"  # a Bible quotation keeps its verse card
                elif s["speaker"] != "NARRATOR":
                    mt = "DIAL"  # a character speaking keeps the bubble / voice halo
                s["types"] = [mt] + [x for x in s["types"] if x != mt][:1]
            ch_first = s["chapter"] not in seen_ch
            seen_ch.add(s["chapter"])
            ci = ch_ids.index(s["chapter"]) if s["chapter"] in ch_ids else -1
            s["brain"] = self.brain.offer(s, s["types"], cum / WPS, {
                "k": k, "chapter_first": ch_first and k > 0, "chapter_no": ci + 1 if ci >= 0 else 0,
                "chapter_title": self.script["chapters"][ci]["title"] if ci >= 0 else ""})
            pl, _ = find_places(s["text"])
            if not pl and s.get("m"):
                pl, _ = find_places(f"{s['m'].get('where', '')} {s['m'].get('core', '')}")
            first3 = cum < 177 * 3
            hold_max = 18 if first3 else 30  # words: ~6.1 s in the first 3 min, ~10.2 s later
            new = (cur is None or s["chapter"] != cur["chapter"] or (pl and pl["id"] != place)
                   or cur["words"] + n > hold_max * (2 if s["types"][0] in ("VERSE", "LIST") else 1)
                   or (s["types"][0] in ("LINK", "CTA") and cur["words"] > 6)
                   or (s["types"][0] == "HOOK" and k > 0 and cur["words"] >= 8))
            interrupt = (cum - self.last_interrupt > 177 * 1.2 and s["types"][0] in ("CLAIM", "ARG", "CAUSE", "LINK", "Q", "CON")
                         and s["speaker"] == "NARRATOR" and cur is not None and s["chapter"] == cur["chapter"] and k > 3)
            new = new or interrupt or bool(s["brain"]) or after_brain  # a brain device gets its own shot (zero overlap)
            after_brain = bool(s["brain"])
            if new:
                place = pl["id"] if pl else None
                cur = {"k0": k, "ks": [], "words": 0, "chapter": s["chapter"], "place": place, "interrupt": interrupt and not s["brain"],
                       "brain": (s["brain"] or {}).get("stage")}
                if interrupt:
                    self.last_interrupt = cum
                shots.append(cur)
            cur["ks"].append(k)
            cur["words"] += n
            cum += n
            s["t0"] = (cum - n) / WPS
        return shots

    def shot_background(self, shot, prev_bg):
        sc = [self.script["scenes"][k] for k in shot["ks"]]
        main = sc[0]["types"][0]
        place = next((p for p in LEX["places"] if p["id"] == shot["place"]), None)
        if (main in ("LINK",) or shot.get("interrupt")) and prev_bg:
            return prev_bg, "PAPER", True
        if any("GOD" in s["types"] for s in sc) and not place:
            return "bg-builtin-glory", "GLORY", False
        if main in ("WORD", "NUM", "LIST", "ARG", "CAUSE", "CTA", "CON") and not place:
            pool = ["bg-builtin-grid", "bg-builtin-library", "bg-builtin-desk", "bg-builtin-bible_page"]
            if main in ("CON", "ARG"):
                pool.append("bg-builtin-speedlines")
            cands = [b for b in pool if b != prev_bg] or pool
            return cands[self.shot_i % len(cands)], "PAPER", False
        if place:
            ch = shot["chapter"]
            last = self.place_seen.get(place["id"])
            if last and last[0] == ch:
                aid = last[1]
                self.reuse_reason[aid] = "same place again in the same chapter"
            elif last and int(re.sub(r".*-", "", last[1]) or 1) >= 3:
                # Cycle through the 3 already-created paintings of this place instead of hammering -03 every time
                base = re.sub(r"-\d+$", "", last[1])
                opts = [f"{base}-{n:02d}" for n in (1, 2, 3) if f"{base}-{n:02d}" in self.assets and f"{base}-{n:02d}" != prev_bg]
                aid = opts[self.shot_i % len(opts)] if opts else last[1]
                self.reuse_reason[aid] = "same place, 3 paintings already"
            elif self.fresh_art and ((place["id"] in self.lib and place["id"] not in self.own) or last):
                aid = self.fresh_id(last[1] if last else place["id"])  # a new painting of the place (other time / angle)
            else:
                aid = place["id"]
            self.place_seen[place["id"]] = (ch, aid)
            aid = self.use_asset(aid, "bg", draw=place["draw"] + ("" if aid == place["id"] else ", seen from a different angle, SAME time of day and mood"))
            return aid, place["world"], False
        cands = [b for b in PAPER_BGS if b != prev_bg] or PAPER_BGS
        return (prev_bg if (prev_bg and not prev_bg.startswith("bg-builtin-") and self.shot_i % 3 != 0) else cands[self.shot_i % len(cands)]), "PAPER", False

    # ---------------------------------------------------------- sfx / camera helpers
    def sfx_for(self, name):
        for k, v in SFX_FOR.items():
            if k in name:
                return v
        self.sfx_turn += 1
        return SFX_POP[self.sfx_turn % len(SFX_POP)]

    def camera(self, same_bg):
        self.cam_turn += 1
        mv = CAMERAS[self.cam_turn % len(CAMERAS)]
        c = {"move": mv, "amount": 1.06}
        if same_bg:
            z = [1.3, 1.6, 1.2][self.cam_turn % 3]
            c["frame"] = {"x": [0.42, 0.58, 0.5][self.cam_turn % 3], "y": 0.55, "zoom": z}
        return c

    # ---------------------------------------------------------- text devices
    def text_for(self, s, types, k, hero_x, has_hero, opening_scene):
        t, main = s["text"], types[0]
        ws = words_of(t)
        tx, ty = ((0.32 if hero_x > 0.5 else 0.7), 0.22) if has_hero else (0.5, 0.2)
        out = []

        def add(style, **kw):
            self.pick.note(style)
            out.append(dict({"style": style}, **kw))

        if s.get("brain"):  # device brain chose an L device for this sentence's meaning: it is the only text
            b = dict(s["brain"])
            if b["stage"] == "hero" and b["style"] in ("blur_list", "l78_speech_verse"):
                b.update(x=0.66, y=0.42)
                if b["style"] == "l78_speech_verse":
                    b["point"] = [round(hero_x + 0.12, 2), 0.34]
            self.pick.note(b["style"])
            return [b]
        if not opening_scene and main not in ("VERSE", "DIAL", "CTA"):  # meaning grammar first (owner 2026-12-10)
            mv = next((o for o in device_brain.meaning_options(s, types, {"tx": tx, "ty": ty, "hero_x": hero_x})
                       if self.pick.ok(o["style"])), None)
            if mv:
                if mv["style"] == "evidence":
                    self.evidence_n = getattr(self, "evidence_n", 0) + 1
                    mv["number"] = self.evidence_n
                add(mv.pop("style"), **mv)
                return out
        if opening_scene:
            phrase, anchor = key_phrase(t, 3)
            op = self.opening
            if op == "number_hook" and numbers_in(t):
                add("number", text=numbers_in(t)[0][1], at_word=0, sub=phrase.title(), x=tx, y=0.3)
            elif op == "question_slam":
                add("big_word", text=phrase.split()[0][:6] + "?", at_word=0, tone="orange", anim="slam_big", x=0.5, y=0.42)
            elif op == "pov_drop":
                pl, _ = find_places(t)
                tw = next((w.upper() for w in ws if re.match(r"(?i)midnight|night|dawn|morning|evening|AD|BC|\d{2,4}$", w)), "")
                add("pov", text=(pl["words"][0] if pl else phrase.split()[0]).upper() + (f" · {tw}" if tw else ""), at_word=0, sub="You are here", y=0.5)
            elif op == "quote_open":
                add("quote_badge", text=t[:60], at_word=0, x=tx, y=0.3)
            else:
                ttl = (s.get("m") or {}).get("title")
                add("keyword", text=ttl.upper() if ttl else phrase, at_word=0, x=tx, y=ty, anim="slam")
            return out
        if main == "VERSE":
            hl = sorted([w for w in ws if w.lower() not in STOP], key=len, reverse=True)[:2]
            add("verse_card", text=t.strip('"“”'), at_word=0, ref=s.get("ref") or "", x=(0.3 if hero_x > 0.5 else 0.72) if has_hero else 0.5, y=0.42, highlight=hl)
        elif main == "DIAL" and (s.get("m") or {}).get("title"):  # the meaning pass chose the words to show
            ttl = s["m"]["title"]
            st = self.pick.pick(["bubble", "quote_badge", "keyword"])
            add(st, text=ttl if st != "keyword" else ttl.upper(), at_word=device_brain._anchor(t, ttl) or 0,
                **({"x": min(0.8, hero_x + 0.22), "y": 0.22, "size": "small"} if st == "bubble" else {"x": tx, "y": 0.3 if st == "quote_badge" else ty}))
        elif main == "DIAL":
            st = self.pick.pick(["bubble", "quote_badge", "quiet", "caption_bar"])
            if st == "caption_bar":
                add(st, text=short(t, 48).upper(), at_word=0, edge="top", tone="white", case="mixed")
            elif st == "bubble":
                add("bubble", text=short(t, 90), at_word=0, x=min(0.8, hero_x + 0.22), y=0.22, size="small")
            elif st == "quote_badge":
                add(st, text=short(t, 40), at_word=0, x=tx, y=0.3, rot=-3)
            else:
                add(st, text=short(t).upper(), at_word=0, tone="white", x=0.5 if len(short(t)) > 18 else tx, y=ty)
        elif main == "CTA" and re.search(r"subscri", t, re.I) and not self.subscribed:
            self.subscribed = True
            add("subscribe", text="Ask the hard questions with us.", at_word=next((w for w in ws if w.lower().startswith("subscri")), 0), y=0.86)
        elif main == "CTA" and re.search(r"comment|let me know|tell me", t, re.I):
            add("ui", text=key_phrase(t, 4)[0].title(), at_word=key_phrase(t)[1], shape="alert", sub="COMMENT BELOW", x=0.5, y=0.85)
        elif main == "NUM":
            n = numbers_in(t)
            after = next((x for x in ws[ws.index(n[0][0]) + 1:] if x.lower() not in NUM_WORDS), "") if n and n[0][0] in ws else ""
            if after.lower() in STOP or after.lower() in WEAK:
                after = ""
            small = n and n[0][1].isdigit() and int(n[0][1].replace(",", "")) <= 12
            if (small and not after and not (s.get("m") or {}).get("title")) or any(x in ("number", "count_tiles", "big_word") for x in self.pick.seq[-4:]):
                self.generic(s, t, ws, main, tx, ty, add)
                return out
            if not after and (s.get("m") or {}).get("title"):
                after = re.sub(r"[\d,]+", "", s["m"]["title"]).strip()
            style = self.pick.pick(["number", "count_tiles"] if small else (["number"] if after else ["number", "big_word"]))
            if style == "big_word":
                add("big_word", text=n[0][1], at_word=n[0][0], tone="gold", anim="slam_big", x=0.5, y=0.42)
            elif style == "count_tiles":
                add("count_tiles", text=after.upper(), to=int(n[0][1].replace(",", "")), at_word=n[0][0], x=tx, y=0.4)
            else:
                add("number", text=n[0][1], at_word=n[0][0], sub=after.lower(), x=tx, y=0.34)
        elif main == "LIST" and list_items(t) and not re.search(r"\b(comment|subscrib|tell me|let me know|type)\b", t, re.I) \
                and not find_people(t, self.people):  # "Meet Daniel, nineteen, ..." introduces a person; it is no list
            items = list_items(t)
            style = self.pick.pick(["numbered", "checklist", "stack", "sticky"] + (["pyramid"] if len(items) == 3 else []))
            iw = [words_of(i)[0] for i in items]
            if style in ("sticky", "pyramid"):
                add(style, text="", items=[short(i, 18).upper() for i in items[:4]], item_words=iw[:4], number=1, at_word=iw[0], x=tx, y=0.45)
            elif style == "stack":
                add("stack", text=" · ".join(items[:3]).upper(), at_word=iw[0], x=tx, y=0.42, build=True)
            else:
                add(style, text="", items=[i.upper() for i in items], item_words=iw, at_word=iw[0], x=tx, y=0.42)
        elif main == "TIME" and self.pick.sig_used < self.pick.sig_cap:
            phrase = " · ".join(w.upper() for w in ws if re.match(r"\d|year|day|night|morning|later|centur|AD|BC", w, re.I))[:30]
            self.pick.sig_used += 1
            add("date_stamp", text=phrase or key_phrase(t)[0], at_word=0, x=0.16, y=0.1)
        elif main == "Q" and (s.get("m") or {}).get("title"):  # the meaning pass wrote the question title
            ttl = s["m"]["title"].upper()
            st = self.pick.pick(["keyword", "quiet", "stack"])
            add(st, text=ttl, at_word=device_brain._anchor(t, ttl) or 0, x=tx if len(ttl) <= 18 else 0.6, y=ty, tone="white" if st == "quiet" else "orange")
        elif main == "Q":
            ph, an = key_phrase(t, 3)
            one = ph.split()[0] if ph else ""
            style = self.pick.pick(["quiet", "caption_bar", "keyword", "quote_badge"] + (["big_word"] if 3 <= len(one) <= 4 and not re.search(r"\b(comment|type|subscrib)", t, re.I) else []))
            kw = {"quiet": dict(text=short(t, 28).upper(), at_word=an, tone="white", y=0.22 if has_hero else 0.5, x=tx),
                  "caption_bar": dict(text=short(t, 48).upper(), at_word=0, edge="top", tone="white"),
                  "keyword": dict(text=ph + "?", at_word=an, x=tx, y=ty),
                  "quote_badge": dict(text=short(t, 40), at_word=0, x=tx, y=0.3, rot=-3),
                  "big_word": dict(text=one + "?", at_word=an, tone="orange", anim="slam_big", x=0.5, y=0.42)}[style]
            add(style, **kw)
            if has_hero:
                add("emote", text="?", at_word=an, x=hero_x + 0.1, y=0.14)
        elif main == "CON":
            m = re.search(r"\bnot\b(.+?)\bbut\b(.+)", t, re.I)
            if m:
                a, b = key_phrase(m.group(1), 1)[0], key_phrase(m.group(2), 1)[0]
                add("equation", text=a, shape="≠", items=[b], at_word=key_phrase(m.group(2), 1)[1], x=tx, y=ty)
            else:
                self.generic(s, t, ws, main, tx, ty, add)
                return out
        elif main == "WORD":
            q = re.search(r"[\"“']([^\"”']{2,20})[\"”']", t) or re.search(r"\b(?:Hebrew|Greek|Aramaic),?\s+(?:word\s+)?(?:is\s+)?(\w+)", t)
            mean = re.search(r"means? (?:\"|“)?([\w ]{2,24})", t)
            orig = (q.group(len(q.groups())) if q else key_phrase(t, 1)[0]).strip()
            badge = next((re.sub(r"^\[\[BADGE:\s*|\]\]$", "", c) for c in s.get("cues", []) if str(c).startswith("[[BADGE:")), "")
            if badge and len(badge.split()) == 1:  # the script names the word itself ([[BADGE: ABBA]]): show that word
                orig = badge
            if orig.lower() in ("hebrew", "greek", "aramaic", "word"):
                orig = next((w for w in ws if w.lower() not in ("hebrew", "greek", "aramaic", "word") and w[0].isupper() and w != ws[0]), "") \
                    or key_phrase(re.sub(r"(?i)\b(hebrew|greek|aramaic|word)\b", "", t), 1)[0]
            st = self.pick.pick(["word_study", "equation", "dict", "stack"])
            if st == "dict":
                add("dict", text=(mean.group(1) if mean else orig).strip(), original=orig,
                    defs=[(mean.group(1) if mean else short(t, 40)).strip()], at_word=0, x=tx, y=0.42)
            elif st == "equation" and mean:
                add(st, text=orig.upper(), shape="=", items=[mean.group(1).upper()], at_word=0, x=tx, y=ty)
            elif st != "word_study":
                add("stack", text=orig.upper(), at_word=0, x=tx, y=ty)
            else:
              add("word_study", text=orig, sub=(mean.group(1) if mean else "").strip(), trait=(mean.group(1) if mean else "").upper(),
                at_word=next((w for w in ws if w.lower() == orig.split()[0].lower()), 0), item_words=[ws[-1]], x=tx, y=0.42)
        elif main in ("ARG", "CAUSE", "CLAIM", "SUM", "GOD", "OBJ", "ACT", "EMO", "PLACE", "PER", "LINK", "HOOK", "CTA", "LIST", "TIME"):
            self.generic(s, t, ws, main, tx, ty, add)
        return out

    # menus per sentence type (2026-12-12: wide variety across Templates + Ref10 + GeoDevices so basic titles never repeat)
    MENUS = {"ARG": ["evidence", "reasons", "document", "quote_badge", "typewriter", "stack", "keyword", "caption_bar"],
             "CAUSE": ["branch", "progress", "equation", "typewriter", "stack", "keyword"],
             "EMO": ["pause", "quiet", "typewriter", "stack", "caption_bar", "big_word"],
             "GOD": ["shape", "quiet", "keyword", "badge", "caption_bar", "big_word", "stack"],
             "SUM": ["sticky", "badge", "reasons", "evidence", "stack", "caption_bar", "quiet"],
             "ACT": ["stack", "keyword", "typewriter", "quiet", "caption_bar", "big_word"],
             "CON": ["split", "equation", "quote_badge", "keyword", "stack", "big_word", "quiet"],
             "LINK": [], "PER": [], "PLACE": [], "OBJ": []}
    DEFAULT_MENU = ["typewriter", "badge", "shape", "stack", "keyword", "caption_bar", "quiet", "quote_badge", "big_word"]

    def generic(self, s, t, ws, main, tx, ty, add):
        m = s.get("m") or {}
        if m.get("type") in ("STORY", "ANALOGY") and not m.get("title"):
            return  # the AI meaning pass: the picture tells it
        if getattr(self, "_story", False) and main in ("ACT", "EMO", "PER", "PLACE", "CLAIM", "OBJ", "LINK", "HOOK"):
            return  # story shot: the character's picture tells it; no title just to fill space (owner 2026-12-10)
        ph, an = key_phrase(t, 2)
        idea = ((m["title"].upper(), device_brain._anchor(t, m["title"]) or an) if m.get("title")
                else None if m else device_brain.idea_title(t, getattr(self, "_scene_assets", [])))
        if idea:  # title = the idea whose symbol is on screen now (keyword + its picture, never a vague phrase)
            ph, an = idea
        elif len(ph) <= 3 or (len(ph.split()) == 1 and ph.lower() in COMMON):  # one weak / common word says nothing
            ph = short(t, 28).upper()
        opts = list(self.MENUS.get(main, self.DEFAULT_MENU))
        if idea:  # an idea title stands alone: no full-sentence bar / sentence badge / tiny 1-circle badge
            opts = [o for o in opts if o not in ("caption_bar", "big_word", "quote_badge", "evidence", "branch", "equation", "document", "badge")] or ["typewriter", "shape", "keyword", "stack"]
        if not opts or (len(ws) < 6 and main == "ACT"):
            return
        one = ph.split()[0]
        opts = [o for o in opts if not (o == "big_word" and (not 3 <= len(one) <= 4 or main == "CTA")) and not (o == "equation" and len(ph.split()) < 2) and not (o == "shape" and len(ph) > 10) and not (o == "reasons" and getattr(self, "_world", "PAPER") != "PAPER")]
        style = self.pick.pick(opts or ["stack"])
        tone = {"GOD": "gold", "CON": "red", "EMO": "white"}.get(main, "orange")
        if style == "quote_badge":
            add(style, text=short(t, 40), at_word=0, x=tx, y=0.3, rot=-3)
        elif style == "typewriter":
            add(style, text=ph if len(ph) >= 8 else short(t, 36).upper(), at_word=0, x=tx, y=0.28, size="s")
        elif style == "badge":
            bparts = [key_phrase(p, 1)[0] for p in re.split(r"[,;]|\band\b", t, flags=re.I) if words_of(p)][:3]
            add(style, text="", items=bparts if len(bparts) >= 2 else [ph], at_word=an, x=tx, y=0.28, size="s")
        elif style == "shape":
            add(style, text=ph, at_word=an, x=tx, y=0.32, r=0.16)
        elif style == "pause":
            add(style, text=ph, at_word=an, x=tx, y=0.45)
        elif style == "reasons":
            self.evidence_n = getattr(self, "evidence_n", 0) + 1
            add(style, text=ph, number=self.evidence_n, items=[short(t, 34)], at_word=an, x=tx, y=0.38)
        elif style == "sticky":
            parts = [key_phrase(p, 2)[0] for p in re.split(r"[,;]", t) if words_of(p)][:3]
            add(style, text="", items=parts if len(parts) >= 2 else [ph, short(t, 22).upper()], at_word=an, x=tx, y=0.46)
        elif style == "split":
            parts = [key_phrase(p, 1)[0] for p in re.split(r"\b(?:but|yet|while|instead)\b", t, flags=re.I) if words_of(p)][:2]
            add(style, text=ph, items=parts if len(parts) == 2 else [ph, "REALITY"], traits=["red", "blue"], at_word=an, x=0.5, y=0.5)
        elif style == "progress":
            parts = [key_phrase(p, 1)[0] for p in re.split(r"\b(?:because|so|therefore)\b", t, flags=re.I) if words_of(p)][:2]
            add(style, text="", items=parts if len(parts) == 2 else [ph, "EFFECT"], number=2, at_word=an, x=0.5, y=0.84)
        elif style == "document":
            add(style, text=ph, sub=s.get("ref") or "SCRIPTURE NOTE", items=[short(t, 56)], at_word=an, x=0.5, y=0.5)
        elif style == "branch":
            parts = [key_phrase(p, 1)[0] for p in re.split(r"\b(?:because|so|therefore)\b", t, flags=re.I) if words_of(p)][:2]
            add(style, text=parts[0] if parts else ph, items=parts[1:] or [ph], at_word=an, x=tx, y=0.5)
        elif style == "equation":
            add(style, text=ph.split()[0], shape="=", items=[ph.split()[-1]], at_word=an, x=tx, y=ty)
        elif style == "big_word":
            add(style, text=one, tone="gold" if tone == "gold" else ("red" if tone == "red" else "orange"), anim="slam_big", at_word=an, x=0.5, y=0.42)
        elif style == "evidence":
            self.evidence_n = getattr(self, "evidence_n", 0) + 1
            add(style, ref="POINT", number=self.evidence_n, text=ph, sub=short(t, 70), trait=s.get("ref") or "", at_word=an)
        elif style == "caption_bar":
            add(style, text=short(t, 34).upper(), at_word=an, edge="top", tone="white", size="small")
        elif style == "quiet":
            qtone = "dark" if getattr(self, "_world", "PAPER") == "PAPER" else "white"
            add(style, text=ph, at_word=an, tone=qtone, x=tx if len(ph) <= 16 else 0.62, y=ty)
        elif style == "keyword":
            sub_txt = ""
            if len(ph) <= 18 and len(ws) >= 6 and main not in ("CTA", "LINK"):
                tail = [w for w in ws if w.lower() not in set(ph.lower().split()) and w.lower() not in STOP][-3:]
                if len(tail) >= 2:
                    sub_txt = " ".join(tail).title()[:24]
            add(style, text=ph, sub=sub_txt, at_word=an, x=tx, y=ty, tone=tone, build=True)
        else:
            add(style, text=ph, at_word=an, x=tx, y=ty, build=True)

    # ---------------------------------------------------------- build
    def build(self):
        sc = self.script["scenes"]
        shots = self.plan_shots()
        scenes, prev_bg = [], None
        first_of_ch = set()
        last_named = {}
        for k, s_ in enumerate(sc):
            for p_, _ in find_people(s_["text"], self.people):
                if "(modern)" not in p_["sheet"] and p_["name"].upper() not in {n for n, _ in self.script["cast"]}                         and self.theme["people"].get(p_["name"], 0) >= 3:  # only main characters, not names said in passing
                    last_named[k] = p_["name"]
        for shot in shots:
            self.shot_i += 1
            self.last_person = next((last_named[kk] for kk in range(shot["k0"] - 1, max(-1, shot["k0"] - 6), -1) if kk in last_named), None)
            bg, world, freeze = self.shot_background(shot, prev_bg)
            same_bg = bg == prev_bg
            camera = self.camera(same_bg and not freeze)
            k0 = shot["k0"]
            first_s = sc[k0]
            main0 = first_s["types"][0]
            # hero of the shot: person named in its first sentence > the speaker > the chapter's protagonist (story shots)
            # > the presenter (argument / board shots)
            hero, hero_is_presenter = None, False
            per = find_people(first_s["text"], self.people)
            spk = next((p for p in self.people if p["name"].upper() == first_s["speaker"]), None)
            prot = self.theme["protagonist"].get(shot["chapter"]) or self.theme["video_protagonist"]
            me = first_s["speaker"] == "NARRATOR" and re.search(r"\b(I|I'm|I'll|I've|me|my|let me|let's|we'll|we're)\b", first_s["text"], re.I)
            if spk:  # the person speaking this line is the hero of its shot
                hero = self.person_asset(spk, first_s["text"])
            elif per and not me and not (world == "PAPER" and "(modern)" not in per[0][0]["sheet"]
                                         and per[0][0]["name"].upper() not in {n for n, _ in self.script["cast"]}):
                hero = self.person_asset(per[0][0], first_s["text"])
            elif me or main0 in ("LINK", "CTA", "CLAIM", "ARG", "CAUSE", "SUM", "WORD", "Q", "LIST", "NUM") or freeze or not prot:
                hero = self.presenter()
                hero_is_presenter = True
            else:
                modern = self.theme["cast_protagonist"].get(shot["chapter"])
                if world == "PAPER" and modern:
                    prot = modern
                elif world == "PAPER":
                    prot = None  # a modern room never gets a Bible figure
                elif re.search(r"\b(he|him|his)\b", first_s["text"], re.I) and self.last_person:
                    prot = self.last_person  # the pronoun points at the last person named before this line
                if prot:
                    hero = self.person_asset(next(p for p in self.people if p["name"] == prot), first_s["text"])
                else:
                    hero = self.presenter()
                    hero_is_presenter = True
            m0 = first_s.get("m") or {}
            will_pic = bool(not shot.get("brain") and not freeze and m0.get("show") and main0 in PIC_TYPES and m0.get("type") in PIC_TYPES and not m0.get("who"))
            if hero_is_presenter and not freeze and world != "PAPER" and not will_pic:
                # editor rule (2026-12-09): the presenter lives in his own set, never inside a Bible painting.
                # A held story painting goes on without a hero ONLY if it has props/brain; else cut to his set.
                has_props = bool(self.meaning_props(first_s) if first_s.get("m") else find_objects(first_s["text"]))
                if same_bg and (has_props or shot.get("brain")):
                    hero, hero_is_presenter = None, False
                else:
                    bg, world = ("bg-builtin-desk" if self.shot_i % 2 else "bg-builtin-library"), "PAPER"
                    same_bg = prev_bg == bg
                    camera = self.camera(same_bg)
            if hero and not hero_is_presenter and world != "PAPER" and any(
                    p_["name"].upper() in hero.upper().replace("-", " ").split() and ("(modern)" in p_["sheet"] or p_["name"].upper() in {n for n, _ in self.script["cast"]})
                    for p_ in self.people):
                bg, world, same_bg = "bg-builtin-library", "PAPER", prev_bg == "bg-builtin-library"
                camera = self.camera(same_bg)
            who = ((first_s.get("m") or {}).get("who") or "").strip()
            if who:  # the meaning pass says who is on screen (Paul quoting "the Lord Jesus" is Paul, not Jesus)
                if who.lower() == "none":
                    hero, hero_is_presenter = None, False
                elif who.lower() == "presenter":
                    hero, hero_is_presenter = self.presenter(), True
                    if world != "PAPER":  # the presenter never stands inside a Bible painting
                        bg, world, freeze = ("bg-builtin-desk" if self.shot_i % 2 else "bg-builtin-library"), "PAPER", False
                        same_bg = prev_bg == bg
                        camera = self.camera(same_bg)
                else:
                    pw = next((p for p in self.people if p["name"].lower() == who.lower()), None) or \
                        {"name": who.title(), "sheet": f"{who.title()}, a Bible-era figure", "poses": []}
                    hero, hero_is_presenter = self.person_asset(pw, first_s["text"]), False
            # Ref 2 look (owner 2026-12-10 "editing boring"): a meaning sentence gets ONE BIG moving picture as the hero of
            # the shot, not the presenter with small stickers. Story / person / dialogue / asks keep their people.
            self._pic = None
            if will_pic:
                ob, _at = self.meaning_props(first_s)[0]
                hero = self.use_asset(self.prop_id(ob["id"], shot["chapter"]), "pr", draw=ob.get("draw", ""), accent=ob.get("accent", ""),
                                      real_height=ob.get("real_height"))
                hero_is_presenter = False
                self._pic = {"id": ob["id"], "thing": ob["words"][0]}
                if bg in ("bg-builtin-desk", "bg-builtin-library", "bg-builtin-night"):
                    bg, world = ("bg-builtin-grid" if self.shot_i % 2 else "bg-builtin-bible_page"), "PAPER"
                    same_bg = prev_bg == bg
                    camera = self.camera(same_bg)
            stage = shot.get("brain")
            if stage:  # brain device shot: the device owns the frame ("solo") or shares it with one hero ("hero")
                freeze = False
                if stage == "solo":
                    hero, hero_is_presenter = None, False
                    mood_txt = f"{first_s['text']} {(first_s.get('m') or {}).get('core', '')}"
                    is_dark_mood = bool(re.search(r"\b(night|dark|cosmos|stars|eclipse|curse|grave|hell|death|shadow|terror)\b", mood_txt, re.I)) or main0 == "EMO"
                    bg, world = ("bg-builtin-night" if is_dark_mood else ["bg-builtin-grid", "bg-builtin-bible_page"][self.shot_i % 2]), "PAPER"
                elif not hero or world != "PAPER":
                    hero, hero_is_presenter = self.presenter(), True
                    bg, world = (["bg-builtin-grid", "bg-builtin-bible_page", "bg-builtin-library"][self.shot_i % 3]), "PAPER"
                same_bg = prev_bg == bg
                camera = {"move": ["push_in", "drift", "pull_out"][self.shot_i % 3], "amount": 1.04}
            texts_planned = True
            hero_x = 0.24 if texts_planned else 0.5
            slots = [0.6, 0.82]  # planfile lock 2026-12-10: max 2 props per scene, so 2 clean slots (no overlap)
            occupied = {}  # slot x -> (layer dict, scene k)
            shot_adds = 0
            ch_objs = [o for o in self.theme["chapter_objects"].get(shot["chapter"], [])]
            on_screen = []
            self._world = world
            for j, k in enumerate(shot["ks"]):
                s = sc[k]
                types = s["types"]
                self.pick.chapter(s["chapter"])
                ws = words_of(s["text"])
                layers, texts, sfx, notes = [], [], [], []
                cut_sfx = None
                if j == 0:
                    if not freeze:
                        layers.append({"asset": bg, "role": "bg", "x": 0.5, "feet_y": 0.95, "height": 1.0, "enter": {"type": "cut"}})
                        amb = ambient_for(bg, world) if world not in FX_FOR and not stage else None
                        if amb:  # Ref 2 look: an outdoor painting is never still (clouds drift, stars twinkle, rain falls)
                            layers.append({"asset": f"fx-builtin-{amb[0]}", "role": "fx", "x": 0.5, "feet_y": amb[1], "height": amb[2], "enter": {"type": "cut"}})
                        if world in FX_FOR:
                            fx, fy, fh = FX_FOR[world]
                            layers.append({"asset": f"fx-builtin-{fx}", "role": "fx", "x": 0.5, "feet_y": fy, "height": fh, "enter": {"type": "cut"}})
                    if hero and self._pic:
                        L = {"asset": hero, "role": "hero", "x": hero_x, "feet_y": 0.93, "height": self.fit_height(hero, 0.56),
                             "motion": pic_motion(self._pic["thing"]), "enter": {"type": "cut"}, "_pic": True}
                        layers.append(L)
                        on_screen.append(hero)
                        self._pic_layer = L
                    elif hero:
                        enter = {"type": "slide_up", "at_word": 0} if freeze else {"type": "cut"}
                        wide = not hero_is_presenter and self.fit_height(hero, 0.66) < 0.5
                        L = {"asset": hero, "role": "hero", "x": hero_x if not freeze else 0.82, "feet_y": 1.0 if hero_is_presenter else (0.9 if wide else 0.98),
                             "height": 0.74 if hero_is_presenter else self.fit_height(hero, 0.66), "motion": "idle_bob", "enter": enter}
                        if hero_is_presenter and len(ws) > 6:
                            L["poses"] = [{"asset": self.presenter(p), "at_word": (i + 1) * len(ws) // 3}
                                          for i, p in enumerate(["point", "think"])]
                        layers.append(L)
                        on_screen.append(hero)
                        if enter.get("at_word") is not None:
                            sfx.append({"id": "whoosh_soft", "at_word": enter["at_word"]})
                    if not freeze and world in FG_POOLS and not same_bg and not stage and self.shot_i % 2 == 0:
                        fg_pool = [f for f in FG_POOLS[world] if f != getattr(self, "_last_fg", None)] or FG_POOLS[world]
                        fg_id = fg_pool[(self.shot_i // 2) % len(fg_pool)]
                        self._last_fg = fg_id
                        fg_kind = "ch" if fg_id.startswith("ch-") else "pr"
                        fg = self.use_asset(fg_id, fg_kind, draw="dark blurred foreground framing", real_height=0.9)
                        layers.append({"asset": fg, "role": "fg", "x": 0.97 if hero_x < 0.5 else 0.03, "feet_y": 1.04, "height": 0.5,
                                       "blur": 8, "motion": "drift", "enter": {"type": "cut"}})
                    if k > 0:
                        cut_sfx = {"id": "whip" if freeze else ["whip", "hit", "swoosh_up", "whip"][self.shot_i % 4],
                                   "at_word": 0, "cut": True, "gain_db": 7, "pre_roll": False}  # ON the cut frame, crisp high-band punch
                if j == 0 and not freeze and same_bg and self.carry and not stage:
                    for L0 in self.carry[-1:]:  # one carried prop, so a new one can join it
                        if L0["asset"] in on_screen:
                            continue
                        L = dict({kk: vv for kk, vv in L0.items() if kk not in ("enter", "exit")}, enter={"type": "cut"})
                        L["x"] = slots[len([x for x in occupied])] if len(occupied) < len(slots) else L["x"]
                        occupied[L["x"]] = (L, k - 1)
                        layers.append(L)
                        on_screen.append(L["asset"])
                        notes.append(f"carried {L['asset']}")
                if j == 0 and not freeze and not stage and not first_s.get("m"):  # AI meaning pass: no symbol guess
                    named_in_shot = any(find_objects(sc[kk]["text"]) for kk in shot["ks"])
                    op_icon = {"GOD": "god", "VERSE": "prayer", "Q": "question", "NUM": "number", "ARG": "wrong", "CON": "wrong",
                               "EMO": "tears", "PLACE": "map", "SUM": "check", "LIST": "number", "CAUSE": "arrow", "CTA": "heart"}.get(main0)
                    if "GOD" in first_s["types"]:
                        op_icon = "god"
                    oid = LEX["icons"].get(op_icon) if op_icon else self.theme["chapter_icons"].get(shot["chapter"])
                    if oid and (oid == self.last_opener or (named_in_shot and op_icon is None)):
                        oid = None
                    if oid and self.obj_count[oid] >= 3:
                        oid = None  # an unnamed symbol shows at most 3 times a video (variety, not 14 copies)
                    if oid and op_icon in ("question", "wrong", "arrow", "check", "heart"):  # no filler (owner 2026-12-10)
                        ft = FILLER_TRIG.get(op_icon, "")
                        if not any(re.fullmatch(r"(?i)" + ft, w) for w in ws) or (op_icon == "question" and not first_s["text"].strip().endswith("?")):
                            oid = None
                    if oid and oid not in on_screen and self.fresh(oid) and sum(1 for L_ in layers if L_["role"] == "support") < 2:
                        self.recent[oid] = self.shot_i
                        ob = next((o for o in LEX["objects"] if o["id"] == oid), {"id": oid, "draw": op_icon or "symbol", "accent": "", "real_height": 0.16})
                        self.obj_count[oid] += 1
                        aid = self.use_asset(self.prop_id(oid, s["chapter"]) if not oid.startswith("ch-") else oid, "ch" if oid.startswith("ch-") else "pr", draw=ob.get("draw", ""), accent=ob.get("accent", ""), real_height=ob.get("real_height"))
                        x = slots[-1]
                        # the symbol pops on the word that calls for it (God / question / number …), else on the key word
                        trig = {"god": r"God|Lord|Father|Spirit", "question": FILLER_TRIG["question"], "number": r"\d+|" + "|".join(NUM_WORDS),
                                "tears": "|".join(EMO_WORDS), "map": "|".join(w for p_ in LEX["places"] for w in p_["words"]),
                                "wrong": FILLER_TRIG["wrong"], "arrow": FILLER_TRIG["arrow"], "prayer": r"pray\w*|prayer"}.get(op_icon or "", "")
                        tw = next((w for w in ws[1:] if trig and re.fullmatch(r"(?i)" + trig, w)), None) or key_phrase(first_s["text"])[1]
                        L = {"asset": aid, "role": "support", "x": x, "feet_y": 0.84, "height": 0.22, "motion": "float",
                             "enter": {"type": "pop", "at_word": tw}}
                        occupied[x] = (L, k - 1)
                        layers.append(L)
                        on_screen.append(aid)
                        sfx.append({"id": self.sfx_for(aid), "at_word": tw})
                        notes.append(f"shot symbol {aid} on '{tw}'")
                        self.last_opener = oid
                # second person named -> support figure next to the hero
                ppl = [] if stage or (s.get("m") or {}).get("who") else find_people(s["text"], self.people)  # 'who' decides
                for p, anchor in ppl[1:2] if hero else ppl[:1]:
                    if sum(1 for L_ in layers if L_["role"] == "support") >= 2:
                        break
                    if "(modern)" in p["sheet"] and world != "PAPER":  # a modern person never stands inside a Bible painting
                        continue
                    pid = self.person_asset(p, s["text"])
                    if pid in on_screen:
                        continue
                    layers.append({"asset": pid, "role": "support", "x": 0.43 if hero else 0.5, "feet_y": 0.98, "height": 0.6,
                                   "motion": "idle_bob", "enter": {"type": "slide_r", "at_word": anchor}})
                    texts.append({"style": "label", "text": p["name"].upper(), "at_word": anchor, "x": 0.43 if hero else 0.5, "y": 0.3, "size": "small"})
                    self.pick.note("label")
                    sfx.append({"id": "pop", "at_word": anchor})
                    on_screen.append(pid)
                    notes.append(f"person {p['name']} on '{anchor}'")
                if ppl and hero and hero.startswith("ch-") and not hero_is_presenter and j == 0 and ppl[0][0]["name"].lower() in hero:
                    texts.append({"style": "label", "text": ppl[0][0]["name"].upper(), "at_word": ppl[0][1], "x": hero_x, "y": 0.26})
                    self.pick.note("label")
                # Ref 2 look: in a picture-hero shot every meaning sentence brings its own BIG picture (the old one leaves)
                if self._pic and not stage and s.get("m") and s["m"].get("show") and types[0] in PIC_TYPES and s["m"].get("type") in PIC_TYPES:
                    mp = self.meaning_props(s)
                    if mp and j == 0:
                        self._pic_used = (s["text"], mp[0][0]["words"][0])
                    elif mp:
                        ob, at = mp[0]
                        aid = self.use_asset(self.prop_id(ob["id"], s["chapter"]), "pr", draw=ob.get("draw", ""), accent=ob.get("accent", ""),
                                             real_height=ob.get("real_height"))
                        if aid not in on_screen:
                            old = self._pic_layer
                            layers.append(dict({kk: vv for kk, vv in old.items() if kk not in ("enter", "exit", "_mapped")},
                                               enter={"type": "cut"}, exit={"at_word": at}))
                            NL = {"asset": aid, "role": "hero", "x": old["x"], "feet_y": 0.93, "height": self.fit_height(aid, 0.56),
                                  "motion": pic_motion(ob["words"][0]), "enter": {"type": ["pop", "grow", "rise", "drop"][self.shot_i % 4], "at_word": at},
                                  "_pic": True}
                            layers.append(NL)
                            on_screen.append(aid)
                            self._pic_layer = NL
                            self._pic_used = (s["text"], ob["words"][0])
                            sfx.append({"id": ["swoosh_up", "whip", "whoosh_soft"][self.shot_i % 3], "at_word": at})  # library sounds only (0 credits)
                            notes.append(f"big picture {aid} on '{at}'")
                # props: named objects first (on their word), then a type icon if the recipe wants more
                rule = GRAMMAR["director_rules"].get(types[0], {"props": [1, 2]})
                pmin, pmax = rule["props"]
                pmax = min(pmax, 3)
                want = max(2, pmin) if types[0] not in ("DIAL", "LINK", "EMO") else max(1, pmin)  # owner 2026-12-10: max meaningful props
                new_props = []
                for ob, anchor in ([] if stage else self.meaning_props(s) if s.get("m") else find_objects(s["text"]) + self.extra_objects(s["text"])):
                    if len(new_props) >= pmax:
                        break
                    if ob["id"] in on_screen:
                        continue
                    new_props.append((ob, anchor, ob.get("label") is not None if s.get("m") else True))
                if not stage and not s.get("m") and len(new_props) < want and (len(on_screen) < 3 or shot_adds < 2):
                    icon = {"Q": "question", "NUM": "number", "GOD": "god", "EMO": "tears", "CON": "wrong", "VERSE": None,
                            "CLAIM": None, "CAUSE": "arrow", "PLACE": "map", "SUM": "check", "CTA": "heart", "ARG": None,
                            "WORD": None, "LIST": "number"}.get(types[0])
                    if types[0] == "GOD" or "GOD" in types:
                        icon = "god"
                    trig = {"question": FILLER_TRIG["question"], "god": r"God|Lord|Father", "tears": "|".join(EMO_WORDS), "number": r"\d|" + "|".join(NUM_WORDS),
                            "wrong": FILLER_TRIG["wrong"], "arrow": FILLER_TRIG["arrow"], "map": "|".join(w for p in LEX["places"] for w in p["words"]),
                            "check": FILLER_TRIG["check"], "heart": FILLER_TRIG["heart"]}.get(icon or "", "")
                    tw = next((w for w in ws if trig and re.fullmatch(r"(?i)" + trig, w)), None) if icon else None
                    if icon == "question" and not s["text"].strip().endswith("?"):
                        tw = None  # a question mark only on a real question
                    if icon and tw:
                        iid = LEX["icons"][icon]
                        ob = next((o for o in LEX["objects"] if o["id"] == iid), {"id": iid, "draw": icon, "accent": "", "real_height": 0.14})
                        if iid not in on_screen and self.fresh(iid) and self.obj_count[iid] < 3:
                            new_props.append((ob, tw, False))
                if not stage and s.get("m") and not new_props and not hero and not s.get("cont") and j == 0:
                    # Never leave a standalone shot as an empty landscape with only a floating title
                    for ob, anchor in (find_objects(s["text"]) + self.extra_objects(s["text"]))[:1]:
                        if ob["id"] not in on_screen and not any(av in ob["id"] for av in (s["m"].get("avoid") or [])):
                            new_props.append((ob, 0, True))
                new_props = new_props[:max(0, 4 - shot_adds)] if j > 0 else new_props  # 2-4 entrances inside a held shot
                shot_adds += len(new_props)
                if new_props and self._pic and s.get("m"):  # picture shot: the side image lands in the first third (screen fills early)
                    ob0, a0, n0 = new_props[0]
                    ai = next((i for i, w in enumerate(ws) if str(w).lower() == str(a0).lower()), 0)
                    if ai > len(ws) // 3:
                        new_props[0] = (ob0, ws[max(1, len(ws) // 3)], n0)
                if new_props and s.get("m") and k == shot["k0"] and not hero:  # nobody on screen: the meaning picture
                    ob0, _a0, n0 = new_props[0]                                   # comes in with the shot, not on the last word
                    new_props[0] = (ob0, 0, n0)
                for ob, anchor, named in new_props:
                    self.recent[ob["id"]] = self.shot_i
                    kind = "ch" if ob["id"].startswith("ch-") else "pr"
                    prev = self.obj_seen.get(ob["id"])
                    if prev and prev[2] in on_screen:
                        continue  # already on screen in this shot
                    if any(ob["id"].startswith(k_) and re.search(v_, s["text"], re.I) for k_, v_ in IDIOMS.items()):
                        continue  # 'by heart', 'loves a trap' are not hearts
                    if self.obj_count[ob["id"]] >= (4 if named else 3):
                        continue  # the same thing at most 4x a video (a prayer video must not show 14 praying hands)
                    self.obj_count[ob["id"]] += 1
                    aid = self.use_asset(self.prop_id(ob["id"], s["chapter"]) if kind == "pr" else ob["id"], kind, draw=ob.get("draw", ""), accent=ob.get("accent", ""), real_height=ob.get("real_height"))
                    big = (ob.get("real_height") or 0.2) >= 0.9
                    first_named = named and not any(n_ for _, _, n_ in new_props[:new_props.index((ob, anchor, named))])
                    early_cut = self.minutes < 3 and len(shot["ks"]) == 1 and first_named  # short video: image with the shot
                    if big and aid.startswith("ch-"):  # a crowd / group: heads in a low band, under the text zone
                        L = {"asset": aid, "role": "mid", "x": 0.5, "feet_y": 1.1, "height": 0.34, "motion": "none",
                             "enter": {"type": "cut"} if early_cut else {"type": "rise", "at_word": anchor}}
                    elif big:
                        L = {"asset": aid, "role": "mid", "x": 0.78, "feet_y": 0.9, "height": 0.36, "motion": "none",
                             "enter": {"type": "cut"} if early_cut else {"type": "rise", "at_word": anchor}}
                    else:
                        n_sup = sum(1 for L_ in layers if L_["role"] == "support")
                        free = [x for x in slots if x not in occupied]
                        if free and n_sup >= 2:
                            continue
                        if not free:  # the oldest prop (from an earlier sentence) leaves on this word; its slot is reused
                            olds = [x for x in occupied if occupied[x][1] < k or any(L_ is occupied[x][0] for L_ in layers)]
                            if not olds:
                                continue
                            oldx = min(olds, key=lambda x: occupied[x][1])
                            old_layer, _ = occupied[oldx]
                            if any(L_ is old_layer for L_ in layers):  # it entered in this scene: it just leaves (no 2nd copy)
                                if n_sup >= 2:
                                    continue
                                old_layer["exit"] = {"at_word": anchor}
                            else:
                                if n_sup + 2 > 2:
                                    continue
                                layers.append(dict({kk: vv for kk, vv in old_layer.items() if kk != "enter"}, enter={"type": "cut"},
                                                   exit={"at_word": anchor}))
                            occupied.pop(oldx)
                            free = [oldx]
                        x = free[0]
                        # Catchier, larger hero/featured prop scale (0.26-0.36 when solo, 0.22-0.30 when paired) & dynamic motion
                        base_h = 0.17 + (ob.get("real_height") or 0.2) * 0.48
                        h = max(0.22, min(0.36 if len(new_props) == 1 else 0.30, base_h))
                        ent_kind = ["pop", "rise", "drop", "slide_up", "grow"][(self.shot_i + len(layers)) % 5]
                        L = {"asset": aid, "role": "support", "x": x, "feet_y": 0.90, "height": round(h, 2),
                             "motion": pic_motion(ob["words"][0] if ob.get("words") else aid),
                             "enter": {"type": "cut"} if early_cut else {"type": ent_kind, "at_word": anchor}}
                        occupied[x] = (L, k)
                        if named:
                            L["_named"] = True
                            lab = ob.get("label") or (anchor.upper() if len(str(anchor)) > 3 else ob["draw"].split()[-1].upper())
                            if any(t_.get("style") == "label" and t_.get("text") == lab for t_ in texts):
                                lab = ob["draw"].split()[-1].upper()
                            texts.append({"style": "label", "text": lab, "at_word": anchor, "x": x, "y": 0.87, "size": "small", "anim": "pop"})
                            self.pick.note("label")
                    layers.append(L)
                    on_screen.append(aid)
                    sfx.append({"id": self.sfx_for(aid), "at_word": anchor})
                    notes.append(f"{'named' if named else 'icon'} {aid} on '{anchor}'")
                # text device
                self._story = bool(hero) and str(hero).startswith("ch-") and not hero_is_presenter and world != "PAPER"  # a person, not a picture
                self._scene_assets = [L["asset"] for L in layers]
                for tb in self.text_for(s, types, k, 0.82 if freeze else hero_x, bool(hero), k == 0):
                    if freeze and tb["style"] == "emote":
                        continue
                    if tb["style"] in SIGNATURE and tb["style"] in CARDS and any(t2["style"] in CARDS for t2 in texts):
                        continue
                    texts.append(tb)
                    if tb.get("brain") and len(ws) > 2:  # a device build gets its own accent half-way (owner: max varied SFX)
                        sfx.append({"id": ["riser", "ding", "swoosh_up", "sparkle"][self.shot_i % 4], "at_word": min(len(ws) - 1, max(1, len(ws) // 2))})
                    sfx.append({"id": "tick" if tb["style"] in ("label", "emote") else ("paper_snap" if tb["style"] == "verse_card" else "click"),
                                "at_word": tb.get("at_word", 0)})
                no_main = not [t_ for t_ in texts if t_["style"] != "label"]
                m_ = s.get("m") or {}
                pic_tells = m_.get("type") in ("STORY", "ANALOGY") and not m_.get("title")  # AI meaning pass: picture tells it
                if not pic_tells and ((not texts and not any(L.get("enter", {}).get("type") not in (None, "cut") or k == shot["k0"] for L in layers)) or                         (no_main and len(self.pick.chapter_used - {"label"}) < 5 and len(ws) >= 6)):
                    ph, an = key_phrase(s["text"], 2)
                    if m_.get("title"):
                        ph, an = m_["title"].upper(), device_brain._anchor(s["text"], m_["title"]) or an
                    if len(ph) <= 3:
                        ph = short(s["text"], 28).upper()
                    st = self.pick.pick(["stack", "quiet", "caption_bar", "keyword"])
                    texts.append({"style": st, "text": ph if st != "caption_bar" else short(s["text"], 48).upper(), "at_word": an,
                                  **({"x": 0.7, "y": 0.22} if st != "caption_bar" else {"edge": "top", "tone": "white"})})
                    self.pick.note(st)
                    sfx.append({"id": "click", "at_word": an})
                # one SFX per word (prop sound wins over a text tick), at most one per ~1.7 s of speech
                seen_w, keep = set(), []
                for x in sfx:
                    wi = x["at_word"] if isinstance(x["at_word"], int) else next((i for i, w in enumerate(ws) if w.lower() == str(x["at_word"]).lower()), 0)
                    if any(abs(wi - o) < 3 for o in seen_w):
                        continue
                    seen_w.add(wi)
                    keep.append(x)
                sfx = keep[:max(0 if cut_sfx else 1, int(len(ws) / WPS / 3.9) + (0 if cut_sfx else 1))]  # owner: max varied SFX (30-40/min after engine x1.9)
                if cut_sfx:
                    sfx = [cut_sfx] + [x for x in sfx if not (isinstance(x["at_word"], int) and x["at_word"] == 0)]
                grade = None
                emo = [EMO_WORDS[w.lower()] for w in ws if w.lower() in EMO_WORDS]
                if "EMO" in types and emo and (s.get("m") or {}).get("type", "EMOTION") in ("EMOTION", "STORY"):  # dark grade only for a real dark beat
                    grade = Counter(emo).most_common(1)[0][0]
                    if grade == "glow":
                        grade = "glow"
                scene = {"id": f"s{k + 1:03d}", "speaker": s["speaker"], "text": s["text"], "chapter": s["chapter"],
                         "intent": {"HOOK": "hook", "Q": "question", "VERSE": "scripture", "CON": "contrast", "LIST": "list", "EMO": "emotion_peak",
                                    "WORD": "definition", "CAUSE": "consequence", "SUM": "callback", "GOD": "reveal"}.get(types[0], "explain"),
                         "arousal": 9 if types[0] in ("HOOK", "EMO") else (7 if types[0] in ("Q", "CON", "GOD") else 6),
                         "world": world, "visual_type": {"VERSE": "VT-07", "WORD": "VT-10", "NUM": "VT-10", "LIST": "VT-10", "PLACE": "VT-02",
                                                         "EMO": "VT-03", "DIAL": "VT-06", "GOD": "VT-04", "Q": "VT-06", "CON": "VT-08", "ARG": "VT-06", "ACT": "VT-05",
                                                         "CLAIM": "VT-04" if hero_is_presenter else ["VT-05", "VT-02", "VT-03"][k % 3]}.get(types[0], ["VT-05", "VT-03"][k % 2]),
                         "shot": "close" if types[0] == "EMO" else ("wide" if types[0] == "PLACE" else "medium"), "camera": camera, "layers": layers, "text_blocks": texts, "sfx": sfx,
                         "transition_in": "cut", "cues": s["cues"], "types": types,
                         **({"meaning": {k_: s["m"][k_] for k_ in ("type", "core", "fig", "avoid", "title") if s["m"].get(k_)}} if s.get("m") else {}),
                         "notes": f"{'+'.join(types)}: " + ("; ".join(notes) or "held shot")}
                if grade:
                    scene["grade"] = grade
                if j > 0:
                    scene["cont"] = True
                if j == 0 and freeze:
                    scene["freeze_prev"] = True
                if j == 0 and s["chapter"] not in first_of_ch:
                    first_of_ch.add(s["chapter"])
                    if k > 0:
                        scene["transition_in"] = "dissolve"
                        scene.pop("freeze_prev", None)
                if k == 0:
                    scene["hud"] = False
                if s["pause"]:
                    scene["pause_after"] = s["pause"]
                scenes.append(scene)
                self.decisions.append((scene["id"], "+".join(types), s["text"], hero if j == 0 else "(held)", notes,
                                       [t["style"] for t in texts]))
            prev_bg = bg if not freeze else prev_bg
            if not freeze:
                self.carry = [copy.deepcopy(L) for (L, _) in occupied.values() if L.get("_named")]
            fr = camera.get("frame")
            if fr:  # placements were made in screen zones; the painting is cropped, so map them into the painting
                fx, fy, z = fr["x"], fr["y"], fr["zoom"]
                for scn in scenes[-len(shot["ks"]):]:
                    for L in scn["layers"]:
                        if L["role"] in ("bg", "fx", "fg") or L.get("_mapped"):
                            continue
                        L["x"] = round(fx + (L["x"] - 0.5) / z, 3)
                        L["feet_y"] = round(fy + (L["feet_y"] - 0.5) / z, 3)
                        L["height"] = round(L["height"] / z, 3)
                        L["_mapped"] = True
        # a freeze shot must not be the first of a chapter / video
        for s in scenes:
            if s.get("freeze_prev") and s["id"] == "s001":
                s.pop("freeze_prev")
        self.signatures(scenes)
        _cta_re = re.compile(
            r"\b(comment(?:\s+(?:below|down|what|which|your|in))?|leave\s+a\s+comment|"
            r"drop\s+(?:a|your)\s+comment|type\s+(?:below|down|in|your|['\"“A-Z0-9])|"
            r"vote(?:\s+(?:below|now|in))?|pause\s+(?:the\s+video|here|right\s+here|now|and))\b",
            re.I,
        )
        for s in scenes[:-1]:
            if _cta_re.search(s["text"]):
                s["pause_after"] = max(float(s.get("pause_after", 0)), 1.0)
            if float(s.get("pause_after", 0)) > 2.0:
                s["pause_after"] = 2.0
        scenes[-1]["pause_after"] = max(3.0, float(scenes[-1].get("pause_after", 0)))
        for s in scenes:
            s.pop("types", None)
            for L in s["layers"]:
                L.pop("_mapped", None)
                L.pop("_named", None)
                L.pop("_pic", None)
        return scenes

    # ---------------------------------------------------------- signature moments (ours; app/planfile.py wants >= 6 kinds)
    def signatures(self, scenes):
        cap = max(3, int(2.5 * self.minutes * 0.6))
        used = Counter(t["style"] for s in scenes for t in s["text_blocks"] if t["style"] in SIGNATURE)
        shots, cur = [], []
        for s in scenes:
            if not s.get("cont"):
                cur = []
                shots.append(cur)
            cur.append(s)
        shot_of = {s["id"]: i for i, sh in enumerate(shots) for s in sh}

        def free_card(s):
            return not any(t["style"] in CARDS for x in shots[shot_of[s["id"]]] for t in x["text_blocks"])

        def room(s, block):  # words left in the shot after the block's word
            sh = shots[shot_of[s["id"]]]
            i = sh.index(s)
            w = words_of(s["text"])
            at = block.get("at_word", 0)
            wi = at if isinstance(at, int) else next((n for n, x in enumerate(w) if x.lower() == str(at).lower()), 0)
            return len(w) - wi + sum(len(words_of(x["text"])) for x in sh[i + 1:])

        def put(s, block, card=False):
            if any(t.get("brain") for t in s["text_blocks"]):
                return False  # a brain device owns its shot (zero overlap)
            if sum(used.values()) >= cap or (card and not free_card(s)):
                return False
            if card and room(s, block) < 15:
                return False
            if card:
                if shots[shot_of[s["id"]]][0].get("freeze_prev"):  # never over a presenter interrupt
                    return False
                s["text_blocks"] = []  # a card is the only text that arrives in its sentence
            s["text_blocks"].append(block)
            if len(s.get("sfx", [])) < 2:
                s.setdefault("sfx", []).append({"id": "sparkle", "at_word": block.get("at_word", 0)})
            used[block["style"]] += 1
            return True

        def first(cond, start=0.0, limit=1):
            out = [s for s in scenes if s.get("_t0", 0) >= start and cond(s)]
            return out[:limit]

        for s, k in zip(scenes, range(len(scenes))):
            s["_t0"] = self.script["scenes"][k]["t0"]
        ws = lambda s: words_of(s["text"])
        # mascot: one per chapter, on the chapter's first question or emotion line (placed on the free corner)
        for ch in {s["chapter"] for s in scenes}:
            for s in first(lambda s: s["chapter"] == ch and s["types"][0] in ("Q", "EMO") and s["_t0"] > 20):
                used_xs = [L["x"] for L in s.get("layers", []) if L.get("role") not in ("bg", "fx", "fg")]
                mx = 0.88 if (used_xs and sum(used_xs) / len(used_xs) < 0.5) else 0.12
                if any(abs(ux - mx) < 0.18 for ux in used_xs):
                    continue
                put(s, {"style": "mascot", "text": "Hmm…" if s["types"][0] == "Q" else "Oh no…", "at_word": ws(s)[-1],
                        "emote": "think" if s["types"][0] == "Q" else "sad", "x": mx, "y": 0.80})
        # guess: the first question after 3 min whose next scene answers it
        for i, s in enumerate(scenes[:-1]):
            opts = re.search(r"\b(\w+)\s+or\s+(\w+)\b", s["text"])
            if s["_t0"] > 180 and s["types"][0] == "Q" and not used["guess"] and opts:
                nxt = scenes[i + 1]["text"].lower()
                ans = next((o for o in opts.groups() if o.lower() in nxt), None)
                if not ans:
                    continue
                ans = ans.upper()
                if put(s, {"style": "guess", "text": short(s["text"]).upper(), "trait": ans, "at_word": 0, "item_words": [ws(s)[-1]]}, card=True):
                    s["pause_after"] = max(s.get("pause_after", 0), 1.0)
                break
        # myth vs Bible: a "not X but Y" contrast
        for s in scenes:
            m = re.search(r"\bnot\b(.+?)\bbut\b(.+)", s["text"], re.I)
            if m and s["types"][0] in ("CON", "CLAIM", "ARG") and not used["myth_bible"]:
                put(s, {"style": "myth_bible", "items": [key_phrase(m.group(1), 3)[0], key_phrase(m.group(2), 3)[0]], "sub": "People say",
                        "at_word": key_phrase(m.group(2), 1)[1], "item_words": [key_phrase(m.group(2), 1)[1]], "ref": ""}, card=True)
        # compare: a sentence with two numbers
        for s in scenes:
            n = numbers_in(s["text"])
            if len(n) >= 2 and not used["compare"] and s["_t0"] > 40:
                vals = [float(re.sub(r"[^0-9.]", "", x[1]) or NUM_WORDS.get(x[0].lower(), 1)) for x in n[:2]]
                put(s, {"style": "compare", "items": [x[1] for x in n[:2]], "values": vals, "text": "", "at_word": n[0][0],
                        "item_words": [x[0] for x in n[:2]]}, card=True)
        # morph: a Hebrew / Greek / Aramaic word in quotes or italics
        for s in scenes:
            m = re.search(r"(Hebrew|Greek|Aramaic)[^\"“]*[\"“]([^\"”]{2,24})[\"”]", s["text"]) or re.search(r"\b(Abba|Yahweh|ekenosen|theon)\b", s["text"])
            if m and used["morph"] < 1 and m.group(m.lastindex).lower() not in ("hebrew", "greek", "aramaic", "word"):
                orig = m.group(m.lastindex)
                mean = re.search(r"means? (?:\"|“)?([\w ]{2,20})", s["text"])
                put(s, {"style": "morph", "original": orig, "text": (mean.group(1) if mean else orig).upper(), "sub": orig.lower(),
                        "at_word": orig.split()[0], "item_words": [orig.split()[0]]})
        # clock: midnight / hour lines
        for s in scenes:
            if re.search(r"\b(midnight|hour|o'clock|dawn)\b", s["text"], re.I) and not used["clock"]:
                put(s, {"style": "clock", "from": 21, "to": 24, "text": "NIGHT", "at_word": next(w for w in ws(s) if re.match(r"midnight|hour|o'clock|dawn", w, re.I)),
                        "r": 0.12, "x": 0.84, "y": 0.3}, card=True)
        # hidden lamp: once, in a wide story shot in the middle of the video
        for s in scenes:
            if self.minutes * 60 * 0.4 < s["_t0"] and s["layers"] and s["layers"][0]["role"] == "bg" and not used["hidden_lamp"]:
                put(s, {"style": "hidden_lamp", "at_word": 0, "x": 0.08, "y": 0.72, "r": 0.035})
        # recap: three earlier heroes / props on the last chapter's first summary or claim line
        last_ch = scenes[-1]["chapter"]
        pics = []
        for s in scenes:
            for L in s["layers"]:
                if L["role"] in ("hero", "support") and not L["asset"].startswith(("ch-presenter", "pr-question", "pr-number", "pr-red-x")) and L["asset"] not in pics:
                    pics.append(L["asset"])
        for s in first(lambda s: s["chapter"] == last_ch and s["types"][0] in ("SUM", "CLAIM", "CAUSE")):
            sel = [pics[int(i * (len(pics) - 1) / 2)] for i in range(3)] if len(pics) >= 3 else pics
            put(s, {"style": "recap", "text": "WHAT WE FOUND", "at_word": 0,
                    "items": [{"asset": a, "label": a.split("-")[1].upper(), "at_word": ws(s)[min(len(ws(s)) - 1, 2 + 2 * i)]} for i, a in enumerate(sel)]}, card=True)
        # choice: the last question of the video becomes a viewer vote
        qs = [s for s in scenes if "?" in s["text"] and s["_t0"] > self.minutes * 60 * 0.5]
        for s in reversed(qs):
            named = [self.person_asset(p_, s["text"]) for p_, _ in find_people(s["text"], self.people)][:2]
            a = named if len(named) == 2 else []  # a vote card only with pictures of what is voted on
            if len(a) == 2 and put(s, {"style": "choice", "text": short(s["text"]).upper(), "at_word": 0,
                                       "items": [{"asset": a[0], "label": "A"}, {"asset": a[1], "label": "B"}]}, card=True):
                break
        # app/planfile.py wants >= 6 kinds: a recap of earlier pictures in the last quarter is always meaningful
        if len([k for k, v in used.items() if v]) < 6 and not used["recap"] and len(pics) >= 3 and self.minutes >= 3:  # no recap in a 1-min clip
            for s in [x for x in scenes if x["_t0"] > self.minutes * 60 * 0.75 and x["speaker"] == "NARRATOR"]:
                sel = [pics[int(i * (len(pics) - 1) / 2)] for i in range(3)]
                if put(s, {"style": "recap", "text": "WHAT WE FOUND", "at_word": 0,
                           "items": [{"asset": a, "label": a.split("-")[1].upper(), "at_word": ws(s)[min(len(ws(s)) - 1, 2 + 2 * i)]} for i, a in enumerate(sel)]}, card=True):
                    break
        # date stamp on the first time line if none yet
        if not used["date_stamp"]:
            for s in first(lambda s: "TIME" in s["types"]):
                put(s, {"style": "date_stamp", "text": key_phrase(s["text"], 3)[0], "at_word": 0, "x": 0.16, "y": 0.1})
        for s in scenes:
            s.pop("_t0", None)

    # ---------------------------------------------------------- plan
    def plan(self):
        scenes = self.build()
        sc = self.script
        first = {}
        for s in scenes:
            first.setdefault(s["chapter"], s["id"])
        chapters = []
        for i, c in enumerate(sc["chapters"]):
            if c["id"] not in first:
                continue
            icon = self.theme["chapter_icons"].get(c["id"])
            if not icon or icon not in self.assets:
                icon = next((L["asset"] for s in scenes if s["chapter"] == c["id"] for L in s["layers"]
                             if L.get("role") in ("hero", "support") and str(L.get("asset", "")).startswith("pr-") and L["asset"] in self.assets), None)
            ch = {"id": c["id"], "title": c["title"], "number": len(chapters) + 1, "first_scene": first[c["id"]]}
            if icon and icon in self.assets:
                ch["icon"] = icon
            chapters.append(ch)
        moods = ["mystery", "tension", "warm", "reverent", "somber", "hopeful", "epic"]
        music, ids = [], [s["id"] for s in scenes]
        for i, ch in enumerate(chapters):
            last = chapters[i + 1]["first_scene"] if i + 1 < len(chapters) else None
            last_id = ids[ids.index(last) - 1] if last else ids[-1]
            mood = "mystery" if i == 0 else ("hopeful" if i == len(chapters) - 1 else moods[1 + (i % 5)])
            music.append({"id": f"m{i + 1:02d}", "first_scene": ch["first_scene"], "last_scene": last_id, "mood": mood, "gain_db": -21})
        cast = {"NARRATOR": {"role": "narrator", "asset": "ch-presenter2-explain-01"}, "VERSE": {"role": "verse"}}
        for name, desc in sc["cast"]:
            if name not in cast:
                p = next((p for p in self.people if p["name"].upper() == name), None)
                cast[name] = {"role": "character", "trait": desc[:80]}
                if p and p["poses"]:
                    cast[name]["asset"] = p["poses"][0]
        for s in scenes:
            if s["speaker"] not in cast:
                cast[s["speaker"]] = {"role": "character"}
        use = Counter(L["asset"] for s in scenes for L in s["layers"] if L["role"] in ("support", "mid", "hero"))
        motifs = [{"id": f"MOT-{a.upper()[3:20]}", "asset": a, "scenes": [s["id"] for s in scenes if any(L["asset"] == a for L in s["layers"])]}
                  for a, c in use.most_common(6) if c >= 3 and not a.startswith("ch-presenter")][:3]
        mix = []
        for ch in chapters:
            sts = sorted({t["style"] for s in scenes if s["chapter"] == ch["id"] for t in s["text_blocks"]})
            refs = sorted({r for st in sts for r in DEVICE_REFS.get(st, "").split("/") if r})
            mix.append(f"Mix {ch['id']}: {', '.join(sts)} — refs {', '.join(refs)} (director.py, visual_grammar rules)")
        weak = sorted(scenes, key=lambda s: (sum(1 for L in s["layers"] if L["role"] in ("support", "mid")), len(s["text_blocks"])))
        assets = []
        order = {"ch": 0, "pr": 1, "bg": 2}
        for aid in sorted(self.assets, key=lambda a: (self.assets[a].get("reused", False), order.get(self.assets[a]["kind"], 3), a)):
            assets.append(dict({"id": aid}, **self.assets[aid], **({"reuse_reason": self.reuse_reason[aid]} if aid in self.reuse_reason else {})))
        return {
            "version": 1,
            "meta": {"meaning_pass": {"entries": sum(1 for x in sc["scenes"] if x.get("m")), "sentences": len(sc["scenes"]),
                                      "problems": self.meaning_problems[:20]},
                     "title": sc["title"], "format": self.fmt, "duration_target_min": round(self.minutes), "fps": 30,
                     "resolution": [1920, 1080], "language": "en", "translation": "WEB", "opening": self.opening,
                     "director": "app/director.py (visual_grammar v1)"},
            "cast": cast, "pronunciations": sc["pron"], "chapters": chapters, "music_segments": music,
            "assets": assets, "motifs": motifs, "scenes": scenes,
            "qc": {"warnings": mix + ["Planned by app/director.py from data/visual_grammar.json — review the decisions in director/decisions.md."],
                   "doubt_scenes": [weak[0]["id"], weak[1]["id"]],
                   "cue_coverage": {"script": sum(len(s["cues"]) for s in scenes), "planned": sum(len(s["sfx"]) + len(s["text_blocks"]) for s in scenes)}},
        }


def keep_voice(plan, old_path: Path):
    """Re-plan of a video whose voice exists: the voice cache key is (text, voice, pronunciation dictionary), so the
    speakers, pronunciation rules and pauses must stay exactly as they were. Only the pictures change."""
    old = json.loads(old_path.read_text(encoding="utf-8"))
    o_sc = old["scenes"]
    if [s["text"] for s in o_sc] != [s["text"] for s in plan["scenes"]]:
        print("voice-from: scene texts differ - the old voice cannot be reused as is (new voice would be paid)")
        return
    plan["pronunciations"] = old.get("pronunciations", [])
    for s, o in zip(plan["scenes"], o_sc):
        s["speaker"] = o["speaker"]
        if o.get("pause_after"):
            s["pause_after"] = o["pause_after"]
        else:
            s.pop("pause_after", None)
    for k, v in old.get("cast", {}).items():
        plan["cast"].setdefault(k, v)
    # voice pieces are grouped by chapter too: same chapters as before (their names and music go with them)
    ids = {a["id"] for a in plan["assets"]}
    for s, o in zip(plan["scenes"], o_sc):
        s["chapter"] = o["chapter"]
    plan["chapters"] = [dict(c, **({} if c.get("icon") in ids else {"icon": None})) for c in old.get("chapters", [])]
    for c in plan["chapters"]:
        if not c.get("icon"):
            c.pop("icon", None)
    plan["music_segments"] = old.get("music_segments", plan["music_segments"])
    plan["scenes"][-1]["pause_after"] = max(3.0, plan["scenes"][-1].get("pause_after", 0))
    print(f"voice-from: speakers, {len(plan['pronunciations'])} pronunciations and pauses copied from {old_path.parent.name}")


def write_outputs(proj: Path, d: Director, plan, copy_assets=False):
    out = proj / "director"
    out.mkdir(exist_ok=True)
    (proj / "plan.json").write_text(json.dumps(plan, indent=1, ensure_ascii=False), encoding="utf-8")
    (out / "theme.json").write_text(json.dumps(d.theme, indent=1, ensure_ascii=False), encoding="utf-8")
    with open(proj / "prompts.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "kind", "batch", "reused", "prompt"])
        for a in plan["assets"]:
            w.writerow([a["id"], a["kind"], a.get("batch", 1), "yes" if a.get("reused") else "", a["prompt"]])
    lines = ["# Director decisions", "", f"Opening: {d.opening} · format: {d.fmt} · ~{d.minutes:.1f} min", "",
             "| scene | types | text | hero | added (on word) | text devices |", "|---|---|---|---|---|---|"]
    for sid, ty, txt, hero, notes, sts in d.decisions:
        lines.append(f"| {sid} | {ty} | {txt[:70].replace('|', '/')} | {hero or '-'} | {'; '.join(notes) or '-'} | {', '.join(sts) or '-'} |")
    (out / "decisions.md").write_text("\n".join(lines), encoding="utf-8")
    copied = 0
    if copy_assets:
        for a in plan["assets"]:
            if a.get("reused"):
                src = ROOT / a["source"]
                dst = proj / "assets" / ("cut" if a["kind"] in ("ch", "pr") else "") / src.name
                dst.parent.mkdir(parents=True, exist_ok=True)
                if not dst.exists() or dst.stat().st_size != src.stat().st_size:
                    shutil.copy(src, dst)  # fresh file date: resolve.py then refreshes build/img
                    copied += 1
    return copied


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("project")
    ap.add_argument("--opening")
    ap.add_argument("--format")
    ap.add_argument("--copy-assets", action="store_true", help="copy reused images from other projects into this one (free)")
    ap.add_argument("--voice-from", help="project whose voice is already made: keep its speakers, pronunciations and pauses "
                                         "so the paid voice cache matches (0 credits)")
    a = ap.parse_args()
    proj = Path(a.project).resolve()
    d = Director(proj, a.opening, a.format)
    if a.voice_from:  # chapters first, so shots break where the old voice pieces break
        old = json.loads((Path(a.voice_from).resolve() / "plan.json").read_text(encoding="utf-8"))
        if [x["text"] for x in old["scenes"]] == [x["text"] for x in d.script["scenes"]]:
            for x, o in zip(d.script["scenes"], old["scenes"]):
                x["chapter"] = o["chapter"]
                x["speaker"] = o["speaker"]
            d.script["chapters"] = [{"id": c["id"], "title": c["title"]} for c in old.get("chapters", [])]
    plan = d.plan()
    if a.voice_from:
        keep_voice(plan, Path(a.voice_from).resolve() / "plan.json")
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import editor_pass
    editor_pass.apply(plan)  # editor: mirror sides, face -> text, chapter kits (entrances, motions, cameras, transitions)
    copied = write_outputs(proj, d, plan, a.copy_assets)
    new = [x for x in plan["assets"] if not x.get("reused")]
    print(f"scenes {len(plan['scenes'])} · assets {len(plan['assets'])} (reused {len(plan['assets']) - len(new)}, new {len(new)}) · "
          f"opening {d.opening} · copied {copied}")
    sys.path.insert(0, str(Path(__file__).resolve().parent))  # app/ in the repo, tools/ in the agent package
    import density, retention
    rrep = retention.Retention(proj).run(apply=True)  # Phase 3: open loops, subscribe ask, engagement moments
    retention.report_md(rrep, proj)
    pj = json.loads((proj / "plan.json").read_text(encoding="utf-8"))
    fixed = device_brain.finish(pj)  # last: device owns its shot, no device twice in a row
    import linker  # K1-K10 (2026-12-13): objects in a shot relate; one story metaphor + anchor props return with a change
    mfile = proj / "meaning.json"
    story = (json.loads(mfile.read_text(encoding="utf-8")).get("story") if mfile.exists() else None)
    scr = SCREEN.replace("pure green background (#00FF00, chroma-key green screen)", "pure magenta background (#FF00FF, chroma-key screen)")
    llog = linker.apply(pj, device_brain.REGISTRY, story,
                        prompt_for=lambda draw: f"{PROP_STYLE}. Single {draw}, simple readable silhouette, three-quarter view. {scr}")
    (proj / "director" / "links.md").write_text("# Linker (K1-K10)\n\n" + "\n".join(f"- {x}" for x in llog) + "\n", encoding="utf-8")
    with open(proj / "prompts.csv", "w", newline="", encoding="utf-8") as f:  # the linker adds / merges story props
        w = csv.writer(f)
        w.writerow(["id", "kind", "batch", "reused", "prompt"])
        for a in pj["assets"]:
            w.writerow([a["id"], a["kind"], a.get("batch", 1), "yes" if a.get("reused") else "", a.get("prompt", "")])
    ls = linker.stats(pj, device_brain.REGISTRY)
    print(f"linker: story {ls['story_set']} · links {ls['kinds']} · unlinked {len(ls['unlinked'])}/{ls['need']}")
    (proj / "plan.json").write_text(json.dumps(pj, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"device brain: {len(d.brain.log)} L devices · finish pass {len(fixed)} fixes")
    import pro_gate
    print(pro_gate.text(*pro_gate.run(pj)))
    rep = density.run(proj / "plan.json")
    print(density.text(rep))
    print(retention.text(rrep))
    print(editor_pass.text(editor_pass.variety(json.loads((proj / "plan.json").read_text(encoding="utf-8")))))
    if not rep["pass"]:
        print("hint: words of this script with no picture yet (add drawable ones to data/vg/make_lexicon.py OBJECTS, then re-run):")
        print("  " + ", ".join(d.theme["unmapped_words"][:25]))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
