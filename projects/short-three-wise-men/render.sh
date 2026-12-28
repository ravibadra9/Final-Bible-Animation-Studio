PATH="$(cd "$(dirname "$0")/../.." && pwd)/.venv/Scripts:$PATH"; export PATH  # our own Python, the same on every PC
# LOCKED ORDER: no analysis = no film. Then variety, then the render.
export PYTHONIOENCODING=utf8; D="$(cd "$(dirname "$0")" && pwd)"; N=$(basename "$D"); cd "$D/../../engine" || exit 1; P=../projects/$N
python ../scripts/edit_checklist.py $P --check --built || exit 1  # LOCKED (owner, 2026-12-24): the plan of the checklist must be in the film
python ../scripts/analyse_script.py $P --check || exit 1
[ -f $P/demo ] || python ../scripts/variety.py $P || exit 1
python ../scripts/render_gpu.py $P/build/film.json $P/build/public $P/out/film_1080p.mp4 --cards ${CARDS:-nvidia} || exit 1  # LOCKED (owner, 2026-12-24): always on the graphics card
