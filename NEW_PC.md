# Use the studio on another PC

**You need:** about 5 GB free space and internet.

1. Open PowerShell and install the tools (once):
   `winget install Git.Git GitHub.cli Python.Python.3.11 OpenJS.NodeJS.LTS Gyan.FFmpeg`
   Close PowerShell and open it again.
2. Sign in: `gh auth login` (GitHub.com, HTTPS, browser).
3. Download the studio: `gh repo clone ravibadra9/Final-Bible-Animation-Studio "$HOME\Documents\Final Bible Animation Studio"`
4. Open that folder and double-click **`SETUP_NEW_PC.bat`**. Wait for "Setup Complete".
5. Add your voice key yourself: `.venv\Scripts\python -I scripts\save_eo_key.py` (a small window opens).
6. Open the folder in Claude Code and type only your topic, for example: **"Topic: Why did God harden Pharaoh's heart?"**

**Every day:** start = Claude pulls the newest version. End = say "save and push". Use one PC at a time.
