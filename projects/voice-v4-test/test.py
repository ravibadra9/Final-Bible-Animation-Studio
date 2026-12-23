"""Small test: Jonathon with Eleven v4 and emotion tags. The job number is kept: never ordered twice."""
import sys; from pathlib import Path; H=Path(__file__).parent; sys.path.insert(0,str(H.parents[1]/"app")); from elevenchime import ElevenChime
T='[serious] Everybody says that he was afraid. [whispers] But the Bible gives another reason. And it\'s an ugly one. [excited] He went. He preached. And the whole city turned back to God! [angry] But Jonah was furious. [sad] He was afraid that God would forgive them. [warm] So, who is your Nineveh?'
a=ElevenChime(); j=H/"v4.job"; f=H/"jonathon_v4.wav"
if not f.exists():
    if not j.exists(): j.write_text("SENDING"); j.write_text(str(a.submit_tts(T,"oyxaSt75JW8l04MCJaSo","eleven_v4",1.0)))
    r=a.wait(j.read_text(),poll=5,max_wait=140); print({k:str(v)[:120] for k,v in r.items() if k not in("output_uri",)}); a.download(r["output_uri"],f)
print("ok",len(T),f.stat().st_size)
from faster_whisper import WhisperModel
s=list(WhisperModel("base.en",device="cpu",compute_type="int8").transcribe(str(f))[0]); print("HEARD:"," ".join(x.text.strip() for x in s))
