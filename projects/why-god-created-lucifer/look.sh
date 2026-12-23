cd "$(dirname "$0")/../../engine"; P=../projects/why-god-created-lucifer/build
timeout ${T:-$([ "$(uname)" = Linux ] && echo 3000 || echo 90)} npx remotion render src/flat/index.tsx Flat $P/t.mp4 --props=$P/film.json --public-dir=$P/public --scale=0.5 --muted --gl=${GL:-$([ "$(uname)" = Linux ] && echo swangle || echo angle)} ${CONC:+--concurrency=$CONC} --crf=16 --log=error 2>&1 | grep -iE "rror" | head -4 | cut -c1-300
for q in 0 1; do ffmpeg -v error -y -ss $((q*20)) -t 20 -i $P/t.mp4 -vf "fps=1.4,scale=470:-2,tile=4x7:padding=4" -frames:v 1 $P/look_$q.jpg; done
