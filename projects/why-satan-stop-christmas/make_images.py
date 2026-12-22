"""Makes our people and backgrounds in the matched flat style with ElevenChime (0 credits, daily image limit).
usage: python make_images.py [id ...]   Skips finished images; an image already ordered is picked up again, never ordered twice."""
import sys, time, threading, concurrent.futures as cf
from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(R/"app")); import elevenchime as e
O=Path(__file__).parent/"new"; O.mkdir(exist_ok=True); a=e.ElevenChime()
C="Flat 2D cartoon cut-out character for an explainer video. Pure white fill on skin, hair and clothes, ONE flat pale pinkish-grey shadow tone (#CBBCBE), very thick bold black outer outline, few and simple inner lines, no hatching, no texture, no gradients, no other colour. Normal adult proportions, simple calm face with small closed-line eyes. Everything fully visible, centred, on a perfectly flat solid pure green background (#00FF00). No shadow on the ground, no text."
V="Flat 2D cartoon cut-out character for an explainer video. A tall sinister hooded figure in a long ragged hooded robe with a pointed collar, face hidden in black shadow with two small glowing slanted white eyes, thin clawed hands. Flat deep crimson red fill (#A8101A) with ONE darker red shadow tone, very thick bold black outer outline, few simple inner lines, no texture, no gradients, no horns, no wings, no tail. Whole figure visible, centred, on a perfectly flat solid pure green background (#00FF00). No shadow on the ground, no text."
B="Flat vector cartoon background for an explainer video, big simple clean shapes, soft flat colours with gentle light, NO black outlines, slightly simplified details, wide empty ground in the lower third for characters, calm area at the top for a title. No people, no animals, no text, no letters. Wide 16:9."
P={
"ch-mary-baby-01":"Mary, a young woman of first-century Judea in a long simple robe and head veil, standing, holding her newborn baby wrapped in cloth in both arms and looking down at him, body turned three-quarters right. ",
"ch-joseph-staff-01":"Joseph, a man of first-century Judea about thirty, short beard, head cloth, long simple robe with a belt, one hand on a wooden walking staff, the other hand open in protection, body turned three-quarters left. ",
"ch-mary-sit-01":"Mary, a young woman of first-century Judea in a long simple robe and head veil, sitting on the ground with folded legs, hands together, looking down gently to the right. ",
"ch-joseph-sleep-01":"Joseph, a man of first-century Judea about thirty, short beard, head cloth, long simple robe with a belt, asleep, lying on his side on a simple mat, head resting on his arm. ",
"ch-family-donkey-01":"Side view, everything moving to the right: on the far right a bearded man in a head cloth and long robe walks in front, holding a rope that goes back to the donkey behind him; the donkey walks after him and carries a young woman in a head veil who holds a small wrapped baby. ",
"pr-baby-trough-01":"A simple old wooden feeding trough standing on two crossed-leg supports, seen from the side, filled with yellow straw that hangs over the edge, and on the straw a small newborn baby lying on his back, wrapped tightly in white cloth like a little bundle, round head on the left with closed eyes and a peaceful face. The wood is flat warm brown, the straw flat yellow, only the baby is white. ",
"ch-shepherds-01":"Three shepherds of ancient Judea with staffs and head cloths, standing close together, looking up with raised hands in wonder, one small sheep beside them. ",
"ch-wise-men-01":"Three wise men from the East in rich long robes and different tall hats, standing in a row, each holding a gift box or jar, facing three-quarters right. ",
"ch-gabriel-01":"A calm strong angel with a clear friendly face and short curly hair, long robe with a belt, two large simple feathered wings spread wide, one hand raised in greeting, front view. ",
"ch-herod-smile-01":"King Herod, a heavy older king with a trimmed beard, a simple spiky crown and a heavy cloak, smiling falsely, rubbing his hands together, body turned three-quarters left. ",
"ch-herod-rage-01":"King Herod, a heavy older king with a trimmed beard, a simple spiky crown and a heavy cloak, shouting in rage, one arm pointing far to the right, front view. ",
"ch-adam-eve-hide-01":"A man and a woman hiding and crouching close together behind large broad leaves that cover their bodies completely from the shoulders down, frightened faces looking up to the left. ",
"pr-fruit-hand-01":"Only one single human hand with its forearm, no person, no face, no body: the hand comes in from the right edge and holds a round red fruit with one bite missing. The fruit is flat red, the hand is white. ",
"ch-cain-abel-01":"Two grown men, brothers about twenty-five years old with short beards, wearing ancient knee-length belted tunics and sandals, walking side by side to the right. The one in front has a dark angry frown, the one behind smiles and trusts him. No modern clothes. ",
"ch-cain-alone-01":"One grown man about twenty-five years old with a short beard, wearing an ancient knee-length belted tunic and sandals, walking alone to the left with lowered head and closed fists, side view. No modern clothes. ",
"ch-eve-seth-01":"Eve, a woman with long hair in a simple tunic, holding a small baby up in front of her with both hands and smiling at him, side view facing right. ",
"ch-pharaoh-point-01":"An Egyptian Pharaoh with a striped royal headdress, broad collar, kilt and crook in one hand, standing upright and pointing far to the right with a hard face. ",
"ch-mother-basket-01":"A Hebrew mother in a head cloth and long robe, kneeling and lowering a woven basket with a sleeping baby inside toward the ground, sad loving face, side view facing right. The basket is flat brown. ",
"pr-basket-baby-01":"A round woven reed basket floating like a small boat with a sleeping wrapped baby inside, side view. The basket is flat warm brown, the baby is white. ",
"ch-princess-01":"An Egyptian princess with a straight bob hairstyle, headband, broad collar and long dress, bending forward with both hands reaching out gently to the left, surprised kind face. ",
"ch-athaliah-throne-01":"Queen Athaliah, a cold older queen with a tall crown and long robe, sitting straight on a high-backed throne, chin raised, one hand on the arm rest, front view. ",
"ch-jehosheba-hide-01":"Jehosheba, a young woman in a head veil and long robe, crouching and pressing a one-year-old child to her chest, looking back over her shoulder in fear, one finger on her lips. ",
"ch-joash-crown-01":"A seven-year-old boy king standing small and straight in a simple robe with a crown that is a little too big for him, front view. ",
"ch-haman-letter-01":"Haman, a proud Persian official with a pointed beard, tall round hat and long patterned coat, holding up an open scroll with a wax seal in one hand and smiling coldly, facing three-quarters right. ",
"ch-esther-01":"Queen Esther, a young brave Persian queen with a small crown over a veil and a long dress, standing with one hand on her heart and the other hand open forward, facing three-quarters left. ",
"ch-judas-bag-01":"Judas, a man with a dark short beard in a long hooded robe, holding a small bag of coins close to his chest and looking nervously to the side. ",
"ch-foe-loom-01":"He stands upright and bends forward over something below him, both clawed hands spread wide above it, front view. ",
"ch-foe-think-01":"He stands with one clawed hand on his chin, thinking, body turned three-quarters right. ",
"ch-foe-back-01":"He is seen from behind over the shoulder, only from the waist up, hood and broad shoulders, looking into the distance. ",
"ch-foe-rage-01":"He throws both arms up in fury, robe flying, front view. ",
"ch-foe-small-01":"He is on his knees, bent low and shrinking, holding up one arm to protect his face from a light above. ",
"bg-stable-01":"The inside of a simple wooden stable at night, dark warm brown planks and beams, a glow of golden light in the middle of the floor with straw, a small window with deep blue night and one star. ",
"bg-bethlehem-01":"A small ancient hill town at night, simple square clay houses with little warm windows, deep blue and violet sky with one large bright star. ",
"bg-heaven-01":"Heaven, creamy white and pale gold clouds, tall white and gold columns left and right, soft light rays from above. ",
"bg-garden-01":"The garden of Eden, bright green meadow, round lush trees, a blue river, one large tree with red fruit on the right, soft morning light. ",
"bg-field-01":"An open field of ripe grain at dusk, orange and dark red sky, low hills, two simple flat stone altars far apart in the distance. ",
"bg-nile-01":"The wide river Nile at sunset, orange sky, two pyramids and palm trees on the far bank, teal water filling the lower half, green reeds at the left and right edges. ",
"bg-palace-dark-01":"A long dark stone palace corridor at night, deep purple and blue, arched doors on both sides, one doorway far away with a thin line of warm light. ",
"bg-persia-01":"A rich Persian throne hall, blue and gold patterned columns, curtains, warm light, wide floor. ",
"bg-herod-01":"A grand ancient throne hall, orange and dark red columns, a red carpet in the middle leading to empty steps, warm torch light. ",
"bg-sheepfield-01":"Hills with grass at night, deep blue starry sky with a huge burst of golden light in the middle of the sky, a small town far away. ",
"bg-golgotha-01":"A bare rocky hill under a black and dark red sky at midday darkness, a thin line of light on the horizon. ",
"bg-tomb-01":"A stone garden tomb at sunrise with the round stone rolled to the side, bright golden light shining out of the open entrance, green bushes. ",
"bg-desert-road-01":"A sandy desert road at night leading toward far pyramids, blue moonlight, big moon, low dunes. ",
}
lock=threading.Lock(); last=[0.0]
def one(k):
    f,j=O/f"{k}.png",O/f"{k}.job"
    if f.exists(): return f"{k} have"
    s=P[k]+(B if k.startswith("bg-") else V if k.startswith("ch-foe") else C)
    try:
        if not j.exists():
            with lock:
                w=7-(time.time()-last[0]); time.sleep(max(0,w)); last[0]=time.time()
            j.write_text(a.submit_image(s,model="seedream-4-5",ratio="16:9" if k.startswith(("bg-","ch-family","ch-shep","ch-wise","ch-joseph-sleep")) else "3:4"))
        u,left=a.wait_image(j.read_text(),poll=9,max_wait=500); t=f.with_suffix(".part"); a.download(u[0],t); t.replace(f); j.unlink(); return f"{k} ok {left}"
    except Exception as x:
        if "could not be made" in str(x): j.unlink(missing_ok=True)
        return f"{k} ERR {x}"
with cf.ThreadPoolExecutor(5) as x:
    for r in cf.as_completed([x.submit(one,k) for k in (sys.argv[1:] or P)]): print(r.result(),flush=True)
print("DONE")
