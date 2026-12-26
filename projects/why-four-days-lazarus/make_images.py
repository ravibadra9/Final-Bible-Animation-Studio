"""Makes our people and backgrounds in the matched flat style with ElevenChime (0 credits, daily image limit).
usage: python make_images.py [id ...]   Skips finished images; an image already ordered is picked up again, never ordered twice."""
import sys, time, threading, concurrent.futures as cf
from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(R/"app")); import elevenchime as e
O=Path(__file__).parent/"new"; O.mkdir(exist_ok=True); a=e.ElevenChime()
C="Flat 2D cartoon cut-out character for an explainer video. Pure white fill on skin, hair and clothes, ONE flat pale pinkish-grey shadow tone (#CBBCBE), very thick bold black outer outline, few and simple inner lines, no hatching, no texture, no gradients, no other colour. Normal adult proportions, simple calm face with small closed-line eyes. Everything fully visible, centred, on a perfectly flat solid pure green background (#00FF00). No shadow on the ground, no text."
V="Flat 2D cartoon cut-out character for an explainer video. A tall sinister hooded figure in a long ragged hooded robe with a pointed collar, face hidden in black shadow with two small glowing slanted white eyes, thin clawed hands. Flat deep crimson red fill (#A8101A) with ONE darker red shadow tone, very thick bold black outer outline, few simple inner lines, no texture, no gradients, no horns, no wings, no tail. Whole figure visible, centred, on a perfectly flat solid pure green background (#00FF00). No shadow on the ground, no text."
OB="Flat 2D cartoon object cut-out for an explainer video, very thick bold black outer outline, few simple inner lines, flat colours, one flat shadow tone, no texture, no gradients. ONLY the object described, absolutely no person, no body, no face, no eyes, no smile. Centred, on a perfectly flat solid pure green background (#00FF00). No shadow on the ground, no text."
B="Flat vector cartoon background for an explainer video, big simple clean shapes, soft flat colours with gentle light, NO black outlines, slightly simplified details, wide empty ground in the lower third for characters, calm area at the top for a title. No people, no animals, no text, no letters. Wide 16:9."
from newp import P,WIDE
lock=threading.Lock(); last=[0.0]
def one(k):
    f,j=O/f"{k}.png",O/f"{k}.job"
    if f.exists(): return f"{k} have"
    s=P[k]+(OB if k.startswith("pr-") and "foe" not in k else B if k.startswith("bg-") else V if k.startswith(("ch-foe","pr-foe")) else C)
    try:
        if not j.exists():
            with lock:
                w=7-(time.time()-last[0]); time.sleep(max(0,w)); last[0]=time.time()
            for n in range(8):  # HTTP 429 = refused, nothing ordered: wait and ask again
                try:
                    j.write_text(a.submit_image(s,model="seedream-4-5",ratio="16:9" if k.startswith(WIDE) else "3:4")); break
                except e.ECError as x:
                    if "429" not in str(x) or n==7: raise
                    time.sleep(35)
        u,left=a.wait_image(j.read_text(),poll=9,max_wait=500); t=f.with_suffix(".part"); a.download(u[0],t); t.replace(f); j.unlink(); return f"{k} ok {left}"
    except Exception as x:
        if "could not be made" in str(x): j.unlink(missing_ok=True)
        return f"{k} ERR {x}"
with cf.ThreadPoolExecutor(5) as x:
    for r in cf.as_completed([x.submit(one,k) for k in (sys.argv[1:] or P)]): print(r.result(),flush=True)
print("DONE")
