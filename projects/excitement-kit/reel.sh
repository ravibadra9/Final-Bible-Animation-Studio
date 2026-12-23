# reel.sh <reel name>: full 1080p show reel with calm music -> out/<name>.mp4
cd "$(dirname "$0")/../../engine"; K=../projects/excitement-kit; PUB=../projects/why-god-created-lucifer/build/public
npx remotion render src/flat/index.tsx Flat $K/build/$1_v.mp4 --props=$K/build/$1.json --public-dir=$PUB --muted --gl=${GL:-$([ "$(uname)" = Linux ] && echo swangle || echo angle)} ${CONC:+--concurrency=$CONC} --crf=19 --log=error 2>&1 | grep -iE rror | head -3
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $K/build/$1_v.mp4); ffmpeg -v error -y -i $K/build/$1_v.mp4 -i ../library/music/mystery-01.mp3 -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-18:TP=-2,afade=t=in:d=1,afade=t=out:st=$(python -c "print($D-3)"):d=3" -c:a aac -b:a 192k -t $D $K/out/$1.mp4; echo reel $D
