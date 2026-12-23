@echo off
setlocal
cd /d "%~dp0"
title Final Bible Animation Studio - Setup
echo.
echo  === FINAL BIBLE ANIMATION STUDIO: NEW PC SETUP ===
echo  This can take 10 to 30 minutes. Keep the internet on.
echo.
set NEW=0
where git >nul 2>&1 || (echo  Installing Git... & winget install -e --id Git.Git --accept-source-agreements --accept-package-agreements & set NEW=1)
where node >nul 2>&1 || (echo  Installing Node.js... & winget install -e --id OpenJS.NodeJS.LTS --accept-source-agreements --accept-package-agreements & set NEW=1)
where ffmpeg >nul 2>&1 || (echo  Installing FFmpeg... & winget install -e --id Gyan.FFmpeg --accept-source-agreements --accept-package-agreements & set NEW=1)
py -3.11 -c "print()" >nul 2>&1 || (echo  Installing Python 3.11... & winget install -e --id Python.Python.3.11 --accept-source-agreements --accept-package-agreements & set NEW=1)
if %NEW%==1 (
    echo.
    echo  New programs were installed. CLOSE this window and double-click SETUP_NEW_PC.bat ONE more time.
    pause
    exit /b 0
)
echo  [1/5] Python environment...
if not exist ".venv\Scripts\python.exe" py -3.11 -m venv .venv
if not exist ".venv\Scripts\python.exe" (echo  [X] Python environment failed. & pause & exit /b 1)
echo  [2/5] Python packages...
.venv\Scripts\python.exe -m pip install -q -r requirements.txt || (echo  [X] Packages failed. Check the internet and run this file again. & pause & exit /b 1)
echo  [3/5] Render engine...
pushd engine
call npm ci --no-audit --no-fund || (popd & echo  [X] Render engine failed. Check the internet and run this file again. & pause & exit /b 1)
popd
echo  [4/5] Our characters, places and logo...
.venv\Scripts\python.exe -X utf8 scripts\build_cast.py || (echo  [X] Characters failed. & pause & exit /b 1)
echo  [5/5] Test...
.venv\Scripts\python.exe -X utf8 scripts\selftest.py
if defined STUDIO_TEST exit /b 0
echo.
echo  LAST STEP: a small window opens now. Type your ElevenChime key there (only you, nobody else).
.venv\Scripts\python.exe -X utf8 scripts\save_ec_key.py
echo.
echo  Done. Now open this folder in Claude Code and write your topic.
pause
