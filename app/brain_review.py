"""BRAIN REVIEW (B4, 2026-12-13): the AI checks its own edit like an editor BEFORE the owner sees anything.

    python -X utf8 -I app/brain_review.py projects/<slug> [--no-render]

1. resolve (fresh timeline) -> a small 640x360 silent REVIEW video in brain/review/ (local, free; it is NOT the owner's
   render: only the AI looks at it; parts are re-rendered only when the timeline changed),
2. frames of every shot: the start, each beat word, the end -> sheets brain/review/sheet_NN.jpg (one row per shot with
   its number, idea and handover) + a reference sheet from a studied Bible Animations video on top of sheet 01,
3. numbers per shot measured on the frames + timeline: Alive (pixels moving), Beat (longest real gap), Link, Handover,
   Clean (layout issues), Light (brightness) -> a 0-10 score per row -> brain/review/scorecard.md,
4. writes brain/5_review.md (only if missing): the AI fills the EYE check per shot after looking at the sheets,
   fixes the cards, recompiles, reviews again. Owner feedback afterwards goes to brain/lessons.md.
"""
from __future__ import annotations

import json
import subprocess
import sys
import textwrap
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
ENGINE = ROOT / "engine"
REF_SHEETS = [ROOT / "reference" / "study_new" / v / "shots" / "shots_01.jpg" for v in ("V1", "V2", "V3", "V5", "V6")]
CELL_W, CELL_H, LABEL_W = 256, 144, 300


def sh(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                          shell=(sys.platform == "win32" and cmd[0] == "npx"))


def render_review(proj: Path, tl) -> Path:
    out = proj / "brain" / "review" / "review_360p.mp4"
    stamp = out.with_suffix(".stamp")
    key = str((proj / "build" / "timeline.json").stat().st_mtime)
    if out.exists() and stamp.exists() and stamp.read_text() == key:
        return out
    out.parent.mkdir(parents=True, exist_ok=True)
    r = sh(["npx", "remotion", "render", "src/index.ts", "Explainer", str(out.resolve()),
            f"--public-dir={(proj / 'build').resolve()}", "--width=640", "--height=360", "--gl=angle",
            "--x264-preset=veryfast", "--muted", "--log=error"], cwd=ENGINE)
    if r.returncode != 0 or not out.exists():
        raise SystemExit("review render failed:\n" + (r.stdout + r.stderr)[-1500:])
    stamp.write_text(key)
    return out


def shots_of(plan, tl):
    """[(card info, timeline from, dur, [beat frames])] — timeline scenes are already merged per shot."""
    by_id = {s["id"]: s for s in tl["scenes"]}
    out = []
    for s in plan["scenes"]:
        b = s.get("brain")
        if not b or s["id"] not in by_id:
            continue
        t = by_id[s["id"]]
        beats = []
        for bt in b.get("beats", []):
            w = str(bt.get("at", "")).lower().strip(".,!?;:'\"")
            hit = next((a for ww, a, _ in t["words"] if ww.lower().strip(".,!?;:'\"") == w), None)
            if hit is not None:
                beats.append(hit)
        out.append((b, s, t["from"], t["dur"], sorted(set(beats)), t))
    return out


def grab(cap, f):
    cap.set(cv2.CAP_PROP_POS_FRAMES, max(0, f))
    ok, im = cap.read()
    return cv2.resize(im, (CELL_W, CELL_H)) if ok else np.zeros((CELL_H, CELL_W, 3), np.uint8)


def label_cell(lines, h=CELL_H):
    im = np.full((h, LABEL_W, 3), 30, np.uint8)
    y = 16
    for i, ln in enumerate(lines):
        for part in textwrap.wrap(ln, 46)[:3 if i else 1]:
            cv2.putText(im, part, (6, y), cv2.FONT_HERSHEY_SIMPLEX, 0.42 if i else 0.5, (0, 230, 255) if i == 0 else (235, 235, 235), 1, cv2.LINE_AA)
            y += 16
            if y > h - 6:
                return im
    return im


def score(b, s, dur, beats, t, frames, fps, issues):
    # Alive: mean pixel change between neighbouring sampled frames (cuts excluded: same shot)
    diffs = [float(np.mean(cv2.absdiff(a, c))) for a, c in zip(frames, frames[1:])]
    alive = min(10, round((np.mean(diffs) if diffs else 0) * 1.6, 1))
    speech_end = max((b_ for _, _, b_ in t["words"]), default=dur)  # the planned end hold / pause after the voice is not a gap
    pts = [0] + beats + [min(dur, speech_end + round(0.4 * fps))]
    gap = max((q - p) for p, q in zip(pts, pts[1:])) / fps
    beat = 10 if gap <= 2.0 else 7 if gap <= 2.5 else 4 if gap <= 3.5 else 1
    link = 10 if b.get("links") else (8 if len([L for L in t["layers"] if L["role"] not in ("bg", "fx")]) < 2 else 2)
    ho = b.get("handover") or {}
    hand = 10 if str(ho.get("type", "")).upper().startswith("T") or ho.get("type") == "end" else 7 if ho.get("reason") else 2
    clean = max(0, 10 - 4 * sum(1 for i in issues if i["level"] == "error") - sum(1 for i in issues if i["level"] == "warn"))
    lum = float(np.mean([cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).mean() for f in frames])) if frames else 0
    light = 10 if lum >= 120 else 7 if lum >= 90 else 4 if lum >= 60 else 2
    parts = {"alive": alive, "beat": beat, "link": link, "handover": hand, "clean": clean, "light": light}
    total = round(sum(parts.values()) / len(parts), 1)
    return total, parts, gap, lum


