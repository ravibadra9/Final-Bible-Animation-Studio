"""BRAIN COMPILE (B2, 2026-12-13): the AI's shot cards -> plan.json. No creative choices here, only translation.

    python -X utf8 -I app/brain_compile.py projects/<slug>        (reads script.md, meaning.json, brain/3_shots.json,
                                                                   optional brain/4_assets.json; writes plan.json + prompts.csv)

The AI writes the cards (docs/MAKE_A_VIDEO.md step 5, format docs/SHOT_CARD_FORMAT.md). This file:
  - matches each card's sentences to the script scenes (in order; every sentence exactly once),
  - puts each layer / text / sfx into the sentence that holds its word (the later ones continue the shot: `cont`),
  - turns named positions, `enter: "pop@word"`, states, `holds`, `from_shot`, `on` (text inside an object) and links
    into engine fields, carries `handover.keep` layers into the next shot (T1 bridge) and sets its transition,
  - writes assets (library first, else a prompt from `draw` in our locked style), chapters, music, cast, qc,
  - then runs app/brain_gate.py and app/pro_gate.py and prints both.
Errors stop the compile (exit 1): fix the CARD, never this file's rules.
"""
from __future__ import annotations

import copy
import csv
import json
import re
import sys
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import director as D  # noqa: E402  (style blocks, script parser, library index)

POS = {"left": (0.25, 0.96), "right": (0.75, 0.96), "centre": (0.5, 0.96), "center": (0.5, 0.96),
       "far-left": (0.15, 0.96), "far-right": (0.85, 0.96), "top-centre": (0.5, 0.42), "top-left": (0.2, 0.36),
       "top-right": (0.8, 0.36), "low-centre": (0.5, 1.0), "mid-left": (0.3, 0.7), "mid-right": (0.7, 0.7), "mid-centre": (0.5, 0.7)}
TEXT_POS = {"top-left": (0.22, 0.14), "top-right": (0.78, 0.14), "top-centre": (0.5, 0.13), "centre": (0.5, 0.45),
            "left": (0.27, 0.45), "right": (0.73, 0.45), "bottom": (0.5, 0.84), "bottom-left": (0.25, 0.82), "bottom-right": (0.75, 0.82)}
HANDOVER_TRANS = {"T1": "dissolve", "T8": "dissolve", "T4": "flash", "T5": "cut", "T7": "cut", "T3": "cut", "T2": "cut", "T6": "dissolve"}
ALIVE_FX = {"dust": "fx-builtin-glory", "motes": "fx-builtin-glory", "rays": "fx-builtin-rays", "clouds": "fx-builtin-clouds",
            "stars": "fx-builtin-stars", "rain": "fx-builtin-rain", "lightning": "fx-builtin-lightning", "embers": "fx-builtin-burst"}
TEXT_KEYS = {"at", "on", "pos"}
OPENINGS = ["cold_open", "question_slam", "number_hook", "myth_hook", "pov_drop", "quote_open", "object_reveal", "keyhole"]


class CompileError(Exception):
    pass


def words(t):
    return [w for w in re.sub(r"[^\w'\s-]", " ", t.lower()).split() if w]


def _word_in(word, text):
    if isinstance(word, int) or word in (None, "", "0"):
        return True
    w = str(word).lower().strip(".,!?;:'")
    ws = [x.strip(".,!?;:'\"") for x in text.lower().split()]
    return w in ws or any(w in x for x in ws)


def _at(spec):
    """'pop@word' -> ('pop', 'word'); 'pop' -> ('pop', 0); '@word' -> (None, 'word')."""
    if not spec:
        return None, 0
    t, _, w = str(spec).partition("@")
    return (t or None), (w if w and w != "0" else 0)


