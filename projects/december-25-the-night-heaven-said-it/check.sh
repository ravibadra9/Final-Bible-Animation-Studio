PATH="$(cd "$(dirname "$0")/../.." && pwd)/.venv/Scripts:$PATH"; export PATH  # our own Python, the same on every PC
# final checks of the rendered film: size, loudness, black or frozen parts, movement, brightness (4 pieces side by side)
cd "$(dirname "$0")"; V=${1:-out/film_1080p.mp4}
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate -of csv=p=0 "$V"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V" | cut -d. -f1); q=$((D/4+1))
(ffmpeg -hide_banner -nostats -i "$V" -vn -af ebur128=framelog=quiet:peak=true -f null - 2>&1 | grep -E " I:|LRA:|Peak:") &
for k in 0 1 2 3; do (ffmpeg -hide_banner -nostats -ss $((k*q)) -t $q -i "$V" -an -vf "scale=320:-2,blackdetect=d=0.4:pix_th=0.05,freezedetect=n=0.0006:d=1.2" -f null - 2>&1 | grep -oE "black_start.*|freeze_(start|duration): .*" | sed "s/^/+$((k*q))s /") & done; wait
