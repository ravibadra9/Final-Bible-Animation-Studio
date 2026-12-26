import re
L=open("shots.py",encoding="utf8").read().split("\n")
def at(n): return next(i for i,l in enumerate(L) if re.match(rf"(A|VV)\({n},",l))
def sub(n,a,b): i=at(n); assert a in L[i],(n,a); L[i]=L[i].replace(a,b)
sub(105,'830, 150, 150, ":Rahab", c="k"','800, 760, 170, ":Rahab", c="w"'); sub(111,'"bethlehem"','"hills-judea"'); sub(126,'y=170','y=930')
L[at(132)]='A(132, "firstlight", "awe", "great, how rarely he says that: the word full of light", t="GREAT", fs=380, ty=540, go=":Great", sfx=["choir_swell@:Great"])'
L.insert(at(133)+1,'B(133, ":And", "calmsea", "", "peter-sink 50 42 8", go=99, sfx=["amb_storm"])')
sub(143,'blur=4','cam="still", blur=4'); sub(148,'c="w", v=14','c="w", v=26')
L[at(159)]='A(159, "figure", "warm", "near, not angry, not far away: we come close", "bedroom", L=[F("viewer-sad", 960, 1060, 620)], X=[HA("near", 1420, 260, 200, ":Near", c="w")], cam=[tk(0, 960, 540, 1.0), tk(":Near", 960, 660, 1.35, 2.5)], blur=2, sfx=["why_note3@:Near"])'
sub(183,'960, 160, 105','960, 110, 105'); sub(186,'c="k"','c="w"'); sub(190,'"drop", ":crumb"','"drop", ":see"')
L[at(207)]='A(207, "stormfront", "curious", "three days, where was he all that time: the sky over the tomb gets dark", "tomb", "", sfx=["stone_roll@:Three", "why_chord@:next"])'
open("shots.py","w",encoding="utf8",newline="\n").write("\n".join(L))
