PATH="$(cd "$(dirname "$0")/../.." && pwd)/.venv/Scripts:$PATH"; export PATH  # our own Python, the same on every PC
# usage: sheet.sh -> build/check_1..5.jpg (two moments of every shot, 40 shots a page)
export N=$(basename "$(cd "$(dirname "$0")" && pwd)"); cd "$(dirname "$0")/../../engine" || exit 1; P=../projects/$N/build
npx remotion render src/flat/index.tsx Sheet $P/sheet.mp4 --props=$P/film.json --public-dir=$P/public --scale=0.25 --muted --gl=${GL:-$([ "$(uname)" = Linux ] && echo swangle || { command -v nvidia-smi >/dev/null && echo vulkan || echo angle; })} ${CONC:+--concurrency=$CONC} --crf=14 --log=error 2>&1 | grep -iE "error" | head -5
python - <<'P'
import cv2,json,numpy as np,re
import os; P='../projects/'+os.environ['N']+'/build/'; S=re.findall(r'S\("([^"]+)"|V\("([^"]+)"|CAL\("([^"]+)"',open(P+'../film.py',encoding='utf8').read().split('ACT 1',1)[1].split('# ===== times')[0]); S=[a or b or c for a,b,c in S]
c=cv2.VideoCapture(P+'sheet.mp4'); F=[]
while 1:
    ok,f=c.read()
    if not ok: break
    F.append(cv2.resize(f,(312,176) if f.shape[1]>f.shape[0] else (176,312),interpolation=cv2.INTER_AREA))
T=[]
for i in range(0,len(F),2):
    t=np.hstack(F[i:i+2]); t=cv2.copyMakeBorder(t,0,18,0,6,cv2.BORDER_CONSTANT,value=(255,255,255)); cv2.putText(t,f"#{i//2}  {S[i//2] if i//2<len(S) else ''}",(4,t.shape[0]-4),0,.45,(0,0,0),1,cv2.LINE_AA); T.append(t)
n=0
for k in range(0,len(T),30):
    p=T[k:k+30]
    while len(p)%3: p.append(np.full_like(T[0],255))
    n+=1; cv2.imwrite(f'{P}check_{n}.jpg',np.vstack([np.hstack(p[j:j+3]) for j in range(0,len(p),3)]),[1,82])
print(len(T),'shots',n,'pages')
P