class Compiler:
    def __init__(self, proj: Path):
        self.proj = proj
        self.errors, self.warns = [], []
        self.script = D.parse_script(proj / "script.md")
        cards_p = proj / "brain" / "3_shots.json"
        if not cards_p.exists():
            raise CompileError(f"{cards_p} missing: the AI writes the shot cards first (docs/MAKE_A_VIDEO.md step 5)")
        self.doc = json.loads(cards_p.read_text(encoding="utf-8"))
        self.video = self.doc.get("video", {})
        self.cards = self.doc["shots"]
        ap = proj / "brain" / "4_assets.json"
        self.asset_notes = json.loads(ap.read_text(encoding="utf-8")) if ap.exists() else {}
        mp = proj / "meaning.json"
        self.meaning = {m["id"]: m for m in json.loads(mp.read_text(encoding="utf-8")).get("sentences", [])} if mp.exists() else {}
        fp = ROOT / "data" / "vg" / "facing.json"
        self.facing = {k: v for k, v in json.loads(fp.read_text(encoding="utf-8")).items() if not k.startswith("_")}
        self.lib = D.library_index(proj)
        self.assets = OrderedDict()
        self.shot_layers = {}   # shot number -> {id: compiled layer}

    # ------------------------------------------------------------------ sentences
    def match_sentences(self):
        sc = self.script["scenes"]
        i = 0
        for card in self.cards:
            want = words(" ".join(card["sentences"]))
            got, ids = [], []
            while i < len(sc) and len(got) < len(want):
                got += words(sc[i]["text"])
                ids.append(i)
                i += 1
            if got != want:
                raise CompileError(f"shot {card['shot']}: its sentences do not match the script at "
                                   f"'{sc[ids[0]]['text'][:50] if ids else 'END'}' (cards must cover the script in order, word for word)")
            card["_scenes"] = ids
        if i < len(sc):
            raise CompileError(f"script sentences after '{sc[i]['text'][:50]}' have no shot card")

    # ------------------------------------------------------------------ assets
    def add_asset(self, aid, draw=None):
        if aid.startswith(("bg-builtin-", "fx-builtin-")) or aid in self.assets:
            return
        kind = "bg" if aid.startswith("bg-") else "ch" if aid.startswith("ch-") else "pr"
        a = {"id": aid, "kind": kind, "cutout": kind in ("ch", "pr"), "batch": 1}
        note = self.asset_notes.get(aid, {})
        draw = draw or note.get("draw")
        sym = self.video.get("symbol") or {}
        if aid == sym.get("asset"):
            draw = draw or sym.get("draw")
            a.update(anchor=True, reuse_reason="story symbol: returns through the video, each time changed (LK5)")
        for an in self.video.get("anchors", []):
            if aid == an.get("asset"):
                draw = draw or an.get("draw")
                a.update(anchor=True, reuse_reason=f"anchor prop: {an.get('meaning', 'returns with a change')} (LK6)")
        own = False
        if aid in self.lib:
            p = self.lib[aid]
            a["reused"] = True
            a["source"] = str(p.relative_to(ROOT)).replace("\\", "/") if ROOT in p.resolve().parents else str(p)
            a["prompt"] = f"(reused image: {a['source']})"
            if self.proj.resolve() in p.resolve().parents:
                a["bespoke"] = own = True  # made for this video: keep its own prompt below (to redo it if needed)
        if (aid not in self.lib or own) and draw:
            a["draw"] = draw
            if kind == "ch":
                face = note.get("facing", "right")
                a["prompt"] = f"{D.CH_STYLE} {draw}, full body, facing three-quarter {face}. {D.SCREEN}"
                a["facing"] = face
            elif kind == "pr":
                scr = D.SCREEN.replace("pure green background (#00FF00, chroma-key green screen)",
                                       "pure magenta background (#FF00FF, chroma-key screen)") if re.search(r"green", draw, re.I) else D.SCREEN
                bare = re.sub(r"^(a|an|the)\s+", "", draw, flags=re.I)
                a["prompt"] = f"{D.PROP_STYLE}. Single {bare}, simple readable silhouette, three-quarter view. {scr}"
            else:
                a["prompt"] = f"{draw}. {D.BG_STYLE}"
                a["floor_y"] = 0.88
        elif aid not in self.lib:
            self.errors.append(f"asset {aid}: not in the library and no `draw` (add it to brain/4_assets.json or the layer)")
            a["prompt"] = "(missing draw)"
        if aid in self.facing:
            a["facing"] = self.facing[aid]
        if note.get("reuse_reason"):  # a world / thing that returns on purpose (written by the AI, checked by the pro gate)
            a["reuse_reason"] = note["reuse_reason"]
        self.assets[aid] = a

    # ------------------------------------------------------------------ one card
    def layer(self, card, Lc, by_id):
        aid = Lc["asset"]
        if Lc.get("from_shot") is not None:
            prev = self.shot_layers.get(Lc["from_shot"], {}).get(Lc.get("id"))
            if not prev:
                prev = next((x for x in self.shot_layers.get(Lc["from_shot"], {}).values() if x["asset"] == aid), None)
            if not prev:
                self.errors.append(f"shot {card['shot']}: layer '{Lc.get('id')}' from_shot {Lc['from_shot']} not found there")
            else:
                base = {k: prev[k] for k in ("x", "feet_y", "height", "face", "role", "motion", "alpha") if k in prev}
                for k in prev.get("keys") or []:  # it was moved by keyframes: the next shot starts where it ended
                    base.update({a: k[a] for a in ("x", "feet_y", "height", "alpha") if k.get(a) is not None})
                Lc = {**base, **{k: v for k, v in Lc.items() if k not in ("pos",)}}
                Lc.setdefault("enter", "cut")
        role = Lc.get("role") or ("bg" if aid.startswith("bg-") else "fx" if aid.startswith("fx-") else None)
        L = {"asset": aid}
        if role == "bg":
            L.update(role="bg", x=0.5, feet_y=0.95, height=1.0, enter={"type": "cut"})
            for k in ("clip", "skew", "alpha", "keys"):
                if k in Lc:
                    L[k] = copy.deepcopy(Lc[k])
            t, w = _at(Lc.get("enter", "cut"))
            if t and t != "cut":  # B3: a second world fades in UNDER the layers that stay (T1 bridge inside one shot)
                L["alpha"] = 0
                L["keys"] = [{"at": w, "alpha": 1, "dur": 0.7}] + list(L.get("keys") or [])
            return L, 0
        pos = Lc.get("pos")
        if isinstance(pos, str):
            if pos not in POS:
                self.errors.append(f"shot {card['shot']}: unknown pos '{pos}' (use {', '.join(POS)} or [x, feet_y])")
            x, fy = POS.get(pos, (0.5, 0.96))
        elif isinstance(pos, (list, tuple)):
            x, fy = pos
        else:
            x, fy = Lc.get("x", 0.5), Lc.get("feet_y", 0.96)
        L.update(role=role or "support", x=x, feet_y=fy)
        if Lc.get("height") is not None:
            L["height"] = Lc["height"]
        for k in ("face", "motion", "blur", "rot", "style", "z", "tilt3d", "echo", "alpha", "clip", "skew", "keys", "talking", "orbit", "pose_loop"):
            if k in Lc:
                L[k] = copy.deepcopy(Lc[k])
        t, w = _at(Lc.get("enter", "cut"))
        L["enter"] = {"type": t or "pop", "at_word": w} if (t or "cut") != "cut" else {"type": "cut"}
        if Lc.get("exit"):
            L["exit"] = {"at_word": _at(Lc["exit"])[1]}
        word = w if (t or "cut") != "cut" else 0
        for st in ([Lc["state"]] if isinstance(Lc.get("state"), str) else Lc.get("state") or []):
            name, _, rest = st.partition(":")
            kind, sw = _at(name)
            val = None
            if rest:
                val, sw = _at(rest)
            if kind == "fill":
                L.update(silhouette=True, fill_at=sw)
            elif kind == "tint":
                L["tint"] = {"color": val or "#7A1E16", "at_word": sw}
            elif kind in ("aura", "ghost", "silhouette"):
                L[kind] = True
            elif kind == "flip":
                L["flip_to"] = {"asset": val, "at_word": sw}
                self.add_asset(val)
            elif kind == "cross":
                L["cross"] = {"at_word": sw}
            else:
                self.errors.append(f"shot {card['shot']}: unknown state '{st}'")
        sym = (self.video.get("symbol") or {}).get("asset")
        if Lc.get("story") or aid == sym:
            L["story"] = Lc.get("story") or "metaphor"
        elif aid in {a_.get("asset") for a_ in self.video.get("anchors", [])}:
            L["story"] = "anchor"
        return L, word

    def place_in_hand(self, L, H):
        h = float(H.get("height") or 0.7)
        d = 1 if (H.get("face") or ("right" if H.get("x", 0.5) < 0.5 else "left")) == "right" else -1
        L["x"] = round(H.get("x", 0.5) + d * h * 0.17, 3)
        L["feet_y"] = round(H.get("feet_y", 0.96) - h * 0.38, 3)
        L["height"] = round(min(float(L.get("height") or 0.3), h * 0.3), 3)
        L["enter"] = dict(H.get("enter") or {"type": "cut"})
        L["motion"] = H.get("motion", "none")

    def text(self, card, T, by_id):
        out = {k: v for k, v in T.items() if k not in TEXT_KEYS}
        out["at_word"] = T.get("at", 0)
        if T.get("on"):
            o = by_id.get(T["on"])
            if not o:
                self.errors.append(f"shot {card['shot']}: text '{T.get('text')}' is on '{T['on']}', which is not a layer")
            else:
                h = float(o.get("height") or 0.4)
                out["x"], out["y"] = o["x"], round(o["feet_y"] - h * 0.5, 3)
                out["on_asset"] = o["asset"]  # layout lets this text sit inside its object (T12)
        elif isinstance(T.get("pos"), str):
            out["x"], out["y"] = TEXT_POS.get(T["pos"], (0.5, 0.15))
            if T["pos"] not in TEXT_POS:
                self.errors.append(f"shot {card['shot']}: unknown text pos '{T['pos']}' (use {', '.join(TEXT_POS)})")
        elif isinstance(T.get("pos"), (list, tuple)):
            out["x"], out["y"] = T["pos"]
        return out

    def compile_card(self, card, k, carry_in):
        sc = self.script["scenes"]
        ids = card["_scenes"]
        scenes = []
        for j, si in enumerate(ids):
            s = sc[si]
            sid = f"s{si + 1:03d}"
            m = self.meaning.get(sid, {})
            scenes.append({"id": sid, "speaker": s["speaker"], "text": s["text"], "chapter": card.get("chapter") or s["chapter"],
                           "world": card.get("world", "PAPER"), "shot": card.get("shot_size", "medium"),
                           "layers": [], "connectors": [], "text_blocks": [], "sfx": [], "cues": s["cues"],
                           "types": [m.get("type", "CLAIM")] if m else ["CLAIM"],
                           "meaning": {kk: v for kk, v in m.items() if kk not in ("id", "starts")},
                           **({"cont": True} if j else {}), **({"pause_after": s["pause"]} if s.get("pause") else {})})
        s0 = scenes[0]
        # their camera never rests (skill §2): a clear push by default; a T1 bridge keeps the camera of the shot before
        s0["camera"] = (dict(carry_in["camera"]) if carry_in.get("bridge") and carry_in.get("camera") and not card.get("camera_override")
                        else card.get("camera") or {"move": "push_in", "amount": 1.14})  # T1: same camera, no double image
        if card.get("grade"):
            s0["grade"] = card["grade"]
        if card.get("focus"):
            s0["focus"] = card["focus"]
        s0["transition_in"] = card.get("transition_in") or carry_in.get("transition") or "cut"
        s0["notes"] = card.get("idea", "")
        s0["brain"] = {"shot": card["shot"], "idea": card.get("idea", ""), "devices": card.get("devices", []),
                       "alive": card.get("alive", []), "links": card.get("links", []), "handover": card.get("handover"),
                       "beats": card.get("beats", [])}
        for s in scenes[1:]:
            s["camera"] = s0["camera"]

        def home(word):
            """index of the sentence (in this shot) that holds the word"""
            for j, s in enumerate(scenes):
                if _word_in(word, s["text"]):
                    return j
            self.errors.append(f"shot {card['shot']}: word '{word}' is not in its sentences")
            return 0

        # layers (carried-in bridge layers first, then the card's)
        cards_layers = list(card.get("layers", []))
        have = {x.get("id") for x in cards_layers}
        for kid in carry_in.get("keep", []):
            if kid not in have:
                cards_layers.insert(1 if cards_layers and str(cards_layers[0]["asset"]).startswith("bg-") else 0,
                                    {"id": kid, "asset": self.shot_layers[carry_in["from"]][kid]["asset"], "from_shot": carry_in["from"]})
        by_id, placed = {}, []
        for Lc in cards_layers:
            L, word = self.layer(card, Lc, by_id)
            self.add_asset(L["asset"], Lc.get("draw"))
            for pa in (L.get("pose_loop") or {}).get("assets", []):  # R3 the character keeps acting: every pose is an asset
                self.add_asset(pa)
            by_id[Lc.get("id") or L["asset"]] = L
            placed.append((Lc, L, word))
        # holds (LK3): the prop goes into the holder's hand and lives in the holder's sentence
        for Lc, L, word in placed:
            holder = Lc.get("holds")
            if holder:
                H = by_id.get(holder)
                if not H:
                    self.errors.append(f"shot {card['shot']}: '{Lc.get('id')}' holds -> '{holder}' is not a layer")
                else:
                    self.place_in_hand(L, H)
                    L["_holder"] = H
        # first character is the hero unless a role was given
        figs = [L for _, L, _ in placed if L.get("role") not in ("bg", "fx")]
        if not any(L.get("role") == "hero" for L in figs):
            ch = next((L for Lc, L, _ in placed if L["asset"].startswith("ch-") and not Lc.get("role")), None)
            if ch:
                ch["role"] = "hero"
        for Lc, L, word in placed:
            j = 0 if L.get("role") == "bg" else home(word if not L.get("_holder") else 0)
            scenes[j]["layers"].append(L)
            # state words (colour change, fill, cross-out, flip, exit) that land in a later sentence of the shot
            for fld in ("tint", "cross", "flip_to", "exit"):
                if isinstance(L.get(fld), dict) and L[fld].get("at_word") not in (None, 0, "0"):
                    kh = home(L[fld]["at_word"])
                    if kh != j:
                        L[fld]["scene"] = scenes[kh]["id"]
            if L.get("fill_at") not in (None, 0, "0") and not isinstance(L.get("fill_at"), dict):
                kh = home(L["fill_at"])
                if kh != j:
                    L["fill_at"] = {"at_word": L["fill_at"], "scene": scenes[kh]["id"]}
            if L.get("keys"):  # B3 keyframes: card form {at, pos | [x, y], height, alpha, rot, clip, dur} -> plan form
                out = []
                for k in L["keys"]:
                    kk = {"at_word": k.get("at", 0), "dur_s": k.get("dur", 0.6)}
                    if k.get("pos") is not None:
                        kk["x"], kk["feet_y"] = POS[k["pos"]] if isinstance(k["pos"], str) else k["pos"]
                    for a in ("height", "alpha", "rot", "clip"):
                        if k.get(a) is not None:
                            kk[a] = k[a]
                    kh = home(kk["at_word"])
                    if kh != j:
                        kk["scene"] = scenes[kh]["id"]
                    out.append(kk)
                L["keys"] = out
        for s in scenes:  # parent indexes after placement (holder must be in the same scene)
            for L in s["layers"]:
                H = L.pop("_holder", None)
                if H is not None:
                    if H in s["layers"]:
                        L["parent"] = s["layers"].index(H)
                    else:
                        self.errors.append(f"shot {card['shot']}: {L['asset']} is held by a layer that enters in another sentence")
        # bg only in the opener; cont scenes inherit it
        # texts
        for T in card.get("texts", []):
            tb = self.text(card, T, by_id)
            scenes[home(tb["at_word"])]["text_blocks"].append(tb)
        # sfx: "id@word"; the cut gets a hit unless the card already has a sound on word 0
        for spec in card.get("sfx", []):
            sid_, w = _at(spec)
            scenes[home(w)]["sfx"].append({"id": sid_, "at_word": w})
        # every cut is HEARD (style gate: the latest reference hits 80 % of cuts at +4.6 dB). A dissolve / flash is seen as
        # two changes (its start and its end): a swoosh leads INTO it (pre-roll) and a hit lands on the cut frame.
        if not any(x.get("at_word") in (0, "0") for x in s0["sfx"]):
            if s0["transition_in"] == "cut":
                s0["sfx"].insert(0, {"id": "whip", "at_word": 0, "cut": True, "gain_db": 12, "pre_roll": False})
            else:
                s0["sfx"][:0] = [{"id": "swoosh_up", "at_word": 0, "cut": True, "gain_db": 12, "pre_roll": True},
                                 {"id": "hit", "at_word": 0, "cut": True, "gain_db": 10, "pre_roll": False}]
        # links -> face / connectors / scene link kinds
        kinds = set()
        for ln in card.get("links", []):
            parts = ln.split()
            if len(parts) < 3:
                continue
            a, verb, b = parts[0], parts[1], parts[-1]
            A, B = by_id.get(a), by_id.get(b)
            if verb in ("looks_at", "faces", "watches") and A and B and A.get("role") != "bg":
                if abs(B.get("x", 0.5) - A.get("x", 0.5)) > 0.03:
                    A["face"] = "right" if B.get("x", 0.5) > A.get("x", 0.5) else "left"
                kinds.add("looks_at")
            elif verb in ("points_to", "arrow", "leads_to") and A and B:
                for s in scenes:
                    if A in s["layers"] and B in s["layers"]:
                        s["connectors"].append({"type": "arrow", "from": s["layers"].index(A), "to": s["layers"].index(B),
                                                "at_word": parts[3] if len(parts) > 3 and parts[2] == "@" else 0})
                kinds.add("points_to")
            elif verb == "holds":
                kinds.add("holds")
            elif verb in ("face_off",):
                kinds.add("face_off")
            else:
                kinds.add("relation")
        if any(L.get("story") or self.assets.get(L["asset"], {}).get("anchor") for _, L, _ in placed):
            kinds.add("story")
        if any(Lc.get("from_shot") is not None for Lc, _, _ in placed):
            kinds.add("carry")
        for s in scenes:
            s["link"] = sorted(kinds)
        # alive words that name a built-in effect become an fx layer (dust, rays, clouds, stars, rain, embers)
        names = {L["asset"] for _, L, _ in placed}
        for a in card.get("alive", []):
            for kw, fx in ALIVE_FX.items():
                if kw in a.lower() and fx not in names:
                    s0["layers"].insert(1 if s0["layers"] and s0["layers"][0].get("role") == "bg" else 0,
                                        {"asset": fx, "role": "fx", "x": 0.5, "feet_y": 0.3, "height": 0.8, "enter": {"type": "cut"}})
                    names.add(fx)
                    for s in scenes:  # fx inserted at the front: shift parent / connector indexes
                        if s is s0:
                            for L in s["layers"]:
                                if isinstance(L.get("parent"), int):
                                    L["parent"] += 1
                            for c in s["connectors"]:
                                c["from"] = c["from"] + 1 if isinstance(c["from"], int) else c["from"]
                                c["to"] = c["to"] + 1 if isinstance(c["to"], int) else c["to"]
        self.shot_layers[card["shot"]] = {(Lc.get("id") or L["asset"]): L for Lc, L, _ in placed}
        # handover into the next shot
        ho = card.get("handover") or {}
        t = str(ho.get("type", "cut")).split()[0].upper()
        nxt = {"from": card["shot"], "keep": ho.get("keep", []), "transition": HANDOVER_TRANS.get(t, "cut"),
               "bridge": t in ("T1", "T7"), "camera": s0["camera"]}
        return scenes, nxt

    # ------------------------------------------------------------------ whole plan
    def run(self):
        self.match_sentences()
        scenes, carry = [], {}
        for k, card in enumerate(self.cards):
            ss, carry = self.compile_card(card, k, carry)
            scenes += ss
        if self.errors:
            raise CompileError("\n  ".join(["card errors:"] + self.errors))
        scenes[-1]["pause_after"] = max(3.0, float(scenes[-1].get("pause_after") or 0))  # the end card breathes (planfile rule)
        op = self.video.get("opening")
        if op not in OPENINGS:
            self.errors.append(f"video.opening '{op}' must be one of {', '.join(OPENINGS)}")
            raise CompileError("\n  ".join(["card errors:"] + self.errors))
        chapters, seen = [], set()
        titles = {c["id"]: c["title"] for c in self.script["chapters"]}
        for s in scenes:
            if s["chapter"] not in seen:
                seen.add(s["chapter"])
                chapters.append({"id": s["chapter"], "title": titles.get(s["chapter"], s["chapter"]), "number": len(chapters) + 1,
                                 "first_scene": s["id"]})
        moods = self.video.get("music", {})
        music = []
        for c in chapters:
            ids = [s["id"] for s in scenes if s["chapter"] == c["id"]]
            music.append({"id": f"m{len(music) + 1:02d}", "first_scene": ids[0], "last_scene": ids[-1],
                          "mood": moods.get(c["id"], "reflective"), "gain_db": -18})  # a fuller bed: gaps never silent (skill §4)
        cast = {"NARRATOR": {"role": "narrator", "asset": self.video.get("presenter", "ch-presenter2-explain-01")}}
        for name, role in self.script["cast"]:
            cast.setdefault(name, {"role": "character", "trait": role})
        devices = {}
        for card in self.cards:
            devices.setdefault(card.get("chapter", "c01"), []).extend(card.get("devices", []))
        mix = "; ".join(f"{ch}: {', '.join(dict.fromkeys(v))}" for ch, v in devices.items())
        plan = {"meta": {"title": self.script["title"], "fps": 30, "resolution": [1920, 1080], "format": "brain",
                         "opening": self.video.get("opening", "brain"), "brain": True,
                         "meaning_pass": {"entries": len(self.meaning), "sentences": len(scenes),
                                          "problems": [f"{s['id']} has no meaning entry" for s in scenes if s["id"] not in self.meaning][:6]},
                         "story_set": {"metaphor": (self.video.get("symbol") or {}).get("asset"),
                                       "anchors": [a.get("asset") for a in self.video.get("anchors", [])]},
                         "notes": "Planned by the AI editor (docs/MAKE_A_VIDEO.md), compiled by app/brain_compile.py"},
                "assets": list(self.assets.values()), "chapters": chapters, "music_segments": music, "cast": cast,
                "pronunciations": self.script.get("pron", []), "scenes": scenes,
                "qc": {"warnings": [f"device mix: {mix}"]}}
        return plan


