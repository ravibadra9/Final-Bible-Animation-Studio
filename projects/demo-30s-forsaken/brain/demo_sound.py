"""Demo without a paid voice: music + sounds are mixed as if the voice were there (a guide noise sets the levels, then it is left out)."""
import json, sys
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[3]; P=ROOT/"projects/demo-30s-forsaken"; sys.path.insert(0,str(ROOT/"app"))
import voice_tools as vt
src=(ROOT/"app/mix.py").read_text(encoding="utf8"); assert "mixf = voice + music + fx" in src
ns={"__file__":str(ROOT/"app/mix.py"),"__name__":"demo_mix"}; exec(src.replace("mixf = voice + music + fx","mixf = music + fx"),ns)
tl=json.loads((P/"build/timeline.json").read_text(encoding="utf8")); f=tl["fps"]; N=int(tl["durationInFrames"]/f*vt.SR)
v=np.zeros(N,np.float32); rng=np.random.default_rng(1); W=[]
for s in tl["scenes"]:
    for w in s["words"]:
        t,a,b=(w["w"],w["from"],w["to"]) if isinstance(w,dict) and "w" in w else (list(w.values()) if isinstance(w,dict) else w)[:3]
        W.append((t,(s["from"]+a)/f,(s["from"]+b)/f))
for _,a,b in W: i,j=int(a*vt.SR),min(N,int(b*vt.SR)); v[i:j]=rng.normal(0,.1,max(0,j-i))
(P/"voice").mkdir(exist_ok=True); vt.write_wav(P/"voice/voice.wav",v)
st=json.loads((ROOT/"app_settings.json").read_text(encoding="utf8")); st.update(music_under_db=12,duck_db=3,mix_lufs=-18)
print(ns["run"](P,st)); (P/"voice/voice.wav").unlink()
# narration as subtitles, one sentence at a time
def T(x): return f"0:00:{x:05.2f}"
out=[];cur=[]
for w in W:
    cur.append(w)
    if w[0][-1] in ".?!" : out.append(cur);cur=[]
if cur: out.append(cur)
print(len(out),W[:3])
h="[Script Info]\nPlayResX: 1920\nPlayResY: 1080\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\nStyle: S,Arial,38,&H00FFFFFF,&H90000000,&H90000000,1,3,8,0,2,60,60,18\n[Events]\nFormat: Layer,Start,End,Style,Text\n"
for k,c in enumerate(out):
    end=min(c[-1][2]+.5,out[k+1][0][1]-.03 if k+1<len(out) else c[-1][2]+1.2); h+=f"Dialogue: 0,{T(c[0][1])},{T(end)},S,{' '.join(x[0] for x in c)}\n"
(P/"build/words.ass").write_text(h,encoding="utf8")
