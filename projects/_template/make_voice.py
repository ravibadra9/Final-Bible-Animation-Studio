"""Jonathon's voice (owner's choice 2026-12-23), one job per act. Job numbers are kept in voice/jobs.json: an act is never ordered twice."""
import json, re, sys, concurrent.futures as cf, threading, subprocess
from pathlib import Path
if "--show" not in sys.argv and subprocess.run([sys.executable,"-X","utf8",str(Path(__file__).resolve().parents[2]/"scripts/edit_checklist.py"),str(Path(__file__).resolve().parent),"--check"]).returncode: sys.exit("STOP: first the editor's checklist, then the voice (locked, owner 2026-12-24)")
H=Path(__file__).parent; sys.path.insert(0,str(H.parents[1]/"app")); import elevenchime as e
V=H/"voice"; V.mkdir(exist_ok=True); J=V/"jobs.json"; jobs=json.loads(J.read_text()) if J.exists() else {}; lock=threading.Lock()
src=(H/"script.md").read_text(encoding="utf8"); body="==="+src.split("===",1)[1]; acts=[]
for a in re.split(r"(?m)^=== ",body)[1:]:
    h,t=a.split("\n",1); L=[]
    for l in t.splitlines():
        p="[[PAUSE]]" in l; m=re.search(r"\[\[MOOD: (\w+)",l); q=re.search(r"\[\[PILL: (.*?)\]\]",l); x=re.sub(r"\s*\[\[.*?\]\]\s*"," ",l).strip()
        if x: L.append(dict(text=x,pause=p,mood=m and m[1],ref=q and q[1]))
    acts.append(dict(title=h.strip("= "),lines=L))
(H/"build").mkdir(exist_ok=True); (H/"build/lines.json").write_text(json.dumps(acts,ensure_ascii=False,indent=1),encoding="utf8")
# Neighbour feelings share one tag, so the voice moves in waves and does not jump in every sentence.
# EMOTION (owner, 2026-12-23): the feeling decided in analysis.json is spoken. A tag only where the feeling changes; field "say" = a special tag like [whispers]
AN=json.loads((H/"analysis.json").read_text(encoding="utf8"))["lines"]; TAG=dict(calm="[calm]",serious="[calm]",curious="[calm]",wonder="[in awe]",awe="[in awe]",tense="[tense]",fear="[tense]",sad="[sad]",shame="[sad]",angry="[angry]",hope="[warmly]",warm="[warmly]",joy="[joyful]",funny="[playful]",shock="[shocked]"); OFF=[sum(len(x["lines"]) for x in acts[:k]) for k in range(len(acts))]
def spoken(n):
    o=[]; last=None
    for i,l in enumerate(acts[n]["lines"]):
        q=AN[OFF[n]+i]; assert q["text"]==l["text"],(q["text"],l["text"]); g=q.get("say") or (TAG[q["feeling"]] if TAG[q["feeling"]]!=last else ""); last=g or last; o.append((g+" "+l["text"]).strip())
    return " ".join(o)
if "--show" in sys.argv: print(sum(len(spoken(n)) for n in range(len(acts))),"credits"); print(spoken(0)[:900]); sys.exit()
a=e.ElevenChime()
def one(n):
    k=f"act{n+1}"; f=V/f"{k}.wav"
    if f.exists(): return k+" have"
    t=spoken(n)
    with lock:
        if k not in jobs: jobs[k]="SENDING"; J.write_text(json.dumps(jobs)); jobs[k]=a.submit_tts(t,"oyxaSt75JW8l04MCJaSo","eleven_v4",1.0); J.write_text(json.dumps(jobs))
    if jobs[k]=="SENDING": return k+" UNSURE: look at the history on their website"
    r=a.wait(jobs[k],poll=8,max_wait=1500); p=f.with_suffix(".part"); a.download(r["output_uri"],p); p.replace(f); return f"{k} ok {len(t)}"
with cf.ThreadPoolExecutor(3) as x:
    for r in cf.as_completed([x.submit(one,n) for n in range(len(acts))]):
        try: print(r.result(),flush=True)
        except Exception as ex: print("ERR",ex,flush=True)
print("DONE")