def write(proj, plan):
    (proj / "plan.json").write_text(json.dumps(plan, indent=1, ensure_ascii=False), encoding="utf-8")
    import shutil
    for a in plan["assets"]:  # library images the cards reuse: copy them into the project so resolve finds them (0 credits)
        if a.get("reused") and a.get("source"):
            src = ROOT / a["source"]
            dst = proj / "assets" / ("cut" if a["kind"] in ("ch", "pr") else "") / src.name
            if src.exists() and (not dst.exists() or dst.stat().st_size != src.stat().st_size):
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(src, dst)
    with open(proj / "prompts.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "kind", "batch", "reused", "prompt"])
        for a in plan["assets"]:
            w.writerow([a["id"], a["kind"], a.get("batch", 1), "yes" if a.get("reused") else "", a.get("prompt", "")])


def main():
    proj = Path(sys.argv[1]).resolve()
    try:
        c = Compiler(proj)
        plan = c.run()
    except CompileError as e:
        print(f"BRAIN COMPILE: FAIL\n  {e}")
        sys.exit(1)
    write(proj, plan)
    new = [a for a in plan["assets"] if not a.get("reused")]
    print(f"BRAIN COMPILE: OK · {len(c.cards)} shots · {len(plan['scenes'])} scenes · assets {len(plan['assets'])} "
          f"(library {len(plan['assets']) - len(new)}, new prompts {len(new)})")
    import brain_gate
    rep = brain_gate.run(proj, plan, c.doc)
    print(brain_gate.text(rep))
    import pro_gate
    print(pro_gate.text(*pro_gate.run(plan)))
    sys.exit(0 if rep["pass"] else 1)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
