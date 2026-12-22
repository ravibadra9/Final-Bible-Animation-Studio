"""Free sounds + music for the opening (no voice yet)."""
import json, subprocess
from pathlib import Path
H=Path(__file__).parent; L=H.parents[1]/"library"; V=json.loads((H/"build/opening.json").read_text())["video"]["scenes"]; t=[0]
for s in V: t.append(t[-1]+s["d"])
E=[("choir_swell",.1,-15),("thud",t[1]+.12,-5),("wind_gust",t[1]+.1,-9),("boom_low",t[1]+1.05,0),("sparkle",t[2]+.5,-12),("riser",t[3]+1.0,-9),("boom_low",t[3]+2.4,2),("heartbeat",t[3]+3.1,-3),("heartbeat",t[3]+4.0,-3),
 ("thunder",t[4],-4),("whoosh_soft",t[4]+.8,-6),("hit",t[4]+2.5,-2),("whip",t[5]+.1,-6),("whip",t[5]+.28,-7),("whip",t[5]+.45,-8),("click",t[5]+1.2,-9),("curtain_whoosh",t[6],-6),("heartbeat",t[6]+1.0,-2),("swoosh_up",t[6]+1.7,-7),("ding",t[6]+3.15,-8),
 ("page_turn",t[7]+.05,-3),("whoosh_soft",t[7]+.6,-8),("whoosh_soft",t[7]+1.7,-9),("riser",t[7]+4.2,-9),("hit",t[7]+6.0,-3)]
I=[];F=[]
def add(p,at,db,x=""): i=len(F); I.extend(["-i",str(p)]); F.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,{x}volume={db}dB,adelay={int(at*1000)}|{int(at*1000)}[a{i}]")
for n,a,d in E: add(L/"sfx"/f"{n}.mp3",a,d)
add(L/"music/reverent-01.mp3",0,-15,f"atrim=0:{t[1]+.3},afade=t=out:st={t[1]-.1}:d=0.4,")
add(L/"music/tension-01.mp3",t[1]+.3,-17,f"atrim=0:{t[6]+3.0-t[1]-.3},afade=t=in:d=1,afade=t=out:st={t[6]+2.6-t[1]-.3}:d=0.4,")
add(L/"music/mystery-01.mp3",t[7],-15,f"atrim=0:{t[8]-t[7]},afade=t=in:d=0.5,afade=t=out:st={t[8]-t[7]-1.2}:d=1.2,")
subprocess.run(["ffmpeg","-v","error","-y",*I,"-filter_complex",";".join(F)+";"+"".join(f"[a{i}]" for i in range(len(F)))+f"amix=inputs={len(F)}:normalize=0:duration=longest,atrim=0:{t[-1]},loudnorm=I=-16:TP=-1.5:LRA=11[o]","-map","[o]","-ar","48000",str(H/"build/public/mix.wav")],check=True); print("ok",t[-1])