def main():
    proj = Path(sys.argv[1]).resolve()
    no_render = "--no-render" in sys.argv
    py = sys.executable
    r = sh([py, "-X", "utf8", "-I", str(ROOT / "app" / "resolve.py"), str(proj), "--settings", str(ROOT / "app_settings.json")])
    print((r.stdout.strip().splitlines() or ["resolve: ?"])[-1])
    plan = json.loads((proj / "plan.json").read_text(encoding="utf-8"))
    tl = json.loads((proj / "build" / "timeline.json").read_text(encoding="utf-8"))
    fps = tl["fps"]
    vid = proj / "brain" / "review" / "review_360p.mp4"
    if not no_render:
        print("rendering the 640x360 review video (local, silent, for the AI only)…")
        vid = render_review(proj, tl)
    if not vid.exists():
        raise SystemExit("no review video: run without --no-render once")
    cap = cv2.VideoCapture(str(vid))
    shots = shots_of(plan, tl)
    issues = tl.get("layout_issues") or []
    rows, card_rows = [], []
    for b, s, a, dur, beats, t in shots:
        mid = sorted(set(a + x + 10 for x in beats if 10 < x < dur - 10))
        if len(mid) > 4:  # keep the start, the end and 4 beats spread over the shot (the last beat always shown)
            mid = [mid[round(i * (len(mid) - 1) / 3)] for i in range(4)]
        picks = sorted(set([a + 6] + mid + [a + dur - 6]))
        frames = [grab(cap, f) for f in picks]
        iss = [i for i in issues if i.get("scene") == s["id"] or str(i.get("msg", "")).startswith(s["id"])]
        total, parts, gap, lum = score(b, s, dur, beats, t, frames, fps, iss)
        ho = b.get("handover") or {}
        lab = label_cell([f"SHOT {b['shot']}  {total}/10  ({dur / fps:.1f}s)", b.get("idea", ""),
                          f"handover: {ho.get('type', '-')} {ho.get('note') or ho.get('reason') or ''}"])
        strip = [lab] + frames + [np.zeros((CELL_H, CELL_W, 3), np.uint8)] * (6 - len(frames))
        rows.append(np.hstack(strip))
        card_rows.append((b["shot"], total, parts, gap, lum, len(iss), b.get("idea", "")))
    out = proj / "brain" / "review"
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("sheet_*.jpg"):
        old.unlink()
    per = 8
    for k in range(0, len(rows), per):
        sheet = np.vstack(rows[k:k + per])
        if k == 0:  # a studied reference sheet on top, same width, for the eye comparison
            ref = next((p for p in REF_SHEETS if p.exists()), None)
            if ref is not None:
                im = cv2.imread(str(ref))
                im = cv2.resize(im, (sheet.shape[1], int(im.shape[0] * sheet.shape[1] / im.shape[1])))
                bar = np.full((24, sheet.shape[1], 3), 30, np.uint8)
                cv2.putText(bar, f"REFERENCE (Bible Animations, {ref.parent.parent.name}) - compare density, links, motion",
                            (8, 17), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 230, 255), 1, cv2.LINE_AA)
                sheet = np.vstack([bar, im[: min(im.shape[0], 600)], bar * 0, sheet])
        cv2.imwrite(str(out / f"sheet_{k // per + 1:02d}.jpg"), sheet, [cv2.IMWRITE_JPEG_QUALITY, 86])
    avg = round(float(np.mean([c[1] for c in card_rows])), 1) if card_rows else 0
    weak = sorted(card_rows, key=lambda c: c[1])[:4]
    md = ["# Brain self-review scorecard (generated by app/brain_review.py)", "",
          f"Video score: **{avg}/10** over {len(card_rows)} shots · sheets: `brain/review/sheet_NN.jpg` · review video: "
          f"`brain/review/review_360p.mp4` (silent, AI only)", "",
          "Scores: alive = pixels moving inside the shot · beat = longest real gap without a new beat · link · handover · "
          "clean = layout issues · light = brightness (Ref 2 bright look). A shot under 7 gets fixed before the owner sees it.", "",
          "| shot | score | alive | beat (gap s) | link | handover | clean | light (lum) | idea |", "|---|---|---|---|---|---|---|---|---|"]
    for n, tot, p, gap, lum, ni, idea in card_rows:
        md.append(f"| {n} | **{tot}** | {p['alive']} | {p['beat']} ({gap:.1f}) | {p['link']} | {p['handover']} | {p['clean']} ({ni}) | "
                  f"{p['light']} ({lum:.0f}) | {idea[:70]} |")
    md += ["", "## Fix first", ""] + [f"- shot {n}: {tot}/10 — lowest: {min(p, key=p.get)}" for n, tot, p, *_ in weak]
    (out / "scorecard.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    rv = proj / "brain" / "5_review.md"
    if not rv.exists():
        lines = ["# EYE review (the AI fills this after looking at brain/review/sheet_NN.jpg next to the reference)", "",
                 "Per shot answer in one line each: 1) Does the IDEA read in 1 second without the voice? 2) Is the LINK visible "
                 "(who looks at / holds what)? 3) Does it hand over cleanly to the next shot? 4) Anything confusing, empty, "
                 "cluttered, too small, off-style? 5) Better than the reference here? -> FIX (card change) or OK.", ""]
        lines += [f"## Shot {n} ({tot}/10)\n- eye: \n- fix: \n" for n, tot, *_ in card_rows]
        rv.write_text("\n".join(lines), encoding="utf-8")
    print(f"BRAIN REVIEW: {avg}/10 over {len(card_rows)} shots · weakest: " +
          ", ".join(f"shot {n} {tot}" for n, tot, *_ in weak) + f" · sheets in {out}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
