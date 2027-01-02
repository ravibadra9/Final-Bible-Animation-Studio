"""Word times for every script line + the master voice with held silences -> build/words.json, build/voice.wav"""
import json,re,difflib,subprocess,numpy as np,wave
from pathlib import Path
from faster_whisper import WhisperModel
H=Path(__file__).parent; acts=json.loads((H/"build/lines.json").read_text(encoding="utf8")); SR=48000; SLOW=1.1; GAP=.34; M=WhisperModel("base.en",device="cpu",compute_type="int8",cpu_threads=2,num_workers=3)
nz=lambda w:re.sub(r"[^a-z0-9]","",w.lower()); HOLD=json.loads((H/"holds.json").read_text()) if (H/"holds.json").exists() else {}; HOLD={int(k):v for k,v in HOLD.items()}
def pcm(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",str(f),"-af",f"highpass=f=60,atempo={SLOW}","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
from concurrent.futures import ThreadPoolExecutor
import pickle, hashlib
CP=H/"build/heard.pkl"; CACHE=pickle.loads(CP.read_bytes()) if CP.exists() else {}; KEY=lambda k: hashlib.md5((H/f"voice/act{k+1}.wav").read_bytes()).hexdigest()  # what was heard before is not listened to again (6 minutes for a 20-minute film)
def hear(k): return CACHE.get(KEY(k)) or list(M.transcribe(str(H/f"voice/act{k+1}.wav"),word_timestamps=True,beam_size=5)[0])
with ThreadPoolExecutor(3) as X: HEARD=list(X.map(hear,range(len(acts))))
def gap(k,s):  # longest run of script words the listener did not hear
    P=[nz(w) for l in acts[k]["lines"] for w in l["text"].replace("—"," ").split() if nz(w)]; Q=[nz(w.word) for g in s for w in g.words]; m=set()
    for b in difflib.SequenceMatcher(None,P,Q,autojunk=False).get_matching_blocks(): m|=set(range(b.a,b.a+b.size))
    r=c=0
    for i in range(len(P)): c=0 if i in m else c+1; r=max(r,c)
    return r
OLDH={KEY(k) for k in range(len(acts)) if KEY(k) in CACHE}
for k in range(len(acts)):  # a skipped passage: listen again in other ways and keep the best
    if KEY(k) in OLDH: continue
    for o in (dict(condition_on_previous_text=False),dict(vad_filter=True),dict(chunk_length=12,condition_on_previous_text=False)):
        if gap(k,HEARD[k])<4: break
        s=list(M.transcribe(str(H/f"voice/act{k+1}.wav"),word_timestamps=True,beam_size=5,**o)[0])
        if gap(k,s)<gap(k,HEARD[k]): HEARD[k]=s
    print("act",k+1,"longest unheard run",gap(k,HEARD[k]))
    if gap(k,HEARD[k])>=4: print("  !!! WORDS MAY BE MISSING IN THE VOICE of act",k+1,": listen again, then scripts/voice_patch.py")
CP.write_bytes(pickle.dumps({KEY(k): HEARD[k] for k in range(len(acts))}))
out=[];lines=[];T=0.0;n=0;bad=[]
def add(x): 
    global T; out.append(x); T+=len(x)/SR
add(np.zeros(int(.12*SR),np.float32))
for k,a in enumerate(acts):
    x=pcm(H/f"voice/act{k+1}.wav"); s=HEARD[k]; W=[(nz(w.word),w.start,w.end) for g in s for w in g.words if nz(w.word)]
    P=[(i,j,w) for i,l in enumerate(a["lines"]) for j,w in enumerate(l["text"].replace("—"," ").split()) if nz(w)]
    sm=difflib.SequenceMatcher(None,[nz(p[2]) for p in P],[w[0] for w in W],autojunk=False); t=[None]*len(P)
    for b in sm.get_matching_blocks():
        for q in range(b.size): t[b.a+q]=tuple(v/SLOW for v in W[b.b+q][1:])
    hit=sum(v is not None for v in t)/len(t); bad.append(round(hit,3))
    for i in range(len(t)):  # fill words the listener misheard from their neighbours
        if t[i] is None:
            p=next((t[q][1] for q in range(i-1,-1,-1) if t[q]),0); r=next((q for q in range(i,len(t)) if t[q]),None); e=t[r][0] if r is not None else len(x)/SR-.1; c=(r if r is not None else len(t))-i; t[i]=(p,p+(e-p)/max(1,c))
    L=[[] for _ in a["lines"]]
    for (i,j,w),v in zip(P,t): L[i].append([w,v[0],v[1]])
    cur=0
    for i,l in enumerate(L):
        end=(l[-1][2]+L[i+1][0][1])/2 if i+1<len(L) else min(len(x)/SR,l[-1][2]+.35)
        end=max(end,l[-1][2]+.02); base=T-cur
        lines.append(dict(n=n,act=k+1,text=a["lines"][i]["text"],ref=a["lines"][i]["ref"],s=round(l[0][1]+base,3),e=round(l[-1][2]+base,3),words=[[w,round(p+base,3),round(q+base,3)] for w,p,q in l]))
        add(x[int(cur*SR):int(end*SR)]); cur=end
        natural=(L[i+1][0][1]-l[-1][2]) if i+1<len(L) else 0
        h=HOLD.get(n,.9 if a["lines"][i]["pause"] else .7 if i+1==len(L) else max(0,GAP-natural))
        if h: add(np.zeros(int(h*SR),np.float32))
        n+=1
add(np.zeros(int((.75 if re.search(r"(?im)^\W*format:\s*9:16",(H/"script.md").read_text(encoding="utf8")) else 3.2)*SR),np.float32)); y=np.concatenate(out); y/=max(1e-6,np.abs(y).max())/.89
w=wave.open(str(H/"build/voice.wav"),"wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype(np.int16).tobytes()); w.close()
(H/"build/words.json").write_text(json.dumps(dict(total=round(T,3),lines=lines),ensure_ascii=False),encoding="utf8"); print("total",round(T/60,2),"min, matched",bad)
g=[round(lines[i+1]["s"]-lines[i]["e"],2) for i in range(len(lines)-1)]; print("gaps median",np.median(g),"max",max(g),"min",min(g)); print([ (l["n"],round(l["s"],1)) for l in lines if l["n"] in (22,36,56,80,107,121,148,178,192)])
