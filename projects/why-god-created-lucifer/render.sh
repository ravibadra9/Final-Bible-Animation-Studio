# LOCKED: a repetitive film is not rendered
PYTHONIOENCODING=utf8 python "$(dirname "$0")/../../scripts/variety.py" "$(dirname "$0")" || exit 1
cd "$(dirname "$0")/../../engine"; P=../projects/why-god-created-lucifer
mkdir -p $P/out; npx remotion render src/flat/index.tsx Flat $P/out/Why_God_Created_Lucifer_1080p.mp4 --props=$P/build/film.json --public-dir=$P/build/public --gl=${GL:-$([ "$(uname)" = Linux ] && echo swangle || echo angle)} ${CONC:+--concurrency=$CONC} --crf=18 --audio-bitrate=256k --log=error 2>&1 | tail -4; echo FINISHED
