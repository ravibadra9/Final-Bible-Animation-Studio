#!/usr/bin/env bash
# From finished shots to the finished film: sound, the three gates, render on the graphics card, black disclaimer page (3x voice). Can be started again: finished render pieces are kept.
# usage: bash scripts/finish_film.sh projects/<slug>
cd "$(dirname "${BASH_SOURCE[0]}")/.." || exit 1; P="$1"; PY=.venv/Scripts/python.exe; export PYTHONIOENCODING=utf8 PATH="$PATH:/c/Program Files/nodejs"
$PY -X utf8 $P/film_sound.py || exit 1
$PY -X utf8 scripts/edit_checklist.py $P --check --built | grep -v "note:" | tail -12; [ "${PIPESTATUS[0]}" = 0 ] || exit 1
$PY -X utf8 scripts/analyse_script.py $P --check | tail -4; [ "${PIPESTATUS[0]}" = 0 ] || exit 1
$PY -X utf8 scripts/variety.py $P | tail -6 | cut -c1-300; [ "${PIPESTATUS[0]}" = 0 ] || exit 1
mkdir -p $P/out; [ -f $P/out/_without_page.mp4 ] || { $PY -u -X utf8 scripts/render_gpu.py $P/build/film.json $P/build/public $P/out/film_1080p.mp4 --cards nvidia --piece 3000 || exit 1; mv $P/out/film_1080p.mp4 $P/out/_without_page.mp4; }
$PY -X utf8 scripts/disclaimer.py $P --in out/_without_page.mp4 || exit 1; mv -f $P/out/_new.mp4 $P/out/film_1080p.mp4; echo "FILM READY $P"
