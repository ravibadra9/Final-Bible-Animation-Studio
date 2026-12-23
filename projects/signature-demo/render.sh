cd "$(dirname "$0")/../../engine"; P=../projects/signature-demo
mkdir -p $P/out; npx remotion render src/flat/index.tsx Flat $P/out/Signature_Demo_1080p.mp4 --props=$P/build/film.json --public-dir=$P/build/public --gl=${GL:-$([ "$(uname)" = Linux ] && echo swangle || echo angle)} ${CONC:+--concurrency=$CONC} --crf=18 --audio-bitrate=256k --log=error 2>&1 | tail -4; echo FINISHED
