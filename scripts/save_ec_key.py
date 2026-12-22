"""The owner saves the ElevenChime key: a small window opens, paste, OK. The key goes into Windows Credential Manager and is never printed.
usage: .venv\\Scripts\\python -I scripts\\save_ec_key.py"""
import sys, tkinter as tk
from pathlib import Path
from tkinter import messagebox, simpledialog

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "app"))
import elevenchime as ec  # noqa: E402

root = tk.Tk()
root.withdraw()
root.attributes("-topmost", True)
k = (simpledialog.askstring("ElevenChime key", "Paste your ElevenChime key (Ctrl+V) and press OK:", show="•", parent=root) or "").strip()
if not k:
    messagebox.showinfo("ElevenChime key", "Nothing was pasted; nothing saved.", parent=root)
    sys.exit(1)
ec.set_key(k)
try:
    n = len(ec.ElevenChime(key=k).voices("David"))
    msg = f"Saved. The key works ({n} voices found)."
except ec.ECError as e:
    msg = f"Saved, but the test failed:\n{e}"
messagebox.showinfo("ElevenChime key", msg, parent=root)
print(msg)
