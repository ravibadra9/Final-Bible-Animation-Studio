"""THE WHOLE BIBLE IN 100 SHOTS: every line = one cinema device. device | feeling | when it happens (word+shift) | sentence.   python story.py -> script.md, analysis.json (feelings for the voice), build/lines.json"""
import json, re; from pathlib import Path
H = Path(__file__).parent
STORY = """=== CREATION
firstlight|awe|Light-.1|In the beginning, there was only darkness. Then God spoke. Light!
galaxy|awe||He threw the stars across the sky,
starflight|awe|than|more than anyone could ever count.
oceanwaves|awe||He filled the seas.
daynight|awe||He set the days and the nights turning.
vinegrow|awe||And he made the whole earth grow.
dustbreath|awe|became|Then he breathed into the dust. And it became a man.
lensflare|hope||And it was good. All of it.
shadowpass|tense||Until a shadow came, with a lie.
mirrorcrack|tense|cracked-.05|One bite, and everything cracked.
silhouette|sad||And they had to leave their home.
=== THE FATHERS
rainfall|sad||Evil spread everywhere. So it rained.
flood|tense|rising|And the water kept rising.
stormsea|tense|family-.1|But one family floated.
sunshower|hope||Then came a promise, painted in the rain.
whitebirds|hope||And the world began again.
deepcamera|calm||God made that promise to Abraham too.
meteors|tense||Then fire fell on Sodom,
ashfall|sad||and only ashes were left.
=== EGYPT
mirage|sad||Abraham's children became slaves, under a burning sun.
holyfire|awe||But one day, a bush was on fire, and it did not burn up.
bloodriver|tense|blood-.4|The river turned to blood.
locusts|tense||Locusts covered the land.
firehail|tense||Fire came down with the hail.
firepillar|awe||Then God led them out, with a pillar of fire.
partedsea|awe|split-.1|And he split the sea in two!
stonecarve|calm||He wrote his words in stone.
goldmelt|angry||And they melted their gold, and bowed down to it.
groundsplit|tense|opened|The ground opened under the rebels.
sandstorm|sad||Forty years of sand.
=== KINGS AND PROPHETS
wallcrumble|shock|walls-.1|And then, the walls of Jericho came down!
goldenfield|hope||Ruth found bread, and a new home.
clothwave|joy||A shepherd boy became king.
tiltshift|calm||And a small people had a land of its own.
candleglow|sad|out-.05|But their light grew weak. And then it went out.
whirlwind|awe||God answered Job, out of the storm.
boltstrike|shock|fire-.05|He answered Elijah with fire!
hurricane|tense||Jonah ran away from God,
underwater|calm||and sank down into the deep.
snowfall|calm||Even the darkest sins, God said, can become white as snow.
lavaflow|angry||But under it all, pride kept burning.
wildfire|tense||So Babylon came, and Jerusalem burned.
smokereveal|sad|away-.3|They were led away in chains.
furnace|awe||Three men stood in the fire, and it could not hurt them.
fogbank|curious|coming-.2|And the prophets saw someone coming.
leavesfall|calm||Then four hundred years went by.
frostover|calm|Only|No prophet. Only silence.
=== THE CHILD
bethstar|awe||And then, one star.
aurora|awe||Glory filled the sky above the shepherds.
godrays|warm||And God came to us, as a child.
torchlight|tense||Herod searched for him in the dark.
ripples|calm||But he grew up. And at the river,
surfacing|hope|out-.2|he came up out of the water.
sketchin|warm|Follow|He called some fishermen. Follow me.
wineturn|joy|wine-.3|He turned water into wine.
cloudsea|warm||He told them that heaven was near.
blossoms|warm||He let the little children come.
moonwater|awe||He walked on the sea, at night.
mirrorlake|curious|how|And Peter saw how small his own faith was.
sandwriting|calm|nobody|He wrote on the ground, and nobody threw a stone.
waterfall|warm||He promised living water.
brushpaint|warm||He told them stories. A farmer went out to sow.
wetglass|sad||And he cried with those who cried.
=== THE CROSS
rackfocus|tense|friend|But one friend wanted silver.
glitch|shock|sold|So he sold him.
stainedlight|warm||That night, Jesus broke the bread.
campfire|tense||By a fire, Peter said, I don't know him.
teardrop|sad|cried-.2|And then he cried.
searchbeam|sad|alone|Jesus stood there, alone.
speedramp|shock|cross-.05|And then, the cross.
eclipse|tense||At noon, the whole land went dark.
thunder|shock|finished-.1|It is finished, he said.
veiltear|shock|tore-.15|The curtain of the temple tore, from top to bottom.
earthquake|tense|shook-.1|The earth shook.
dollyzoom|sad||And his friends lost all hope.
dissolvedust|sad|dust|Dust to dust. That's how every story ends.
=== THE MORNING
rollstone|hope|stone-.1|But on the third day, the stone was rolled away.
sunriser|joy|alive-.4|And he was alive!
glassbreak|joy|broke-.05|Death itself broke like glass.
liquidmorph|warm|denied|The man who had denied him,
cloudbreak|warm|forgiven-.4|was forgiven.
firetext|awe||Then the Spirit came like fire.
emberfall|hope||And the sparks flew out into the whole world.
burnpaper|tense|burned-.1|Rome burned their books.
firewall|hope|walked-.2|But he walked with them, through the fire.
oldfilm|calm||Empires came, and empires fell.
pagefold|calm|page-.2|Page after page, his story went on.
timetunnel|curious|today-.3|Two thousand years, until today.
hologram|curious||And we still search every word.
=== YOU
inkwater|sad|tonight-.8|Maybe you feel lost tonight.
doublexposure|warm||But the one who made the stars, made you.
freezeframe|warm|you-.05|Yes, you.
incense|warm||He hears every prayer.
filmburn|hope|walk-.3|And you can walk out of the dark.
=== THE END
bloodmoon|tense|red-.6|One day, the moon will turn red.
starfall|tense||The stars will fall.
blast|shock|pass-.1|And this old world will pass away.
kaleido|awe||But then, everything will be new.
jewelcity|awe||A city of gold, that needs no sun.
glory|warm|he-.3|No more death. No more tears. And he will be there."""
ACTS = [(b.split("\n")[0], [l.split("|") for l in b.split("\n")[1:] if l]) for b in re.split(r"(?m)^=== ", STORY)[1:]]; ALL = [l for _, a in ACTS for l in a]
if __name__ == "__main__":
    (H / "build").mkdir(exist_ok=True); (H / "script.md").write_text("# The whole Bible in 100 shots (demo of the cinema kit)\n\n" + "\n".join(f"=== ACT {i} — {n} ===\n" + "\n".join(l[3] for l in a) + "\n" for i, (n, a) in enumerate(ACTS, 1)), encoding="utf8", newline="\n")
    (H / "analysis.json").write_text(json.dumps(dict(film=dict(one_line="The whole Bible in 100 shots, one device for every sentence."), lines=[dict(n=i, text=l[3], feeling=l[1], device=l[0]) for i, l in enumerate(ALL)]), ensure_ascii=False, indent=1), encoding="utf8")
    k = [l[0] for l in ALL]; print(len(k), "lines,", len(set(k)), "devices,", sum(len(l[3].split()) for l in ALL), "words,", sum(len(l[3]) for l in ALL), "characters"); import sys; sys.path.insert(0, str(H.parents[1] / "scripts")); from device_brain import CINE; print("missing", set(CINE) - set(k), "unknown", set(k) - set(CINE))
