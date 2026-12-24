# the 1-minute test: no analysis gate (that comes with a full film)
PATH="$(cd "$(dirname "$0")/../.." && pwd)/.venv/Scripts:$PATH"; export PATH
N=$(basename "$(cd "$(dirname "$0")" && pwd)"); cd "$(dirname "$0")/../../engine" || exit 1; P=../projects/$N
mkdir -p $P/out; npx remotion render src/flat/index.tsx Flat $P/out/film_1080p.mp4 --props=$P/build/film.json --public-dir=$P/build/public --gl=${GL:-$([ "$(uname)" = Linux ] && echo swangle || echo angle)} --crf=18 --audio-bitrate=256k --log=error 2>&1 | tail -4; echo FINISHED
