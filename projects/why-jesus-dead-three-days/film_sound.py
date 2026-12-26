"""Voice + ONE calm music flow + sounds -> build/public/film_mix.wav (free). See the locked music rule below."""
import json, subprocess, wave, numpy as np
from pathlib import Path
H=Path(__file__).parent; L=H.parents[1]/"library"; SR=48000; C={}
def pcm(f):
    f=str(f)
    if f not in C: C[f]=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
    return C[f]
v=pcm(H/"build/voice.wav"); N=len(v); W=json.loads((H/"build/words.json").read_text(encoding="utf8"))["lines"]; F=json.loads((H/"build/film_sfx.json").read_text()); acts=json.loads((H/"build/lines.json").read_text(encoding="utf8"))
act=[np.abs(v).max(1)>.03][0]; vr=np.sqrt((v[act]**2).mean())
# ===== MUSIC, LOCKED BY THE OWNER 2026-12-23: one calm flow. Few parts, minutes long, related soft tracks, slow blends, gentle ducking. =====
SET=json.loads((H/"sound.json").read_text()); BED=[(max(0.0,W[l]["s"]-2) if l else 0.0,t) for l,t in SET["beds"]]; XF=10.0; UNDER=-22.5; DUCK=3.5
STARTS=[b[0] for b in BED]+[N/SR]; assert len(BED)<=4 and all(b-a>=20 for a,b in zip(STARTS,STARTS[1:])), "music rule: at most 4 parts, each at least 1 minute"
def ride(x,sec=8):  # slow level ride: the track itself never swells or drops
    e=(x.astype(np.float64)**2).mean(1); k=int(sec*SR); c=np.cumsum(np.insert(e,0,0)); o=np.sqrt(np.maximum(0,c[k:]-c[:-k])/k); o=np.concatenate([np.full(k//2,o[0]),o,np.full(len(e)-len(o)-k//2,o[-1])]); return x/np.maximum(o,o.max()*.12)[:,None]
def fade(n,up): r=np.sin(np.linspace(0,np.pi/2,n)); return (r if up else r[::-1]).astype(np.float32)[:,None]
def join(names,need):  # tracks of one family, blended into each other until the part is long enough
    y=None;k=0;q=int(XF*SR)
    while y is None or len(y)<need:
        x=ride(pcm(L/"music"/f"{names[k%len(names)]}.mp3")).astype(np.float32); k+=1
        if y is None: y=x
        else: z=y[-q:]*fade(q,0)+x[:q]*fade(q,1); y=np.concatenate([y[:-q],z,x[q:]])
    return y[:need].copy(),k
M=np.zeros((N,2),np.float32); q=int(XF*SR); parts=[]
for i,(t,names) in enumerate(BED):
    a=int(t*SR); b=min(N,int(STARTS[i+1]*SR)+(q if i+1<len(BED) else 0)); y,k=join(names,b-a); parts.append((round(t),round(b/SR),names[0].split("-")[0],k))
    if i: y[:q]*=fade(q,1)
    else: y[:int(1.5*SR)]*=fade(int(1.5*SR),1)
    e=q if i+1<len(BED) else int(4*SR); y[-e:]*=fade(e,0); M[a:b]+=y
def env(x,s):
    k=int(s*SR); c=np.cumsum(np.insert(x.astype(np.float64),0,0)); o=(c[k:]-c[:-k])/k; return np.concatenate([np.full(k//2,o[0]),o,np.full(len(x)-len(o)-k//2,o[-1])])
talk=np.clip(env(act.astype(np.float32),1.6)*1.6,0,1); d=UNDER+DUCK-DUCK*talk
a=b=0
for l in SET.get("quiet",[]): a,b=int((W[l]["e"]+.2)*SR),int((W[l+1]["s"]-.05)*SR); d[a:b]-=9  # soft dips in the held silences
M*=(vr*10**(env(d,3.0)/20)).astype(np.float32)[:,None]
X=np.zeros((N,2),np.float32); LV={"why_note1":-5,"why_note2":-5,"why_note3":-5,"why_note4":-4,"why_chord":-5,"why_break":-4,"why_shadow":-8,"whoosh_soft":-9,"whip":-9,"curtain_whoosh":-9,"swoosh_up":-9,"paper_snap":-8,"page_turn":-8,"click":-9,"pop":-8,"tick":-10,"ding":-10,"sparkle":-12,"magic":-11,"stamp":-6,"hit":-6,"boom_low":-3,"thud":-5,"thunder":-7,"riser":-13,"choir_swell":-13,"heartbeat":-5,"crowd_shout":-12,"wind_gust":-13,"typing":-13,"door_creak":-8,"glass":-9,"coin":-9,"boing":-10,"stone_roll":-7,"hammer_clang":-4,"flame_whoosh":-9,"rock_strike":-6,"sword_ring":-10}
last={};booms=0;cnt=0; var={}
for q in sorted(F["sfx"],key=lambda q:q[1]):
    n,t=q[0],q[1]; auto=len(q)>2
    if n=="hit" and t-last.get("hit",-9)<6: n="stamp"
    if n=="boom_low":
        if t-last.get(n,-99)<14: n="thud"
    if t-last.get(n,-9)<.1: continue
    last[n]=t; vs=[L/"sfx"/f"{n}.mp3"]+sorted((L/"sfx/variants").glob(f"{n}_v*.wav")); k=var.get(n,0); var[n]=k+1; x=pcm(vs[k%len(vs)]); s=np.abs(x).max(1); on=np.argmax(s>.05*s.max()); x=x[on:on+int(3.2*SR)]
    p=np.sqrt((x[:int(.4*SR)]**2).mean())+1e-9; a=max(0,int(t*SR)); b=min(N,a+len(x)); y=x[:b-a]*(vr/p)*10**((LV.get(n,-8)-(4 if auto else 0))/20); f=min(len(y),int(.25*SR)); y=y.copy(); y[-f:]*=np.linspace(1,0,f)[:,None]; X[a:b]+=np.clip(y,-.9,.9); cnt+=1
# SFX DUCKING (owner 2026-12-23): sounds are full in the gaps and 6 dB lower under his words; quick down, soft up
SDUCK=6.0; on=(env(act.astype(np.float32),.10)>.25).astype(np.float32); hop=480; g=on[::hop]; r=np.zeros(len(g),np.float32); v0=0.0
for i in range(len(g)):
    t=g[min(len(g)-1,i+6)]; v0+= (t-v0)*(.35 if t>v0 else .035); r[i]=v0
X*=(10**(-SDUCK*np.interp(np.arange(N),np.arange(len(r))*hop,r)/20)).astype(np.float32)[:,None]
print("sounds under the voice:",round(20*np.log10(vr/np.sqrt((X[act]**2).mean()+1e-12)),1),"dB below it; in the gaps:",round(20*np.log10(vr/np.sqrt((X[~act]**2).mean()+1e-12)),1),"dB below it")
# voice + sounds are made even first; the music is added after that, so nothing pumps it
def wav(x,p):
    w=wave.open(str(p),"wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32000).astype(np.int16).tobytes()); w.close()
raw=H/"build/raw.wav"; f=v+X; pk=max(1,np.abs(f).max()/.98); wav(f/pk,raw)
f=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",str(raw),"-af","acompressor=threshold=-16dB:ratio=2.2:attack=8:release=160","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)[:N]
k=np.sqrt((f[act[:len(f)]]**2).mean())/vr; mix=f+M[:len(f)]*k; wav(mix/max(1,np.abs(mix).max()/.98),raw)
import re
I=float(re.findall(r"I:\s+(-?[\d.]+) LUFS",subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",str(raw),"-af","ebur128=framelog=quiet","-f","null","-"],capture_output=True,text=True).stderr)[-1])
subprocess.run(["ffmpeg","-v","error","-y","-i",str(raw),"-af",f"volume={-14-I:.2f}dB,alimiter=limit=0.8:attack=4:release=80:level=0","-ar","48000",str(H/"build/public/film_mix.wav")],check=True); raw.unlink()
m=(M[:N//SR*SR]**2).mean(1).reshape(-1,SR); lv=10*np.log10(m.mean(1)/vr**2+1e-9); z=np.convolve(lv,np.ones(4)/4,"valid"); np.save(H/"build/music_level.npy",lv)
ck=int((a/SR)); far=[i for i in range(4,len(z)-8) if abs(i-ck)>6]
print("sounds",cnt,"music parts",parts,"voice/music dB",round(20*np.log10(vr/np.sqrt((M[act]**2).mean())),1),"biggest music change in 4 s:",round(max(abs(z[i+4]-z[i]) for i in far),1),"dB")
