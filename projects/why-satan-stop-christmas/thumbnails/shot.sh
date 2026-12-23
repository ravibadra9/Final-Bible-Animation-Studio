# usage: shot.sh <mary art> <joseph art>  -> thumb_4.jpg + ../build/thumbs.jpg (big + phone size)
cd "$(dirname "$0")"; python make.py "$1" "$2"; E="/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"; W=$(cygpath -m "$PWD")
timeout 40 "$E" --headless --disable-gpu --allow-file-access-from-files --hide-scrollbars --user-data-dir="$W/_e" --virtual-time-budget=6000 --window-size=1280,720 --screenshot="$W/t.png" "file:///$W/4.html" >/dev/null 2>&1; for k in 1 2 3 4 5 6; do [ -s t.png ] && break; sleep 1; done
ffmpeg -v error -y -i t.png -q:v 2 thumb_4.jpg
ffmpeg -v error -y -i thumb_4.jpg -i thumb_2.jpg -i thumb_3.jpg -filter_complex "[0]split[a][b];[a]scale=960:-2[x];[b]scale=200:-2[p];[1]scale=200:-2[q];[2]scale=200:-2[r];[p][q][r]hstack=3,pad=960:120:0:4[s];[x][s]vstack" ../build/thumbs.jpg; rm -rf _e t.png [1234].html
