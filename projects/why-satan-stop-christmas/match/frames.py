import random; from pathlib import Path
random.seed(3); H=Path(__file__).parent
T='font-family="Montserrat" font-weight="900" text-anchor="middle"'
def big(x,y,t,s): return f'<text x="{x+5}" y="{y+7}" {T} font-size="{s}" fill="#14100c" stroke="#14100c" stroke-width="{s*.2:.0f}" stroke-linejoin="round">{t}</text><text x="{x}" y="{y}" {T} font-size="{s}" fill="url(#org)" stroke="#14100c" stroke-width="{s*.13:.0f}" paint-order="stroke" stroke-linejoin="round">{t}</text>'
def box(x,y,t,s,fill="#fff",rot=-1.5): w=len(t)*s*.72+s*.8; return f'<g transform="translate({x},{y}) rotate({rot})"><rect x="{-w/2+6}" y="{-s*.72+8}" width="{w}" height="{s*1.42}" fill="#000" opacity=".35"/><rect x="{-w/2}" y="{-s*.72}" width="{w}" height="{s*1.42}" fill="#1b191a"/><text y="{s*.36}" {T} font-size="{s}" fill="{fill}">{t}</text></g>'
def img(n,x,y,h,ratio,blur=0,flip=0,op=1,extra=""):
    w=h*ratio; f=f'filter:blur({blur}px);' if blur else ''
    return f'<image href="cut/{n}.png" width="{w:.0f}" height="{h}" transform="translate({x},{y-h}) {f"translate({w:.0f},0) scale(-1,1)" if flip else ""}" style="{f}{extra}" opacity="{op}"/>'
import struct
def R(n):
    b=open(H/f"cut/{n}.png","rb").read(24); w,h=struct.unpack(">II",b[16:24]); return w/h
