# two moments of every device -> build/s_1..3.jpg
cd "$(dirname "$0")/../../engine"; Q=../projects/signature-kit/build
timeout 110 npx remotion render src/flat/index.tsx Sheet $Q/sheet.mp4 --props=$Q/reel50.json --public-dir=../projects/signature-demo/build/public --scale=0.4 --muted --gl=angle --crf=14 --log=error 2>&1 | grep -iE "rror" | head -5 | cut -c1-400
for i in 0 1 2; do ffmpeg -v error -y -i $Q/sheet.mp4 -vf "select='between(n,$((i*36)),$((i*36+35)))',scale=460:-2,tile=4x9:padding=4" -fps_mode vfr -frames:v 1 $Q/s_$((i+1)).jpg & done; wait
