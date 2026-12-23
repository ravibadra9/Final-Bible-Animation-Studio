"""OUR SATAN: turns every red hooded figure (ch-foe-*) into the living shadow: near black violet, white eyes, violet rim light. usage: shadow_foe.py projects/<slug>/build/public/art"""
import sys,cv2,numpy as np; from pathlib import Path
for f in sorted(Path(sys.argv[1]).glob("ch-foe*.png")):
    if (f.parent/(f.stem+".shadow")).exists(): continue
    o=cv2.imread(str(f),-1).astype(np.float32); b,g,r,a=[o[...,k] for k in range(4)]; red=(r>g*1.35)&(r>b*1.35)&(r>45); l=np.clip(r/190,0,1)[...,None]
    c=np.array([28,8,14],np.float32)*(1-l)+np.array([104,44,62],np.float32)*l; o[...,:3]=np.where(red[...,None],c,o[...,:3])
    n,lb,st,_=cv2.connectedComponentsWithStats((a>12).astype(np.uint8),8)
    for q in range(1,n):
        if a[lb==q].max()<150: o[...,3][lb==q]=0   # faint specks
    p=26; o=cv2.copyMakeBorder(o,p,p,p,p,cv2.BORDER_CONSTANT,value=(0,0,0,0)); A=o[...,3]/255; w=cv2.GaussianBlur(cv2.dilate(A,np.ones((9,9))),(0,0),7); glow=np.array([255,140,170],np.float32); out=np.zeros_like(o); ga=np.clip(w*.95,0,1)*(1-A); T=A+ga
    out[...,:3]=(o[...,:3]*A[...,None]+glow*ga[...,None])/np.maximum(T,1e-3)[...,None]; out[...,3]=T*255; cv2.imwrite(str(f),out.astype(np.uint8)); (f.parent/(f.stem+".shadow")).touch()
print("shadow figures ready")
import json; J=Path(sys.argv[1]).resolve().parents[1]/"art.json"; A=json.loads(J.read_text())   # the figures got a rim: write their new sizes
for k in A:
    if k.startswith("ch-foe"): o=cv2.imread(str(Path(sys.argv[1])/f"{k}.png"),-1); A[k]=round(o.shape[1]/o.shape[0],4)
J.write_text(json.dumps(A,indent=1)); print("sizes updated")
