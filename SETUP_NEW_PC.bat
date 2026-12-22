@echo off
cd /d "%~dp0"
echo === Final Bible Animation Studio: New PC Setup ===
if not exist ".venv\Scripts\python.exe" (
    echo [1/4] Creating Python virtual environment...
    python -m venv .venv
)
echo [2/4] Installing Python requirements...
.venv\Scripts\python.exe -m pip install -r requirements.txt
echo [3/4] Installing Node dependencies for Remotion engine...
pushd engine
call npm ci
popd
if not exist ".env" (
    echo [4/4] NOTE: Create .env with AI33_API_KEY=your_key_here only if generating NEW voices/SFX.
)
echo === Setup Complete! Next: add the voice key with .venv\Scripts\python -I scripts\save_eo_key.py ===
pause
