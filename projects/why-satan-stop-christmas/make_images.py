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
P.update({
"ch-foe-small-02":"One single figure only: he is on his knees on the ground, bent low, making himself small, one arm raised to shield his face from above. ",
"ch-foe-laugh-01":"He stands with crossed arms and chin raised, proud and victorious, front view. ",
"ch-foe-point-01":"He stretches one long arm far to the right and points with a clawed finger, body turned three-quarters right. ",
"ch-foe-peek-01":"Only his hooded head and two clawed hands are visible, peeking over a straight horizontal edge from below, front view. ",
"pr-foe-hand-01":"Only one huge clawed hand and ragged sleeve reaching in from the right side with spread fingers, no body and no face. ",
"ch-foe-search-01":"He bends far forward and looks down at the ground, searching with both hands hanging low, side view facing right. ",
"pr-god-hand-02":"One large white human hand with a wide white sleeve coming down from the top edge, back of the hand visible, index finger stretched and pointing straight down, the other fingers folded, pale grey shadow tone. ",
"pr-heel-serpent-02":"Close-up: one bare white human foot and ankle coming down from the top edge, its heel pressing on the head of a thick deep crimson red snake that lies on the ground with a coiled body and open mouth. ",
"pr-lamp-02":"One small ancient clay oil lamp without a flame, side view, flat orange-brown. ",
"ch-eve-stand-01":"Eve, a woman with long hair in a simple ancient tunic, standing and looking up with hope, hands folded, facing three-quarters right. ",
"ch-abel-down-01":"A grown man with a short beard in an ancient knee-length tunic, lying still on his back on the ground with closed eyes, side view, no blood. ",
"ch-slaves-01":"Three tired Hebrew slaves in simple loincloth skirts and head cloths carrying heavy bricks on their shoulders, walking to the right in a row. ",
"ch-mothers-cry-01":"Three mothers in head veils and long robes, kneeling close together and crying, hands over their faces, one looks up. ",
"ch-moses-lead-01":"Moses, an old strong man with a long beard and robe, holding a tall staff high, walking to the right, followed by four people with bundles. ",
"ch-david-harp-01":"King David, a man with a short beard, a simple crown and a long robe, sitting and playing a small harp, facing three-quarters right. ",
"ch-prophet-01":"An old prophet with a long beard and robe, holding an open scroll in one hand and raising the other hand with one finger up, front view. ",
"ch-princes-01":"Four small royal children of different ages in simple robes with little crowns, standing in a row holding hands, looking worried, front view. ",
"ch-athaliah-point-01":"Queen Athaliah, a cold older queen with a tall crown and long robe, standing and pointing sharply to the left with a hard face. ",
"ch-jehosheba-run-01":"Jehosheba, a young woman in a head veil and long robe, running to the right while pressing a wrapped one-year-old child to her chest, looking back in fear. ",
"ch-joash-play-01":"A small boy about four years old in a simple robe, sitting on the floor with one finger on his lips, playing silently with a small wooden animal. ",
"ch-persian-king-01":"A Persian king with a long curled beard, tall crown and rich robe, sitting on a throne and pressing a seal ring onto a scroll. ",
"ch-courier-01":"A Persian messenger with a bag of letters riding a fast galloping horse to the right, holding up a rolled scroll. ",
"ch-people-01":"A crowd of twelve simple ancient people, men, women and children, standing close together, worried faces, front view. ",
"ch-soldiers-march-01":"Four ancient soldiers of King Herod with helmets, round shields and spears marching to the right in step, side view. ",
"ch-soldier-torch-01":"One ancient soldier with helmet and sword holding up a burning torch, looking to the right with a hard face. The flame is yellow and orange. ",
"ch-wise-camels-01":"Three wise men in rich robes riding three camels to the left in a row, side view. ",
"ch-jesus-walk-01":"Jesus, a man about thirty with shoulder-length hair and a short beard, in a simple long robe and sandals, walking calmly to the right, kind face, side view. ",
"ch-jesus-teach-01":"Jesus, a man about thirty with shoulder-length hair and a short beard, in a simple long robe, standing and opening both arms in welcome, kind face, front view. ",
"ch-jesus-bound-01":"Jesus, a man about thirty with shoulder-length hair and a short beard, in a simple long robe, standing calm with his hands tied in front with a rope, head slightly lowered, facing three-quarters left. ",
"ch-jesus-cross-01":"Jesus on a wooden cross, head lowered, arms spread, a cloth around his waist, respectful and calm, no blood, front view. The wood is flat brown. ",
"ch-jesus-risen-01":"Jesus risen, a man about thirty with shoulder-length hair and a short beard, in a long bright robe, standing upright with one hand raised, calm smile, front view. ",
"ch-disciples-table-01":"Twelve men with beards and simple robes sitting together behind one long low table with bread and cups, front view. ",
"ch-crowd-shout-01":"An angry crowd of ten ancient men shouting with raised fists, seen from the front. ",
"ch-crowd-back-01":"The backs of many heads and shoulders of ancient people in head cloths, seen from behind in one long row, only from the shoulders up. ",
"ch-viewer-01":"A modern young person in a hoodie and jeans, standing with hands in the pockets, looking up with curiosity, facing three-quarters right. ",
"ch-host-think-01":"Our presenter, a friendly man about thirty with short dark hair and short beard, hand on chin, thinking, facing three-quarters right. Only his long robe is flat deep teal (#0D6E73) with a mustard yellow sash, skin is white. ",
"ch-host-explain-02":"Our presenter, a friendly man about thirty with short solid BLACK hair and a short solid BLACK beard, one open hand raised to explain, facing three-quarters right. Only his long robe is flat deep teal (#0D6E73) with a mustard yellow sash, skin is white. ",
"ch-host-stop-01":"Our presenter, a friendly man about thirty with short dark hair and short beard, holding up one flat hand honestly as if to say wait, front view. Only his long robe is flat deep teal (#0D6E73) with a mustard yellow sash, skin is white. ",
"bg-bedroom-01":"A small dark bedroom in an ancient palace at night, blue and purple walls, a simple bed, a curtain, one thin line of warm light under the closed door. ",
"bg-temple-01":"The inside of an ancient temple, warm golden light, tall cedar columns, a curtain at the far end, small oil lamps on the walls. ",
"bg-upper-room-01":"A simple upper room at night, clay walls, small windows with stars, warm lamp light. ",
"bg-street-01":"An ancient sunny town street with clay houses, awnings and palm trees, bright blue sky. ",
"bg-living-room-01":"A cosy modern living room at Christmas in the evening, decorated tree with lights, window with snow, a small empty wooden table in the middle. ",
"bg-map-01":"A simple flat map of an ancient empire seen from above on old paper, land in warm sand colours, sea in teal, a few hills and rivers, no words. ",
})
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
                    j.write_text(a.submit_image(s,model="seedream-4-5",ratio="16:9" if k.startswith(("bg-","ch-family","ch-shep","ch-wise","ch-joseph-sleep","ch-abel","ch-slaves","ch-mothers","ch-moses","ch-princes","ch-courier","ch-people","ch-soldiers","ch-wise-camels","ch-disciples","ch-crowd","pr-")) else "3:4")); break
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
