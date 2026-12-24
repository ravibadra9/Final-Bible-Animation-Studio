PATH="$(cd "$(dirname "$0")/../.." && pwd)/.venv/Scripts:$PATH"; export PATH  # our own Python, the same on every PC
# LOCKED ORDER: no analysis = no film. Then variety, then the render.
export PYTHONIOENCODING=utf8; D="$(cd "$(dirname "$0")" && pwd)"; N=$(basename "$D"); cd "$D/../../engine" || exit 1; P=../projects/$N
python ../scripts/analyse_script.py $P --check || exit 1
[ -f $P/demo ] || python ../scripts/variety.py $P || exit 1
mkdir -p $P/out; npx remotion render src/flat/index.tsx Flat $P/out/film_1080p.mp4 --props=$P/build/film.json --public-dir=$P/build/public --gl=${GL:-$([ "$(uname)" = Linux ] && echo swangle || echo angle)} ${CONC:+--concurrency=$CONC} --crf=18 --audio-bitrate=256k --log=error 2>&1 | tail -4; echo FINISHED
