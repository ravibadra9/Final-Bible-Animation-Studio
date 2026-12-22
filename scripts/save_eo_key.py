"""Save the ElevenLabsOfficial key into Windows Credential Manager. A small window opens; the owner pastes the key
(shown as dots) and presses OK. The key is never printed or written to a file. usage: .venv\\Scripts\\python -I scripts\\save_eo_key.py"""
import sys, tkinter as tk
from pathlib import Path
from tkinter import messagebox, simpledialog

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "app"))
import elofficial as eo  # noqa: E402

root = tk.Tk()
root.withdraw()
root.attributes("-topmost", True)
k = (simpledialog.askstring("ElevenLabsOfficial key", "Paste your ElevenLabsOfficial key (Ctrl+V) and press OK:",
                            show="•", parent=root) or "").strip()
if not k:
    messagebox.showinfo("ElevenLabsOfficial key", "Nothing was pasted; nothing saved.", parent=root)
    sys.exit(1)
eo.set_key(k)
try:
    me = eo.ElevenOfficial(key=k).me(fresh=True)
    msg = f"Saved ✓\nPlan {me.get('plan')} · engines {', '.join(me.get('unlocked_engines') or [])}"
except eo.EOError as e:
    msg = f"Saved, but the test call failed:\n{e}"
messagebox.showinfo("ElevenLabsOfficial key", msg, parent=root)
print(msg.replace("\n", " "))
