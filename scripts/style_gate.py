"""STYLE GATE (2026-12-10, owner: "hamara editing bahut boring hai") — measure a RENDERED video with the same tools
that measured the channel's latest upload (Ref 2, Ocean) and fail it when it is duller than that video.

    python -I scripts/style_gate.py <video.mp4>          (free, local; exit code 1 = FAIL)

Runs scripts/analyze_video.py + scripts/deep_style.py into <video dir>/style_check/ and compares with
data/style_targets/{analysis,deep}.json. Targets = Ref 2's own numbers (a little room below them).
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REF = ROOT / "data" / "style_targets"


def measure(video: Path):
    out = video.parent / "style_check"
    out.mkdir(exist_ok=True)
    py = sys.executable
    subprocess.run([py, "-X", "utf8", "-I", str(ROOT / "scripts" / "analyze_video.py"), str(video), str(out)], check=True,
                   capture_output=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(video), "-ac", "1", "-ar", "16000", str(out / "audio16k.wav")],
                   check=True)
    subprocess.run([py, "-X", "utf8", "-I", str(ROOT / "scripts" / "deep_style.py"), str(video), str(out)], check=True,
                   capture_output=True)
    a = json.loads((out / "analysis.json").read_text(encoding="utf-8"))["summary"]
    d = json.loads((out / "deep.json").read_text(encoding="utf-8"))["summary"]
    return a, d


def numbers(a, d):
    cam = d.get("camera", {})
    snd = (d.get("sound") or {}).get("high_band_at_cuts", {})
    return {"cuts_per_min": a.get("cuts_per_min"), "motion_inside": a.get("motion_inside_median"),
            "still_share": a.get("still_fraction"), "local_anim": cam.get("local_anim_median"),
            "brightness": a.get("luma_mean"), "cut_sound_db": snd.get("peak_db"), "cut_sound_hit_pct": snd.get("hit_rate_pct")}


# (name, our value must be >= / <= target, how much room below / above Ref 2)
RULES = [("cuts_per_min", ">=", 0.8), ("motion_inside", ">=", 0.8), ("local_anim", ">=", 0.85), ("still_share", "<=", 1.15),
         ("brightness", ">=", 0.88), ("cut_sound_db", ">=", None), ("cut_sound_hit_pct", ">=", 0.85)]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    video = Path(sys.argv[1]).resolve()
    ours = numbers(*measure(video))
    ref = numbers(json.loads((REF / "analysis.json").read_text(encoding="utf-8"))["summary"],
                  json.loads((REF / "deep.json").read_text(encoding="utf-8"))["summary"])
    fails = []
    print(f"STYLE GATE vs latest video (Ref 2): {video.name}")
    for k, op, room in RULES:
        o, r = ours.get(k), ref.get(k)
        if o is None or r is None:
            print(f"  ? {k:18} ours {o}  ref {r}")
            continue
        tgt = (r - 3) if room is None else (r * room)
        ok = o >= tgt if op == ">=" else o <= tgt
        fails += [] if ok else [k]
        print(f"  {'✓' if ok else '✗'} {k:18} ours {o:<8} target {op} {round(tgt, 2):<8} (latest video {r})")
    print("STYLE GATE:", "PASS" if not fails else "FAIL (" + ", ".join(fails) + ")")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
