"""Does the voice say EVERY word of the script? (Eleven v4 can skip words.) usage: voice_words.py projects/<slug> [act numbers]"""
import sys,json,re,difflib; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor; from faster_whisper import WhisperModel
P=Path(sys.argv[1]); A=json.loads((P/"build/lines.json").read_text(encoding="utf8")); K=[int(x)-1 for x in sys.argv[2:]] or range(len(A)); nz=lambda w:re.sub(r"[^a-z0-9]","",w.lower()); M=WhisperModel("small.en",device="cpu",compute_type="int8",cpu_threads=3,num_workers=3)
NUM=set("one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty hundred thousand first second third fourth fifth sixth seventeenth twentythird twentyfifth fiftynine fiftyfour fortyseven twentytwo and".split())
def one(k):
    Q=[(nz(w.word),w.start) for g in M.transcribe(str(P/f"voice/act{k+1}.wav"),word_timestamps=True,beam_size=3,condition_on_previous_text=False)[0] for w in g.words if nz(w.word)]; S=[nz(w) for l in A[k]["lines"] for w in l["text"].split() if nz(w)]; o=[]
    for t,a,b,c,d in difflib.SequenceMatcher(None,S,[q[0] for q in Q],autojunk=False).get_opcodes():
        if t=="equal": continue
        s,h=S[a:b],[q[0] for q in Q[c:d]]
        if all(w in NUM or w.isdigit() for w in s) and (h or len(s)<2): continue
        if "".join(s)==("".join(h)): continue
        o.append(f"act {k+1} {t:8} SCRIPT [{' '.join(s)}] HEARD [{' '.join(h)}] at {Q[min(c,len(Q)-1)][1]:.1f}s"+("   <<<<< MISSING?" if len(s)-len(h)>=2 else ""))
    return o
with ThreadPoolExecutor(3) as X:
    for r in X.map(one,K): print("\n".join(r)) if r else None
print("WORD CHECK DONE")
