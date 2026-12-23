import json,subprocess,wave,numpy as np
SR=48000
def pcm(f,af="anull"): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-af",af,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
W=json.load(open("../jonah-demo/build/words.json",encoding="utf8"))["lines"]; v=pcm("../jonah-demo/build/voice.wav"); g=np.zeros(int(.35*SR),np.float32); P=[]
for n,first in ((3,None),(4,None),(9,None),(10,"But"),(14,None),(20,None)):
    w=W[n]["words"]; a=next(x[1] for x in w if x[0]==first) if first else W[n]["s"]; P+= [v[int((a-.06)*SR):int((W[n]["e"]+.12)*SR)],g]
old=np.concatenate(P); new=pcm("jonathon_v4.wav","atempo=1.1")
def lev(x): m=np.abs(x)>.02; return x*(.11/np.sqrt((x[m]**2).mean()))
def pitch(x):
    x=x[::4]; sr=SR//4; o=[]
    for i in range(0,len(x)-1024,480):
        f=x[i:i+1024]; 
        if np.sqrt((f**2).mean())<.03: continue
        f=f-f.mean(); c=np.correlate(f,f,"full")[1023:]; lo,hi=sr//260,sr//65; k=lo+int(np.argmax(c[lo:hi])); 
        if c[k]>.45*c[0]: o.append(sr/k)
    return np.array(o)
def lufs(x): 
    n=int(.4*SR); e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,n//2)]); e=20*np.log10(e[e>.01]); return np.percentile(e,95)-np.percentile(e,10)
old,new=lev(old),lev(new)
for k,x in (("v2",old),("v4",new)): p=pitch(x); st=12*np.log2(p/np.median(p)); print(k,"seconds",round(len(x)/SR,1),"| pitch",round(float(np.median(p))),"Hz | melody (semitones)",round(float(st.std()),2),"| loud-soft range dB",round(float(lufs(x)),1))
def save(x,f): w=wave.open(f,"wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-.98,.98)*32767).astype(np.int16).tobytes()); w.close()
save(old,"1_OLD_v2_speed1.1.wav"); save(new,"2_NEW_v4_emotion_speed1.1.wav")
for f in ("1_OLD_v2_speed1.1","2_NEW_v4_emotion_speed1.1"): subprocess.run(["ffmpeg","-v","error","-y","-i",f+".wav","-b:a","192k",f+".mp3"],check=True)
