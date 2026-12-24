"""The decisions of the editor, sentence by sentence -> analysis.json (run analyse_script.py first, then this, then analyse_script.py again)."""
import json; from pathlib import Path
F = Path(__file__).parent / "analysis.json"; J = json.loads(F.read_text(encoding="utf8"))
J["film"] = dict(
    one_line="It looks like Jesus chose the wrong friend, but he already knew how he would bring him back.",
    master_picture="A fire of coals. It burns where Peter falls, and it burns again where he is healed.",
    secret="The second fire. The word is hidden at 10, opened at 11, the second fire appears at 14, and at 22 it is the viewer's fire.",
    feeling_curve="shock, question, cold fear, shame, curiosity, wonder, warmth, honest pause, hope, a question to you",
    colours="red and night blue in the first half, violet for the clue, sunrise gold and pink in the second half",
    speed="very fast until the rooster, a short stop at the look, medium for the clue, slow and warm at the end")
D = """shock|three|three panels slam in, in each one Peter lifts his hands and says NO|three denials are three pictures, the eye counts them before the voice explains|a panel lands on Three, on times and on said|three hits
shock|verse|a red Bible page, every word lights up while Peter lifts his hands|his exact words are the shock and need no decoration|words light up as he speaks|page turn, hit
curious|redacted|a paper from the night before: PETER WILL ..., the black bar opens|Jesus wrote the ending before it happened, so we open a hidden line|the bar slides away on knew|paper, typing
curious|window|the Why Window breaks into its pieces|this is the big question of the film and our trademark carries it|the glass breaks on why|glass break
tense|rewind + step|time runs back, then the viewer walks into the cold courtyard with the fire|the sentence sends us back and wants us to stand in the cold with him|tape rewinds, the viewer jumps into the picture on cold|whoosh, wind, small flames
fear|figure + mask|the servant girl points, then the mask THE BRAVE ONE drops, behind it AFRAID|he looked brave and one small question takes the mask away|she slides in on servant, the mask falls on falls|pop, glass
fear|boxes|three boxes are ticked with NO, one per word|the voice is counting so we tick one box on every number|one tick on every number|three stamps
shame|figure + lids|the rooster screams, then through Peter's wet eyes we see Jesus looking|the look only hurts when we see it with the eyes of Peter|rooster pops in, eyes blink open on turns|crow like shout, heartbeat
sad|burden|Peter cries under a heavy load with the word SHAME|crying is the weight of what he did, so we see the weight|the load lands on runs and on cries|thud, wind
sad|peel|the page THE END is peeled away, under it NOT YET|people believe the first layer, the real end is under it|corner peels off on there|paper
curious|lamp|a lamp searches the dark library and finds the open Bible|a hidden clue must be searched with a light|the light wanders and stops on clue|flame, sparkle
awe|geode|the stone ANTHRAKIA cracks, inside shines FIRE OF COALS|a foreign word is a closed stone, its meaning shines inside|it cracks open on fire|rock, sparkle
curious|flap|a flap board turns from WHOLE BOOK to ONLY TWICE|the surprise is a number and a turning board makes us wait for it|the letters rattle and stop on only|typing, stamp
serious|medal|a round picture FIRE 1: Peter with lifted hands beside the coals|the first place must be remembered, a medal pins it down|the medal pops in on first|pop
hope|portal|out of the night a bright circle grows: the beach, the coals, Jesus|a second world opens in the middle of the dark one|the circle opens on second and fills the frame on beach|riser, choir
warm|stitch|a golden needle sews the dark fire and the bright fire together|same fire and same friend means both scenes belong together|the thread pulls both pictures together on Same|whoosh, chime
warm|verse|a peach page, Peter kneels beside the four words|the question is the heart of the film and must stand alone|the words light up slowly|one chime
awe|scale|three times NO on one side, three times LOVE on the other, it becomes level|one question against every no is exactly a balance|weights drop word by word until it is level|coins
hope|mend|the broken word WOUND joins with gold and becomes HEALED|healing is a broken thing made whole and the crack stays golden|the pieces join on healing|glass, chord
serious|truth|the coals burn alone, stamp: WE DON'T KNOW why|we are honest that the Bible gives no reason for the fire|stamp lands on never, the fire keeps burning|stamp, flames
serious|magnify|a glass checks the sentence HE NEVER FALLS and finds: HE FELL|everybody thinks God chooses the strong and the glass corrects one word|the glass slides over on never|whoosh, pop
joy|bloom|grey courtyard, colour runs out from the hug: Jesus and Peter on the beach|when he comes back the whole world gets its colour back|the colour spreads on back|choir, sparkle
warm|window|the last piece flies in, the glass shows the fire and the viewer|the missing piece was always the viewer, our promise in every film|the dot lands on your|last note, full chord
hope|figure|sunrise, Jesus sits by nothing but the coals, the viewer walks to him|the film must end with a place that is still free for you|the viewer walks in slowly on waiting|soft flames, warm end""".split("\n")
M = ["he denied him completely", "his own words, a curse and a lie", "it was no surprise for Jesus", "the big question of the film", "we go back and stand there with him", "a small question breaks a big man",
     "the counting of the failure", "the most painful look in the Bible", "he cannot carry it", "the wrong ending everybody believes", "there is something hidden here", "the word means a fire of coals", "the word is very rare, so it is a signal",
     "fire one is the place of failure", "fire two is the place of meeting", "the scene is built again on purpose", "not a reproach but love", "every no gets its own chance", "pain opened only to heal it",
     "we say honestly what we do not know", "God does not choose the perfect ones", "he had the way back ready", "now it is about the viewer", "the invitation stays open"]
assert len(D) == len(M) == len(J["lines"]), (len(D), len(M), len(J["lines"]))
for q, d, m in zip(J["lines"], D, M): q.update(dict(zip(("feeling", "device", "shows", "why", "moves", "sound"), d.split("|"))), meaning=m)
F.write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf8"); print("decided", len(D))
