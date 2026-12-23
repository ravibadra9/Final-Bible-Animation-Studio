#!/usr/bin/env bash
# ONE COMMAND SETUP FOR LINUX (also for servers without a screen). usage: bash SETUP_LINUX.sh
# Installs what is missing, builds our characters, renders a real test second. Safe to run again.
cd "$(dirname "$0")" || exit 1
say(){ echo; echo "=== $*"; }; die(){ echo; echo "[X] $*"; exit 1; }
SUDO=""; ROOT=0
if [ "$(id -u)" = 0 ]; then ROOT=1; elif sudo -n true 2>/dev/null; then ROOT=1; SUDO="sudo -n"; fi
export DEBIAN_FRONTEND=noninteractive
if command -v apt-get >/dev/null && [ $ROOT = 1 ]; then
  say "[1/6] System programs"
  $SUDO apt-get update -qq || echo "apt update had a problem, going on"
  $SUDO apt-get install -y -qq git curl ca-certificates xz-utils ffmpeg python3 python3-venv python3-pip fonts-liberation libnss3 libdbus-1-3 libatk1.0-0 libatk-bridge2.0-0 libcups2 libgbm1 libxkbcommon0 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 libpango-1.0-0 libcairo2 libglib2.0-0 >/dev/null \
    || $SUDO apt-get install -y -qq git curl ca-certificates xz-utils ffmpeg python3 python3-venv python3-pip libnss3 libgbm1 >/dev/null || echo "apt install had a problem, going on"
  # Ubuntu 24.04 has other names for these two
  $SUDO apt-get install -y -qq libasound2t64 >/dev/null 2>&1 || $SUDO apt-get install -y -qq libasound2 >/dev/null 2>&1
else
  say "[1/6] No apt or no admin rights: using only what can be installed inside this folder"
fi

say "[2/6] Python environment"
PY=""; for p in python3.11 python3.12 python3.13 python3.10 python3; do command -v $p >/dev/null && $p -c "import sys;sys.exit(not (3,10)<=sys.version_info[:2]<=(3,13))" && { PY=$p; break; }; done
[ -n "$PY" ] || die "Python 3.10 to 3.13 is needed."
[ -x .venv/bin/python ] || $PY -m venv .venv || die "Could not make .venv (is python3-venv installed?)"
[ -e .venv/Scripts ] || ln -s bin .venv/Scripts      # so every command in our notes (.venv/Scripts/python) works here too
export PATH="$PWD/.venv/bin:$PATH"
say "[3/6] Python packages (some minutes the first time)"
python -m pip install -q --upgrade pip; python -m pip install -q -r requirements.txt || die "Python packages failed. Check the internet and run this again."

if ! command -v ffmpeg >/dev/null || ! command -v ffprobe >/dev/null; then
  echo "ffmpeg is missing: putting a copy into .venv"
  python -m pip install -q static-ffmpeg && python - <<'P'
import os, sys; from pathlib import Path; from static_ffmpeg import run
for n, f in zip(("ffmpeg", "ffprobe"), run.get_or_fetch_platform_executables_else_raise()):
    t = Path(sys.prefix) / "bin" / n; t.unlink(missing_ok=True); os.symlink(f, t)
P
fi
if ! command -v node >/dev/null || [ "$(node -p 'parseInt(process.versions.node)')" -lt 20 ]; then
  echo "Node.js is missing or old: putting version 22 into .venv"
  python -m pip install -q nodeenv && python -m nodeenv -q -p --prebuilt --node=22.12.0 || die "Node.js could not be installed."; hash -r
fi

say "[4/6] Render engine"
(cd engine && npm ci --no-audit --no-fund --loglevel=error && npx remotion browser ensure) || die "Render engine failed. Check the internet and run this again."
say "[5/6] Our characters, places and logo"
python -X utf8 scripts/build_cast.py || die "Characters failed."
say "[6/6] Test"
python -X utf8 scripts/selftest.py; R=$?
echo; echo "In every new terminal first:  cd \"$PWD\" && source .venv/bin/activate"; exit $R