def I(n,cx,y,h,**k): r=R(n); return img(n,cx-h*r/2,y,h,r,**k)
def sh(cx,y,rx): return f'<ellipse cx="{cx}" cy="{y}" rx="{rx}" ry="{rx*.13:.0f}" fill="#000" opacity=".28"/>'
def page(n,b): (H/f"{n}.html").write_text(f'''<!doctype html><meta charset="utf8"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;800;900&display=block" rel="stylesheet"><style>body{{margin:0}}</style><svg width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="org" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb52e"/><stop offset="1" stop-color="#f48a12"/></linearGradient><radialGradient id="vg" r=".78"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></radialGradient><radialGradient id="lt"><stop offset="0" stop-color="#fff8dc"/><stop offset="1" stop-color="#fff8dc" stop-opacity="0"/></radialGradient><radialGradient id="rd"><stop offset="0" stop-color="#ff5a2a" stop-opacity=".9"/><stop offset="1" stop-color="#ff3a1a" stop-opacity="0"/></radialGradient></defs>{b}</svg>''',encoding="utf8")
# 1 throne hall, flat orange-red
b='<rect width="1920" height="1080" fill="#e58a5a"/><path d="M0,0 L1920,0 L1920,150 L0,150Z" fill="#9c3f33"/>'
for i,x in enumerate([-60,230,520,1210,1500,1790]): b+=f'<path d="M{x},150 L{x+190},150 L{x+190},880 L{x},880Z" fill="#f3a26c"/><path d="M{x+130},150 L{x+190},150 L{x+190},880 L{x+130},880Z" fill="#d97a4e"/><path d="M{x-22},150 h234 v50 h-234Z M{x-22},830 h234 v50 h-234Z" fill="#b9553c"/>'+"".join(f'<path d="M{x+30+k*36},215 V815" stroke="#e08a58" stroke-width="7"/>' for k in range(3))
b+='<path d="M960,150 C960,60 1400,60 1400,150 L1400,880 L960,880Z" fill="#7d2a2b"/><path d="M1010,200 C1010,110 1350,110 1350,200 L1350,880 L1010,880Z" fill="#a43b35"/>'+"".join(f'<path d="M1180,480 L{1180+1500*__import__("math").cos(a)},{480+1500*__import__("math").sin(a)} L{1180+1500*__import__("math").cos(a+.11)},{480+1500*__import__("math").sin(a+.11)}Z" fill="#ffd9a0" opacity=".13"/>' for a in [k*.33 for k in range(19)])
b=f'<g style="filter:blur(3px)">{b}</g><path d="M0,870 L1920,870 L1920,1080 L0,1080Z" fill="#c4603f"/><path d="M740,930 L1620,930 L1720,1080 L640,1080Z" fill="#8f2c2c"/><path d="M690,1000 h980" stroke="#a83a36" stroke-width="10"/>'
b+=sh(1180,1000,330)+I("ch-antiochus-throne-01",1180,1020,780)+I("ch-satan-accuser-point-01",360,1300,1180,flip=1)+box(1200,165,"HEROD",70)+'<rect width="1920" height="1080" fill="url(#vg)"/>'
b+='<g transform="translate(10,-120)"><path d="M560,205 h360 a28,28 0 0 1 28,28 v0 a28,28 0 0 1 -28,28 h-300 l-60,60 l14,-60 h-14 a28,28 0 0 1 -28,-28 a28,28 0 0 1 28,-28Z" fill="#fff" stroke="#1b191a" stroke-width="6"/><text x="744" y="246" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="34">Find the child.</text></g>'
page(1,b)
# 2 Bethlehem at night
def house(x,y,w,h,c,d): return f'<path d="M{x},{y} h{w} v{h} h-{w}Z" fill="{c}"/><path d="M{x+w*.72},{y} h{w*.28} v{h} h-{w*.28}Z" fill="{d}"/><path d="M{x-14},{y-26} h{w+28} v32 h-{w+28}Z" fill="{d}"/><path d="M{x+w*.2},{y+h} v-{h*.42} a{w*.13},{w*.13} 0 0 1 {w*.26},0 v{h*.42}Z" fill="#191b3a"/><path d="M{x+w*.56},{y+60} h46 v58 h-46Z" fill="#191b3a"/>'
b='<rect width="1920" height="1080" fill="#2c2f63"/><path d="M0,520 C400,440 900,520 1920,430 L1920,1080 L0,1080Z" fill="#3a3d78"/>'+"".join(f'<circle cx="{random.randint(0,1920)}" cy="{random.randint(0,430)}" r="{random.choice([2,3])}" fill="#fff" opacity=".7"/>' for _ in range(60))
b+='<path d="M1380,170 a80,80 0 1 0 70,120 a66,66 0 1 1 -70,-120Z" fill="#f7efd8"/>'+house(-40,330,420,560,"#5a5c9c","#474a86")+house(330,450,330,440,"#6a6bab","#53559a")+house(1290,460,340,430,"#6465a6","#4f5192")+house(1580,320,420,570,"#565897","#444680")+house(640,560,240,330,"#5d5fa0","#4a4c8b")+house(1080,570,230,320,"#5d5fa0","#4a4c8b")
b=f'<g style="filter:blur(5px)">{b}</g><path d="M0,860 L1920,860 L1920,1080 L0,1080Z" fill="#46498a"/><path d="M700,860 L1220,860 L1620,1080 L300,1080Z" fill="#5a5da3"/>'
b+='<ellipse cx="960" cy="560" rx="900" ry="620" fill="url(#rd)" opacity=".55"/>'+big(480,250,"HE SENT",130)+big(1500,250,"SOLDIERS",130)+I("ch-adversary-red-01",960,1010,960)+sh(620,1030,340)+sh(1310,1030,340)+I("ch-roman-soldiers-01",600,1045,470,flip=1)+I("ch-roman-soldiers-01",1330,1045,470)
b+='<rect width="1920" height="1080" fill="url(#vg)"/>'+box(160,64,"Matthew 2:16",26,rot=0); page(2,b)
# 3 heaven
cl=lambda x,y,s,c:f'<g transform="translate({x},{y}) scale({s})"><path d="M-260,60 C-300,-10 -210,-60 -160,-30 C-140,-110 -20,-120 10,-50 C60,-110 170,-80 160,-10 C230,-30 290,20 250,60Z" fill="{c}"/></g>'
b='<rect width="1920" height="1080" fill="#ecd9ae"/><ellipse cx="960" cy="330" rx="1050" ry="700" fill="url(#lt)"/>'+"".join(f'<path d="M960,300 L{960+1700*__import__("math").cos(a)},{300+1700*__import__("math").sin(a)} L{960+1700*__import__("math").cos(a+.12)},{300+1700*__import__("math").sin(a+.12)}Z" fill="#fff6d8" opacity=".5"/>' for a in [k*.36 for k in range(18)])
b+="".join(f'<path d="M{x},0 h110 v900 h-110Z" fill="#f6e9c9"/><path d="M{x+78},0 h32 v900 h-32Z" fill="#dcc594"/>' for x in [40,240,1570,1770])
b=f'<g style="filter:blur(4px)">{b}'+cl(260,830,1.7,"#fffaf0")+cl(1660,820,1.8,"#fffaf0")+cl(900,860,1.9,"#fbf0da")+'</g>'+cl(150,1010,1.8,"#fff")+cl(760,1050,2,"#fff")+cl(1400,1040,2,"#fff")+cl(1880,1000,1.8,"#fff")
b+=I("pr-god-crown-emblem-01",960,400,340)+I("ch-michael-archangel-01",330,900,560)+I("ch-michael-archangel-01",1590,900,560,flip=1)+big(960,590,"WHY A BABY?",112)+I("ch-satan-accuser-point-01",960,1240,560); page(3,b)
# 4 the Bible page
w="AND HEROD SENT FORTH AND KILLED ALL THE MALE CHILDREN IN BETHLEHEM ".split()
b='<rect width="1920" height="1080" fill="#d9d2c4"/><g style="filter:blur(5px)" opacity=".4">'+"".join(f'<text x="{c*395+30}" y="{y}" font-family="Georgia" font-size="25" fill="#5c5548">{" ".join(random.choices(w,k=4)).lower()}</text>' for c in range(5) for y in range(30,1100,38))+'</g><rect width="1920" height="1080" fill="#efe9dc" opacity=".62"/>'
b+=f'<text x="960" y="150" {T} font-size="78" fill="#1b191a">MATTHEW 2:16</text><path d="M640,176 h640" stroke="#1b191a" stroke-width="7"/><rect x="556" y="314" width="478" height="46" fill="#ffe22e"/>'
for k,l in enumerate(["Then Herod, when he saw that he was mocked by the wise men,","was exceedingly angry, and sent out,","and killed all the male children who were in Bethlehem","and in all the surrounding countryside, from two years old and under,","according to the exact time which he had learned from the wise men."]): b+=f'<text x="960" y="{236+k*56}" text-anchor="middle" font-family="Montserrat" font-weight="600" font-size="36" fill="#1b191a">{l}</text>'
b+=I("ch-mourners-crowd-01",960,1130,560)+'<rect width="1920" height="1080" fill="url(#vg)"/>'; page(4,b)
