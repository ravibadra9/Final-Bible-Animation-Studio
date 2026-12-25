"""NEW PC, STEP 1: builds our whole cast (all cut-out people, things, places + logo) from the pictures in GitHub. Free, about a minute. Run once after cloning; SETUP_NEW_PC.bat does it."""
import subprocess, sys, shutil; from pathlib import Path
R = Path(__file__).resolve().parents[1]; P = R / "projects"
if (R / "library/cast/art.json").exists():   # since 2026-12-25 the finished pictures are on GitHub: only copy them, nothing is cut again
    subprocess.run([sys.executable, "-X", "utf8", str(R / "scripts/cast_library.py"), "use", str(P / "why-god-created-lucifer")], check=True); print("CAST READY:", len(list((P / "why-god-created-lucifer/build/public/art").glob("*.*"))), "pictures"); sys.exit()
for n in ("why-satan-stop-christmas", "why-celebrate-christmas", "why-god-created-lucifer"):  # this order: every film adds to the one before
    D = P / n; (D / "build/public/art").mkdir(parents=True, exist_ok=True); shutil.copy2(R / "library/logo.png", D / "build/public/logo.png")
    subprocess.run([sys.executable, "-X", "utf8", "prep.py"], cwd=D, check=True)
print("CAST READY:", len(list((P / "why-god-created-lucifer/build/public/art").glob("*.*"))), "pictures")
