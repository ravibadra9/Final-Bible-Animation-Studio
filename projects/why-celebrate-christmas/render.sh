cd "/c/Users/admin/Desktop/Final Bible Animation Studio/engine"; P=../projects/why-celebrate-christmas
mkdir -p $P/out; npx remotion render src/flat/index.tsx Flat $P/out/Why_Do_Christians_Celebrate_Christmas_1080p.mp4 --props=$P/build/film.json --public-dir=$P/build/public --gl=angle --crf=18 --audio-bitrate=256k --log=error 2>&1 | tail -4; echo FINISHED
