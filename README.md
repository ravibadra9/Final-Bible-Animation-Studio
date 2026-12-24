# Why In The Bible: animation studio

A Bible question goes in, a finished animated YouTube video comes out: script, voice, animation, sound, thumbnails, SEO text and Spanish subtitles.

## You are an AI agent (Claude Code) and got only this link? Do this now
**Linux**
```bash
git clone --depth 1 https://github.com/ravibadra9/Final-Bible-Animation-Studio.git
cd Final-Bible-Animation-Studio && bash SETUP_LINUX.sh
source .venv/bin/activate
```
**Windows** (PowerShell; no Git yet: `winget install -e --id Git.Git`, then a new shell)
```powershell
git clone --depth 1 https://github.com/ravibadra9/Final-Bible-Animation-Studio.git "$HOME\Desktop\Final Bible Animation Studio"
cd "$HOME\Desktop\Final Bible Animation Studio"; $env:STUDIO_TEST='1'; cmd /c "`"$PWD\SETUP_NEW_PC.bat`"" '<nul'
```
If it says that new programs were installed, open a new shell (so it finds them) and run the setup line again.

1. The setup can take 5 to 30 minutes: run it in the background. It must end with **THIS PC IS READY**. If not, fix what it names and run it again.
2. Read **`MUSE_AI_HANDOFF.md`** and `CLAUDE.md`. They say everything: the steps, the commands, the locked rules.
3. Voice key: if the test says the key is not saved, ask the owner to type it: Linux `bash scripts/set_key.sh` in a terminal, Windows: run `.venv\Scripts\python scripts\save_ec_key.py`, a small window opens for the owner. **Never ask for the key in the chat.**
4. All commands of a film run in bash (Windows: Git Bash). Then make the video for the topic you were given, from start to finished package.

## For people
| | |
|---|---|
| Set up Windows | `NEW_PC.md` |
| Set up Linux | `bash SETUP_LINUX.sh` |
| What is done, what is next | `HANDOFF.md` |
| How a video is made | `MUSE_AI_HANDOFF.md`, `docs/MAKE_A_VIDEO.md` |

This repo is public to read. The art, scripts, music and channel name are **not** free to reuse.
