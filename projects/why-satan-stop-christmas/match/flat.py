"""Turn our finely drawn cut-outs into the flat look: thick black outline, white fill, ONE warm grey shadow, few inner lines."""
import sys, cv2, numpy as np
from pathlib import Path
R=Path(__file__).resolve().parents[3]; L=R/"library/master_cutouts"; O=Path(__file__).parent/"cut"; O.mkdir(exist_ok=True)
def flat(name,H,red=False,line=1.0,contour=7,keep=None):
    im=cv2.imread(str(L/f"{name}.png"),cv2.IMREAD_UNCHANGED); s=H/im.shape[0]
    im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); p=contour+6
    im=cv2.copyMakeBorder(im,p,p,p,p,cv2.BORDER_CONSTANT,value=(0,0,0,0))
    bgr,a=im[...,:3].astype(np.float32),im[...,3]
    m=(a>128).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
    g=bgr.max(2) if red else cv2.cvtColor(bgr.astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32); g[m==0]=255
    if keep:  # coloured cloth: read its folds as if it were white cloth
        hsv=cv2.cvtColor(cv2.medianBlur(bgr.astype(np.uint8),5),cv2.COLOR_BGR2HSV); c=(hsv[...,1]>95)&(hsv[...,2]>38)&(m>0)
        for h0 in keep:
            z=c&(np.minimum(abs(hsv[...,0].astype(int)-h0),180-abs(hsv[...,0].astype(int)-h0))<14)
            if z.sum()>50: v=bgr.max(2); g[z]=np.clip(v[z]*(225/np.percentile(v[z],60)),0,255)
    loc=cv2.GaussianBlur(g,(0,0),H/90)
    ink=((g<(70 if red else 105))|((loc-g)>(34 if red else 52))).astype(np.uint8)&m
    # drop tiny hatch lines, keep the drawing lines, then make them bolder
    n,lab,st,_=cv2.connectedComponentsWithStats(ink,8); big=np.isin(lab,[i for i in range(1,n) if st[i,4]>H*H*3.2e-5*line]).astype(np.uint8)
    k=max(1,round(H/520)); big=cv2.dilate(big,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*k-1,2*k-1))) if k>1 else big
    tone=cv2.medianBlur(cv2.GaussianBlur(np.where(ink>0,loc,g).astype(np.float32),(0,0),H/170).astype(np.uint8),9)
    if red: base,shade=(22,14,176),(14,8,120); th=np.percentile(tone[m>0],38)
    else: base,shade=(255,255,255),(190,186,204); th=205
    sh=cv2.morphologyEx(((tone<th)&(m>0)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7),np.uint8)); sh=cv2.medianBlur(sh*255,11)>127
    out=np.zeros_like(im); out[...,:3]=base; out[sh,:3]=shade
    if keep:
        for h0,(hi,lo) in keep.items():
            z=c&(np.minimum(abs(hsv[...,0].astype(int)-h0),180-abs(hsv[...,0].astype(int)-h0))<14)
            z=cv2.morphologyEx(z.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))>0; z&=m>0
            out[z&~sh,:3]=hi; out[z&sh,:3]=lo
    out[big>0,:3]=(24,20,22)
    full=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*contour+1,2*contour+1))); ring=(full>0)&(m==0); out[ring,:3]=(24,20,22)
    e=cv2.GaussianBlur((full*255).astype(np.uint8),(3,3),0); out[...,3]=e
    cv2.imwrite(str(O/f"{name}.png"),out)
for n,h,kw in [("ch-antiochus-throne-01",860,dict(keep={0:((40,36,196),(26,22,140))})),("ch-satan-accuser-point-01",980,dict(red=True)),("ch-adversary-red-01",980,dict(red=True)),("ch-roman-soldiers-01",560,{}),("ch-michael-archangel-01",620,{}),("ch-presenter2-explain-01",900,dict(keep={90:((122,118,18),(88,84,10)),22:((34,169,229),(20,120,180))})),
 ("ch-israelites-bowing-01",420,{}),("ch-mourners-crowd-01",480,{}),("ch-father-child-01",620,{}),("pr-god-hands-01",620,{}),("pr-god-crown-emblem-01",420,{}),("ch-council-elders-01",520,{})]: flat(n,h,**kw)
fs=sorted(O.glob("*.png")); W=[]
for f in fs:
    i=cv2.imread(str(f),-1); s=420/i.shape[0]; i=cv2.resize(i,None,fx=s,fy=s,interpolation=cv2.INTER_AREA).astype(np.float32); al=i[...,3:]/255; W.append((i[...,:3]*al+np.array([150,190,120])*(1-al)).astype(np.uint8))
rows=[];cur=[]
w=0
for i in W:
    if w+i.shape[1]>1900 and cur: rows.append(cur);cur=[];w=0
    cur.append(i);w+=i.shape[1]
rows.append(cur); img=np.vstack([cv2.copyMakeBorder(np.hstack(r),0,6,0,1900-sum(x.shape[1] for x in r),cv2.BORDER_CONSTANT,value=(150,190,120)) if sum(x.shape[1] for x in r)<=1900 else cv2.resize(np.hstack(r),(1900,426)) for r in rows]); cv2.imwrite(str(O.parent/"cast.jpg"),img)
