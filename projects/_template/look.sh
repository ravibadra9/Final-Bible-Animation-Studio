PATH="$(cd "$(dirname "$0")/../.." && pwd)/.venv/Scripts:$PATH"; export PATH  # our own Python, the same on every PC
# small moving test: build/look_0..3.jpg (3 pictures per second)
N=$(basename "$(cd "$(dirname "$0")" && pwd)"); cd "$(dirname "$0")/../../engine"; P=../projects/$N/build
timeout ${T:-$([ "$(uname)" = Linux ] && echo 3000 || echo 150)} npx remotion render src/flat/index.tsx Flat $P/t.mp4 --props=$P/film.json --public-dir=$P/public --scale=0.4 --muted --gl=${GL:-$([ "$(uname)" = Linux ] && echo swangle || { command -v nvidia-smi >/dev/null && echo vulkan || echo angle; })} ${CONC:+--concurrency=$CONC} --crf=16 --log=error 2>&1 | grep -iE "rror" | head -4 | cut -c1-400
for q in 0 1 2 3; do ffmpeg -v error -y -ss $((q*18)) -t 18.6 -i $P/t.mp4 -vf "fps=2.6,scale=312:-2,tile=6x8:padding=3" -frames:v 1 $P/look_$q.jpg & done; wait
