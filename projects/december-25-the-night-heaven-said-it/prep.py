"""Cut the new images out of the green, trim them, write build/public/art + art.json (sizes)."""
import cv2, json, numpy as np
from pathlib import Path
H=Path(__file__).parent; P=H/"build/public/art"; P.mkdir(parents=True,exist_ok=True); A={}
GREEN=("pr-hut-01","pr-cal-spring-01","pr-tree-01","pr-axe-tree-01","ch-german-tree-01")  # things that ARE green: only the flat background green goes away
def cut2(f):
    i=cv2.imread(str(f)).astype(np.float32); bg=np.median(np.concatenate([i[:12].reshape(-1,3),i[-12:].reshape(-1,3)]),0); d=np.sqrt(((i-bg)**2).sum(2)); near=(d<95).astype(np.uint8)
    n,l,st,_=cv2.connectedComponentsWithStats(near,4); edge=set(np.unique(np.concatenate([l[0],l[-1],l[:,0],l[:,-1]])))-{0}; out=np.isin(l,list(edge))|(cv2.dilate((d<40).astype(np.uint8),np.ones((3,3)))>0); a=cv2.GaussianBlur((~out).astype(np.float32),(3,3),0)
    e=(a<.99); i[...,1]=np.where(e,np.minimum(i[...,1],np.maximum(i[...,0],i[...,2])+6),i[...,1]); ys,xs=np.where(a>.4); o=np.dstack([i,a*255])[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.uint8); k=min(1,1250/o.shape[0]); return cv2.resize(o,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
def cut(f):
    i=cv2.imread(str(f)).astype(np.float32); b,g,r=i[...,0],i[...,1],i[...,2]; ex=g-np.maximum(r,b)
    a=np.clip(1-(ex-40)/110,0,1); m=(a>.5).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(m,8)
    keep=np.isin(l,[k for k in range(1,n) if s[k,4]>(.2*s[1:,4].max() if 'foe' in f.stem else 1500)]); a[~keep&(a>.5)]=0
    if 'foe-hand' in f.stem:
        a[l==1+int(np.argmin([c[0] for c in _[1:]]))]=0
    lim=np.maximum(r,b)+6; i[...,1]=np.where(ex>8,np.minimum(g,lim),g)
    ys,xs=np.where(a>.4); y0,y1,x0,x1=max(ys.min()-4,0),ys.max()+5,max(xs.min()-4,0),xs.max()+5
    o=np.dstack([i,a*255])[y0:y1,x0:x1].astype(np.uint8); k=min(1,1250/o.shape[0]); return cv2.resize(o,None,fx=k,fy=k,interpolation=cv2.INTER_AREA) if k<1 else o
import shutil
OLD=H.parent/"why-god-created-lucifer/build"  # our whole cast so far
for f in (OLD/"public/art").iterdir(): shutil.copy2(f,P/f.name)
A.update(json.loads((OLD/"art.json").read_text())); shutil.copy2(OLD/"public/logo.png",P.parent/"logo.png")
import subprocess, sys  # the pictures of our newer films too
for n in ("why-not-born-december-25","short-no-innkeeper","why-jesus-chose-peter"):
    q=H.parent/n
    if not (q/"build/art.json").exists(): subprocess.run([sys.executable,"-X","utf8","prep.py"],cwd=q,check=True)
    for f in (q/"build/public/art").iterdir():
        if not (P/f.name).exists(): shutil.copy2(f,P/f.name)
    A.update({k:v for k,v in json.loads((q/"build/art.json").read_text()).items() if k not in A})
for f in (H/"extra").glob("*.png"): o=cv2.imread(str(f),-1); A[f.stem]=round(o.shape[1]/o.shape[0],4); shutil.copy2(f,P/f.name)
for f in sorted((H/"new").glob("*.png")):
    if f.stem.startswith("bg-"): cv2.imwrite(str(P/f"{f.stem}.jpg"),cv2.resize(cv2.imread(str(f)),(2240,1260),interpolation=cv2.INTER_AREA),[1,92])
    else: o=(cut2 if f.stem in GREEN else cut)(f); cv2.imwrite(str(P/f"{f.stem}.png"),o); A[f.stem]=round(o.shape[1]/o.shape[0],4)
(H/"build/art.json").write_text(json.dumps(A,indent=1)); print(len(A),"people / things")
import sys
if len(sys.argv)>1:
    W=[]
    for k in A:
        o=cv2.imread(str(P/f"{k}.png"),-1).astype(np.float32); s=min(300/o.shape[0],310/o.shape[1]); o=cv2.resize(o,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); c=np.full((330,316,3),(170,190,120),np.float32); al=o[...,3:]/255; y,x=302-o.shape[0],(316-o.shape[1])//2; c[y:y+o.shape[0],x:x+o.shape[1]]=c[y:y+o.shape[0],x:x+o.shape[1]]*(1-al)+o[...,:3]*al
        c=c.astype(np.uint8).copy(); cv2.putText(c,k[3:-3],(6,322),0,.55,(0,0,0),1,cv2.LINE_AA); W.append(c)
    for f in sorted(P.glob("bg-*.jpg")): c=np.full((330,316,3),255,np.uint8); c[60:238]=cv2.resize(cv2.imread(str(f)),(316,178)); cv2.putText(c,f.stem[3:-3],(6,322),0,.55,(0,0,0),1,cv2.LINE_AA); W.append(c)
    while len(W)%6: W.append(np.zeros((330,316,3),np.uint8))
    cv2.imwrite(str(H/"build/sheet.jpg"),np.vstack([np.hstack(W[i:i+6]) for i in range(0,len(W),6)]))
