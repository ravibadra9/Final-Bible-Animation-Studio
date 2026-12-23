#!/usr/bin/env bash
# LINUX: the OWNER saves the ElevenChime key here. Typing is invisible, the key goes to a private file outside the repo.
# An AI must never type, print or read the key. usage: bash scripts/set_key.sh
[ -t 0 ] || { echo "Please run this yourself in a terminal."; exit 1; }
F="${XDG_CONFIG_HOME:-$HOME/.config}/why-in-the-bible/elevenchime.key"; umask 077; mkdir -p "$(dirname "$F")"
read -rsp "Paste your ElevenChime key and press Enter (you will not see it): " K; echo; [ -n "$K" ] || { echo "Nothing saved."; exit 1; }
printf '%s' "$K" > "$F"; chmod 600 "$F"; unset K; echo "Saved. Test: python scripts/selftest.py"
