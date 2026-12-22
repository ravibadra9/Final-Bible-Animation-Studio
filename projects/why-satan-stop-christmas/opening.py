"""Opening (about 31 s). WHY of each picture is in the comment. Writes build/opening.json for engine/src/flat."""
import json
from pathlib import Path
H=Path(__file__).parent; AR=json.loads((H/"build/art.json").read_text())
def L(n,x,y,h,**k): return dict(img=f"art/{n}.png",ar=AR[n],x=x,y=y,h=h,**k)
bg=lambda n:f"art/{n}.jpg"
def T(k,t,x,y,s,at,**q): return dict(k=k,text=t,x=x,y=y,s=s,at=at,**q)
S=[]
# 1 warm and safe: the picture everyone knows. It must feel cosy, so the next cut hurts.
S.append(dict(d=3.7,bg=bg("bg-stable-01"),bgBlur=2,cam=dict(z=[1.0,1.13],y=[0,-18]),fx=[dict(k="glow",x=960,y=800,r=620,dur=.1),dict(k="motes",front="in",n=36)],
 layers=[L("ch-mary-sit-01",560,985,500),L("ch-joseph-staff-01",1400,1000,690),L("pr-baby-trough-01",965,1005,330,idle="none")],
 texts=[T("key","SILENT NIGHT",960,190,150,.15),T("quiet","that's how we sing it",960,320,54,2.3)],sub=[[0,2.0,"Silent night. Holy night."],[2.1,3.7,"That's how we sing it."]]))
# 2 same place, the light dies: only the mood changes. Two eyes open above them.
S.append(dict(d=2.7,bg=bg("bg-stable-01"),bgBlur=2,bgBright=[1,.32,.15],cam=dict(z=[1.13,1.24],y=[-18,-40]),fx=[dict(k="glow",x=960,y=800,r=420,op=.55,dur=.1),dict(k="eyes",x=960,y=250,s=74,at=1.05,front="in")],
 layers=[L("ch-mary-sit-01",560,985,500,kf=[dict(t=.15,bright=.45)]),L("ch-joseph-staff-01",1400,1000,690,kf=[dict(t=.15,bright=.45)]),L("pr-baby-trough-01",965,1005,330,idle="none",kf=[dict(t=.15,bright=.8)])],
 texts=[T("red","NOT",975,430,120,1.2,rot=-3),T("red","SILENT",975,555,120,1.35,rot=-3)],sub=[[0,2.7,"But it was not silent for everyone."]]))
# 3 where are we: small town, one star. Wide, quiet.
S.append(dict(d=2.0,trans="fade",bg=bg("bg-bethlehem-01"),bgBlur=0,cam=dict(z=[1.0,1.16],y=[0,-30],e="lin"),fx=[dict(k="motes",n=16,c="#fff")],texts=[T("box","BETHLEHEM",960,215,86,.35,rot=-2)],sub=[[.2,2.0,"In a small town called Bethlehem,"]]))
# 4 tiny baby, then the huge shape rises behind: size tells the danger before the words do.
S.append(dict(d=5.0,bg=bg("bg-stable-01"),bgBlur=5,bgBright=[.85,.4,2.3],cam=dict(z=[1.42,1.0],y=[-150,0]),fx=[dict(k="glow",x=960,y=870,r=480,dur=.1)],
 layers=[L("ch-foe-loom-01",960,1180,1120,enter="up",at=2.35,idle="menace",shadow=False),L("pr-baby-trough-01",960,1010,300,idle="none")],
 texts=[],sub=[[0,2.2,"a baby is asleep in a feeding trough."],[2.4,5.0,"And something is standing over him."]]))
# 5 his size in the world: he stands behind the whole earth.
S.append(dict(d=4.3,trans="flash",color="#0b0d1c",cam=dict(z=[1.0,1.12]),fx=[dict(k="stars"),dict(k="glow",x=960,y=560,r=900,c="rgba(200,20,20,.75)",op=.7),dict(k="earth",x=960,y=1390,r=640,front="in")],
 layers=[L("ch-foe-rage-01",960,1030,850,idle="menace",shadow=False)],
 texts=[T("key","GREAT DRAGON",960,120,104,.8,end=2.35),T("red","THE DECEIVER",960,120,116,2.5),T("tag","Revelation 12:9",0,0,30,.4)],sub=[[0,4.3,"The Bible calls him the great dragon, the deceiver of the whole world."]]))
# 6 kings on strings: power shown as a puppet show.
S.append(dict(d=2.9,bg=bg("bg-herod-01"),bgBlur=6,bgBright=[.55,.55,0],cam=dict(z=[1.12,1.0]),fx=[dict(k="strings",at=.05,dur=.2,to=[[735,560,430,650],[790,585,880,655],[1175,560,1480,650]],front="in")],
 layers=[L("ch-foe-loom-01",960,740,760,idle="menace",shadow=False),L("ch-pharaoh-point-01",430,1020,390,enter="drop",at=.1,idle="puppet"),L("ch-herod-smile-01",960,1020,390,enter="drop",at=.25,idle="puppet"),L("ch-athaliah-throne-01",1480,1020,390,enter="drop",at=.4,idle="puppet")],
 texts=[T("box","KINGS",330,190,96,.55,rot=-2)],sub=[[0,2.9,"He has moved kings around like pieces of wood."]]))
# 7 we stand behind the hunter: huge back, tiny light. The strong one is the one who is afraid.
S.append(dict(d=5.0,bg=bg("bg-stable-01"),bgBlur=4,bgBright=[.45,.45,0],cam=dict(z=[1.0,1.2],x=[0,-120],y=[0,-30]),fx=[dict(k="glow",x=1290,y=850,r=430,dur=.1)],
 layers=[L("pr-baby-trough-01",1290,975,230,idle="none"),L("ch-foe-back-01",470,1130,900,idle="shiver",depth=1.5,shadow=False,bright=.8)],
 texts=[T("key","AFRAID",1290,300,170,1.75,end=3.0),T("key","OF A BABY?",1290,300,150,3.15)],sub=[[0,2.9,"And tonight, he is acting like someone who is afraid."],[3.1,5.0,"Of a baby."]]))
# 8 the proof: the page speaks, the words light up as they are read, the hunter waits beside the mother.
S.append(dict(d=8.2,trans="slide",color="#e9e2d2",cam=dict(z=[1.0,1.05]),verse=dict(ref="REVELATION 12:4",text="The dragon stood before the woman who was about to give birth, so that when she gave birth he might devour her child.",hl=[18,22],dur=6.0,at=.5,cols=42,s=52,y=330),
 layers=[L("ch-foe-think-01",300,1170,680,enter="left",at=.6,idle="menace",shadow=False),L("ch-mary-baby-01",1610,1130,600,enter="right",at=1.7,shadow=False)],
 texts=[],sub=[]))
V=dict(fps=30,scenes=S,logo="logo.png",audio="mix.wav"); (H/"build/opening.json").write_text(json.dumps(dict(video=V))); print(round(sum(s["d"] for s in S),2),"s")
