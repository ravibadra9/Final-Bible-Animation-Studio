# Use the studio on another PC

**You need:** Windows, about 8 GB free space, good internet (a GitHub account only to save work back). Linux: `bash SETUP_LINUX.sh` instead of this page.

**Easiest:** open Claude Code on the new PC and paste: "Open https://github.com/ravibadra9/Final-Bible-Animation-Studio, read README.md and do what it says. Topic: ..." It does everything below by itself.

**By hand:**
1. Open PowerShell. Install Git (once): `winget install Git.Git`, then close PowerShell and open it again.
2. Download the studio (no sign-in needed): `git clone https://github.com/ravibadra9/Final-Bible-Animation-Studio.git "$HOME\Desktop\Final Bible Animation Studio"`
3. Only to SAVE work back to GitHub from that PC: `winget install GitHub.cli`, then `gh auth login`.
4. Open that folder and double-click **`SETUP_NEW_PC.bat`**. It installs everything, builds our characters, and makes a test video. If it says "double-click one more time", do that. Wait for **THIS PC IS READY**.
5. A small window opens at the end: type your ElevenChime key there. Only you, never in a chat.
6. Open the folder in Claude Code and write your topic, for example: **"Topic: Why did God harden Pharaoh's heart?"**

Something red in the test? Run `SETUP_NEW_PC.bat` again, or tell Claude: "run scripts/selftest.py and fix it".

**Not in GitHub (too big):** finished videos, ZIP packages and the voice recordings of old films. New films do not need them. To change an OLD film on the new PC, copy its folder `projects\<film>\voice` with a USB stick.

**Two PCs:** use one at a time. Start = Claude downloads the newest version (`git pull`). End = say "save and push".
