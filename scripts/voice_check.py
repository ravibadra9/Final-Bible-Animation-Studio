"""Is the voice the same person in every act? pitch, melody, speed, unread or extra words. usage: voice_check.py projects/<slug>"""
import sys,json,subprocess,numpy as np; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor
P=Path(sys.argv[1]); A=json.loads((P/"build/lines.json").read_text(encoding="utf8")); SR=12000
def one(k):
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",str(P/f"voice/act{k+1}.wav"),"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32); o=[]
    for i in range(0,len(x)-1024,960):
        f=x[i:i+1024]
        if np.sqrt((f**2).mean())<.03: continue
        f=f-f.mean(); F=np.fft.rfft(f,2048); c=np.fft.irfft(np.abs(F)**2); lo,hi=SR//260,SR//65; j=lo+int(np.argmax(c[lo:hi]))
        if c[j]>.45*c[0]: o.append(SR/j)
    p=np.array(o); w=sum(len(l["text"].split()) for l in A[k]["lines"]); return k+1,round(len(x)/SR,1),round(w/(len(x)/SR)*60),round(float(np.median(p))),round(float((12*np.log2(p/np.median(p))).std()),2)
with ThreadPoolExecutor(4) as X: R=list(X.map(one,range(len(A))))
for r in R: print("act %d  %5.1f s  %d words/min  pitch %d Hz  melody %.2f"%r)
m=np.median([r[3] for r in R]); print("different voice?",[r[0] for r in R if abs(12*np.log2(r[3]/m))>2] or "no, all acts within 2 semitones")
