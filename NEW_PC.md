# Use the studio on another PC

**You need:** Windows, about 8 GB free space, good internet, and your GitHub account. Linux: `bash SETUP_LINUX.sh` instead of this page.

1. Open PowerShell. Install the two starters (once): `winget install Git.Git GitHub.cli`, then close PowerShell and open it again.
2. Sign in to GitHub: `gh auth login` (GitHub.com, HTTPS, browser).
3. Download the studio: `gh repo clone ravibadra9/Final-Bible-Animation-Studio "$HOME\Desktop\Final Bible Animation Studio"`
4. Open that folder and double-click **`SETUP_NEW_PC.bat`**. It installs everything, builds our characters, and makes a test video. If it says "double-click one more time", do that. Wait for **THIS PC IS READY**.
5. A small window opens at the end: type your ElevenChime key there. Only you, never in a chat.
6. Open the folder in Claude Code and write your topic, for example: **"Topic: Why did God harden Pharaoh's heart?"**

Something red in the test? Run `SETUP_NEW_PC.bat` again, or tell Claude: "run scripts/selftest.py and fix it".

**Not in GitHub (too big):** finished videos, ZIP packages and the voice recordings of old films. New films do not need them. To change an OLD film on the new PC, copy its folder `projects\<film>\voice` with a USB stick.

**Two PCs:** use one at a time. Start = Claude downloads the newest version (`git pull`). End = say "save and push".
