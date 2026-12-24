"""The film as shots. FIRST scripts/analyse_script.py: every sentence is decided in analysis.json. Then the shots follow that analysis.
Times are words: "24:bite" = when the voice says "bite" in line 24; "24:bite+.3" works too. Our own devices: docs/OUR_DEVICES.md"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts")); from filmlib import *

# FIRST scripts/edit_checklist.py: CHECKLIST.md says which device, text look, transition and camera every sentence gets. This file only builds that plan.
# after prep.py: python ../../scripts/shadow_foe.py build/public/art (our Satan). Check time words: scripts/check_words.py
# S(at, background, figures, texts, effects, [D(device, ...)], cam=, tr=, sfx=[...])

# ===== ACT 1 (keep this line: sheet.sh needs it)

main()
