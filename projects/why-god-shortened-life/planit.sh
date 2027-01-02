# plan -> checklist -> gate
cd "$(dirname "$0")"; PY=../../.venv/Scripts/python.exe; export PYTHONIOENCODING=utf8
$PY -X utf8 film.py --plan && $PY -X utf8 ../../scripts/edit_checklist.py . >/dev/null; $PY -X utf8 ../../scripts/edit_checklist.py . --check
