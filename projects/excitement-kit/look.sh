# look.sh <reel name>: small preview -> build/<name>_0..n.jpg (4 moments of every 3 seconds)
cd "$(dirname "$0")/../../engine"; K=../projects/excitement-kit/build; PUB=../projects/why-god-created-lucifer/build/public
timeout ${T:-$([ "$(uname)" = Linux ] && echo 3000 || echo 110)} npx remotion render src/flat/index.tsx Flat $K/$1.mp4 --props=$K/$1.json --public-dir=$PUB --scale=0.5 --muted --gl=${GL:-$([ "$(uname)" = Linux ] && echo swangle || echo angle)} ${CONC:+--concurrency=$CONC} --crf=16 --log=error 2>&1 | grep -iE "rror" | head -4 | cut -c1-400
rm -f $K/$1_*.jpg; for q in 0 1 2 3; do ffmpeg -v error -y -ss $((q*20)) -t 20 -i $K/$1.mp4 -vf "fps=1.4,scale=470:-2,tile=4x7:padding=4" -frames:v 1 $K/$1_$q.jpg 2>/dev/null; done; ls $K/$1_*.jpg | wc -l
