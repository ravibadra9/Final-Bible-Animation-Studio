"""Makes the missing people in our flat style with ElevenChime (0 credits, uses the plan's daily image limit). usage: python make_images.py id [id...]"""
import sys, concurrent.futures as cf
from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(R/"app")); import elevenchime as e
O=Path(__file__).parent/"new"; O.mkdir(exist_ok=True); a=e.ElevenChime()
S="Flat 2D cartoon cut-out character for an explainer video. Pure white fill on skin, hair and clothes, ONE flat pale pinkish-grey shadow tone (#CBBCBE), very thick bold black outer outline, few and simple inner lines, no hatching, no texture, no gradients, no other colour. Simple calm adult face with small closed-line eyes. Whole figure visible, centred, on a perfectly flat solid pure green background (#00FF00). No shadow on the ground, no text."
P={"ch-mary-baby-01":"Mary, a young woman of first-century Judea in a long simple robe and head veil, standing, holding her newborn baby wrapped in cloth in both arms and looking down at him, body turned three-quarters right. ",
 "ch-joseph-staff-01":"Joseph, a man of first-century Judea about thirty, short beard, head cloth, long simple robe with a belt, one hand on a wooden walking staff, the other hand open in protection, body turned three-quarters left. "}
def one(k):
    try:
        t=a.submit_image(P[k]+S,model="seedream-4-5",ratio="3:4"); (O/f"{k}.job").write_text(t); u,left=a.wait_image(t,max_wait=420); a.download(u[0],O/f"{k}.png"); (O/f"{k}.job").unlink(); return f"{k} ok, images left today: {left}"
    except Exception as x: return f"{k} ERR {x}"
with cf.ThreadPoolExecutor(2) as x: print(*x.map(one,sys.argv[1:] or P),sep="\n")
