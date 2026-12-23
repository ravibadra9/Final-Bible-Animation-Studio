"""Eleven v4 sometimes SKIPS words. Order only some sentences again and put them into the act.
usage: voice_patch.py projects/<slug> <first line> <last line>   (needs build/words.json or a fresh align). The old act stays as voice/actN_before_patch.wav"""
import sys,json,re,subprocess,shutil,wave,numpy as np; from pathlib import Path
R=Path(__file__).parents[1]; sys.path.insert(0,str(R/"app")); from elevenchime import ElevenChime; from faster_whisper import WhisperModel
P=Path(sys.argv[1]); a,b=int(sys.argv[2]),int(sys.argv[3]); A=json.loads((P/"build/lines.json").read_text(encoding="utf8")); AN=json.loads((P/"analysis.json").read_text(encoding="utf8"))["lines"]
off=0
for k,x in enumerate(A):
    if a<off+len(x["lines"]): break
    off+=len(x["lines"])
assert b<off+len(A[k]["lines"]),"one act at a time"
src=(P/"make_voice.py").read_text(encoding="utf8"); TAG=eval(re.search(r"TAG=(dict\(.*?\)); OFF",src)[1]); t=[];last=None
for q in AN[a:b+1]: g=q.get("say") or (TAG[q["feeling"]] if TAG[q["feeling"]]!=last else ""); last=g or last; t.append((g+" "+q["text"]).strip())
t=" ".join(t); J=P/"voice/jobs.json"; jobs=json.loads(J.read_text()); key=f"patch_{a}_{b}"; f=P/f"voice/{key}.wav"; c=ElevenChime()
if not f.exists():
    if key not in jobs: jobs[key]="SENDING"; J.write_text(json.dumps(jobs)); jobs[key]=c.submit_tts(t,"oyxaSt75JW8l04MCJaSo","eleven_v4",1.0); J.write_text(json.dumps(jobs))
    r=c.wait(jobs[key],poll=5,max_wait=150); c.download(r["output_uri"],f)
nz=lambda w:re.sub(r"[^a-z0-9]","",w.lower()); M=WhisperModel("base.en",device="cpu",compute_type="int8",cpu_threads=4)
def hear(p): return [(nz(w.word),w.start,w.end) for g in M.transcribe(str(p),word_timestamps=True,beam_size=5,condition_on_previous_text=False)[0] for w in g.words]
want=[nz(w) for q in AN[a:b+1] for w in q["text"].split() if nz(w)]; new=hear(f); print("patch says all:",[w for w in want if w not in {x[0] for x in new}] or "yes",len(t),"credits")
SR=44100; pcm=lambda p:np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",str(p),"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
act=P/f"voice/act{k+1}.wav"; keep=P/f"voice/act{k+1}_before_patch.wav"
if not keep.exists(): shutil.copy(act,keep)
H=hear(keep); full=[(i,nz(w)) for i,q in enumerate(AN[off:off+len(A[k]["lines"])],off) for w in q["text"].split() if nz(w)]; import difflib
m={}
for bl in difflib.SequenceMatcher(None,[w for _,w in full],[h[0] for h in H],autojunk=False).get_matching_blocks():
    for z in range(bl.size): m[bl.a+z]=bl.b+z
i0=next(z for z,(i,_) in enumerate(full) if i==a); i1=next((z for z,(i,_) in enumerate(full) if i==b+1),None); p0=H[m[max(z for z in m if z<i0)]][2]; x=pcm(keep); q0=min((H[m[i0]][1] if i0 in m else p0+.4),p0+.6)
tail=x[int((H[m[min(z for z in m if z>=i1)]][1]-.12)*SR):] if i1 is not None else np.zeros(0,np.float32); y=pcm(f); rm=lambda z:np.sqrt((z[np.abs(z)>.02]**2).mean()); y=y[int(max(0,new[0][1]-.1)*SR):int((new[-1][2]+.3)*SR)]*(rm(x)/rm(pcm(f)))
out=np.concatenate([x[:int((p0+q0)/2*SR)],np.zeros(int(.2*SR),np.float32),y,np.zeros(int(.25*SR) if len(tail) else 0,np.float32),tail]); w=wave.open(str(act),"wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out,-.99,.99)*32767).astype(np.int16).tobytes()); w.close(); print("act",k+1,"joined",round(len(x)/SR,1),"->",round(len(out)/SR,1),"s")
