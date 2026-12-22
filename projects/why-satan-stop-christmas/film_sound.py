"""David + music per mood + sounds -> build/public/film_mix.wav (free). Music sinks under the voice; three real silences."""
import json, subprocess, wave, numpy as np
from pathlib import Path
H=Path(__file__).parent; L=H.parents[1]/"library"; SR=48000; C={}
def pcm(f):
    f=str(f)
    if f not in C: C[f]=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
    return C[f]
v=pcm(H/"build/voice.wav"); N=len(v); W=json.loads((H/"build/words.json").read_text(encoding="utf8"))["lines"]; F=json.loads((H/"build/film_sfx.json").read_text()); acts=json.loads((H/"build/lines.json").read_text(encoding="utf8"))
act=[np.abs(v).max(1)>.03][0]; vr=np.sqrt((v[act]**2).mean())
# music: every MOOD in the script starts a new bed
moods=[];n=0
for a in acts:
    for l in a["lines"]:
        if l["mood"]: moods.append([W[n]["s"]-.4,l["mood"]])
        n+=1
# extra turns the story needs
moods+= [[W[80]["s"]-.4,"mystery"],[W[101]["s"]-.2,"hopeful"],[W[117]["s"]-.2,"somber"],[W[137]["s"]-.2,"somber"],[W[143]["s"]-.2,"epic"],[W[146]["s"]-.2,"mystery"],[W[162]["s"]-.1,"tension"],[W[177]["s"]-.3,"epic"],[W[188]["s"]-.2,"tension"],[W[190]["s"]-.4,"hopeful"]]
moods.sort(); moods[0][0]=0; M=np.zeros((N,2),np.float32); use={}
SIL=[(W[8]["e"]+.1,W[9]["s"]),(W[93]["e"]-.1,W[94]["s"]+.6),(W[161]["e"]-.6,W[162]["s"]-.05)]
for i,(t,m) in enumerate(moods):
    e=moods[i+1][0] if i+1<len(moods) else N/SR; k=use.get(m,0); use[m]=k+1; f=sorted((L/"music").glob(f"{m}-*.mp3")); x=pcm(f[k%len(f)]); a,b=int(t*SR),min(N,int((e+.9)*SR)); n=b-a
    y=np.concatenate([x]*(n//len(x)+1))[:n].copy(); y/=np.sqrt((y**2).mean())+1e-9; r=np.ones(n,np.float32); q=min(int(.9*SR),n//2); r[:q]=np.linspace(0,1,q); r[-q:]=np.linspace(1,0,q); M[a:b]+=y*r[:,None]
def env(x,s):
    k=int(s*SR); c=np.cumsum(np.insert(x,0,0)); o=(c[k:]-c[:-k])/k; return np.concatenate([np.full(k//2,o[0]),o,np.full(len(x)-len(o)-k//2,o[-1])])
talk=np.clip(env(act.astype(np.float32),.35)*2.2,0,1); g=vr*10**((-17-5*talk)/20)
for a,b in SIL: a,b=int(a*SR),int(b*SR); g[a:b]*=.02
M*=env(g,.12)[:,None]
X=np.zeros((N,2),np.float32); LV={"whoosh_soft":-9,"whip":-9,"curtain_whoosh":-9,"swoosh_up":-9,"paper_snap":-8,"page_turn":-8,"click":-9,"pop":-8,"tick":-10,"ding":-10,"sparkle":-12,"magic":-11,"stamp":-6,"hit":-6,"boom_low":-3,"thud":-5,"thunder":-7,"riser":-13,"choir_swell":-13,"heartbeat":-5,"crowd_shout":-12,"wind_gust":-13,"typing":-13,"door_creak":-8,"glass":-9,"coin":-9,"boing":-10,"stone_roll":-7,"hammer_clang":-4,"flame_whoosh":-9,"rock_strike":-6,"sword_ring":-10}
last={};booms=0;cnt=0; var={}
for q in sorted(F["sfx"],key=lambda q:q[1]):
    n,t=q[0],q[1]; auto=len(q)>2
    if n=="hit" and t-last.get("hit",-9)<6: n="stamp"
    if n=="boom_low":
        if t-last.get(n,-99)<14: n="thud"
    if t-last.get(n,-9)<.1: continue
    last[n]=t; vs=[L/"sfx"/f"{n}.mp3"]+sorted((L/"sfx/variants").glob(f"{n}_v*.wav")); k=var.get(n,0); var[n]=k+1; x=pcm(vs[k%len(vs)]); s=np.abs(x).max(1); on=np.argmax(s>.05*s.max()); x=x[on:on+int(3.2*SR)]
    p=np.sqrt((x[:int(.4*SR)]**2).mean())+1e-9; a=max(0,int(t*SR)); b=min(N,a+len(x)); y=x[:b-a]*(vr/p)*10**((LV.get(n,-8)-(4 if auto else 0))/20); f=min(len(y),int(.25*SR)); y=y.copy(); y[-f:]*=np.linspace(1,0,f)[:,None]; X[a:b]+=np.clip(y,-.9,.9); cnt+=1
mix=v+M+X; mix/=max(1,np.abs(mix).max()/.98); raw=H/"build/raw.wav"
w=wave.open(str(raw),"wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32000).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg","-v","error","-y","-i",str(raw),"-af","acompressor=threshold=-16dB:ratio=2.2:attack=8:release=160,loudnorm=I=-14:TP=-1.5:LRA=9","-ar","48000",str(H/"build/public/film_mix.wav")],check=True); raw.unlink()
print("sounds",cnt,"music parts",len(moods),"voice/music dB",round(20*np.log10(vr/np.sqrt((M[act]**2).mean())),1),{k:v for k,v in sorted(var.items(),key=lambda z:-z[1])[:8]})
