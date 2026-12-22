import random,math
random.seed(4)
def star(n,h): return "".join(f'<circle cx="{random.randint(0,1920)}" cy="{random.randint(0,h)}" r="{random.choice([1,1.4,2,2.8])}" fill="#dfe9ff" opacity="{random.uniform(.25,.9):.2f}"/>' for _ in range(n))
def dust(cx,cy,r,n=46): 
    o=""
    for _ in range(n):
        a,q=random.uniform(0,6.28),r*random.random()**.6
        o+=f'<circle cx="{cx+q*math.cos(a):.0f}" cy="{cy+q*.75*math.sin(a):.0f}" r="{random.uniform(1.5,5):.1f}" fill="#ffd68a" opacity="{random.uniform(.25,.95):.2f}"/>'
    return o
DEF='''<defs>
<radialGradient id="glow"><stop offset="0" stop-color="#fff3c4"/><stop offset=".18" stop-color="#ffc85a" stop-opacity=".95"/><stop offset=".5" stop-color="#f08a24" stop-opacity=".45"/><stop offset="1" stop-color="#e0701a" stop-opacity="0"/></radialGradient>
<linearGradient id="fl" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff7a18"/><stop offset=".5" stop-color="#ffc13d"/><stop offset="1" stop-color="#fff7d6"/></linearGradient>
<filter id="b6"><feGaussianBlur stdDeviation="6"/></filter><filter id="b14"><feGaussianBlur stdDeviation="14"/></filter><filter id="b40"><feGaussianBlur stdDeviation="40"/></filter>
<radialGradient id="vg" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#02030a" stop-opacity=".85"/></radialGradient></defs>'''
def flame(x,y,s): return f'<g transform="translate({x},{y}) scale({s})"><path d="M0,0 C-34,-10 -40,-52 -16,-84 C-10,-62 0,-66 2,-126 C30,-96 48,-52 30,-18 C24,-6 12,0 0,0Z" fill="url(#fl)"/><path d="M2,-4 C-14,-12 -14,-34 0,-54 C14,-34 20,-14 2,-4Z" fill="#fffbe6"/></g>'
TXT='font-family="Lilita One,Arial Black,Impact" text-anchor="middle"'
def word(x,y,t,size,fill): return f'<text x="{x}" y="{y}" {TXT} font-size="{size}" fill="{fill}" stroke="#05060f" stroke-width="{size*.13:.0f}" paint-order="stroke" stroke-linejoin="round">{t}</text>'
# the serpent shadow: a tapering body + hooded head with an open jaw
def serpent(pts,w0,w1,fill,op=1,blur=""):
    L=[];R=[];n=70;P=[]
    k=len(pts)-1
    for i in range(n+1):
        t=i/n*k;j=min(int(t),k-1);u=t-j
        p0,p1,p2,p3=pts[max(j-1,0)],pts[j],pts[j+1],pts[min(j+2,k)]
        f=lambda a,b,c,d:.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)
        P.append((f(p0[0],p1[0],p2[0],p3[0]),f(p0[1],p1[1],p2[1],p3[1])))
    for i,(x,y) in enumerate(P):
        a=P[max(i-1,0)];b=P[min(i+1,n)];dx,dy=b[0]-a[0],b[1]-a[1];m=math.hypot(dx,dy) or 1
        w=(w0+(w1-w0)*(i/n)**.8)/2;L.append((x-dy/m*w,y+dx/m*w));R.append((x+dy/m*w,y-dx/m*w))
    d="M"+" L".join(f"{x:.0f},{y:.0f}" for x,y in L+R[::-1])+"Z"
    return f'<path d="{d}" fill="{fill}" opacity="{op}" {blur}/>'
def head(x,y,s,rot,fill): return f'''<g transform="translate({x},{y}) rotate({rot}) scale({s})">
<path d="M-150,-70 C-90,-150 60,-150 150,-86 C220,-60 280,-30 318,4 C250,2 210,14 168,30 L150,64 L136,34 C96,44 60,50 40,56 C90,84 150,100 226,104 L206,66 L240,98 C262,102 280,104 292,112 C200,170 40,176 -60,130 C-120,110 -170,40 -150,-70Z" fill="{fill}"/>
<path d="M60,-60 C96,-78 134,-66 152,-42 C120,-34 86,-36 60,-60Z" fill="#ff5a1f"/><path d="M60,-60 C96,-78 134,-66 152,-42 C120,-34 86,-36 60,-60Z" fill="#ffb347" filter="url(#b6)" opacity=".8"/><ellipse cx="112" cy="-54" rx="5" ry="14" fill="#1a0502"/></g>'''
def page(name,body): open(name,"w",encoding="utf8").write(f'<!doctype html><html><head><meta charset="utf8"><link href="https://fonts.googleapis.com/css2?family=Lilita+One&display=block" rel="stylesheet"><style>html,body{{margin:0;background:#000}}</style></head><body><svg width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">{DEF}{body}<rect width="1920" height="1080" fill="url(#vg)"/></svg></body></html>')
OUT='stroke="#070914" stroke-width="9" stroke-linejoin="round"'
# ---------- 1. the shadow over the cradle
wall='<rect width="1920" height="1080" fill="#141a3a"/>'+"".join(f'<rect x="{i*160}" y="0" width="156" height="820" fill="{["#1b2450","#18204a","#1e2856"][i%3]}"/>' for i in range(12))
body=wall+'<ellipse cx="960" cy="640" rx="1000" ry="640" fill="url(#glow)" opacity=".75"/>'
body+=serpent([(1980,900),(1650,720),(1500,420),(1220,210),(860,180),(640,300)],300,190,"#0a0d22",.96)+head(560,350,1.25,62,"#0a0d22").replace("scale(1.25)","scale(1.25,-1.25)")
body+='<path d="M0,830 L1920,800 L1920,1080 L0,1080Z" fill="#2a1a12"/><ellipse cx="960" cy="900" rx="760" ry="130" fill="#c8741f" opacity=".55" filter="url(#b40)"/>'
body+="".join(f'<path d="M{960+x},{y} q{random.randint(-40,40)},-18 {random.randint(40,90)},-6" stroke="#e8a94a" stroke-width="5" fill="none" opacity=".7"/>' for x,y in [(random.randint(-420,380),random.randint(880,970)) for _ in range(46)])
man=f'<ellipse cx="960" cy="742" rx="330" ry="210" fill="url(#glow)"/><g {OUT}><path d="M790,900 L850,760 M1130,900 L1070,760" stroke-width="26"/><path d="M790,900 L850,760 M1130,900 L1070,760" stroke="#7a4a22" stroke-width="12"/><path d="M745,722 L1175,722 L1110,838 L810,838Z" fill="#8a5426"/><path d="M757,752 L1163,752 M778,792 L1142,792" stroke="#4d2c12" stroke-width="6"/><path d="M760,724 C800,680 860,700 900,676 C960,650 1040,668 1080,690 C1120,694 1150,706 1164,724Z" fill="#f2bf55"/><path d="M862,712 C850,640 930,612 990,640 C1060,634 1090,676 1076,716 C1010,738 920,736 862,712Z" fill="#fffaf0"/><circle cx="908" cy="664" r="37" fill="#ffe9cf"/><path d="M893,668 q8,7 15,0 M912,668 q8,7 14,0" stroke-width="4" fill="none"/><path d="M946,652 C990,662 1030,684 1068,700 M940,690 C980,690 1010,704 1030,722" stroke="#d6cbb8" stroke-width="6" fill="none"/></g>'
body+=man+dust(960,640,520)+'<path d="M-40,-40 L150,-40 L210,1120 L-40,1120Z M1770,-40 L1960,-40 L1960,1120 L1700,1120Z" fill="#05060f" filter="url(#b14)"/><path d="M-40,-40 L1960,-40 L1960,70 L-40,120Z" fill="#05060f" filter="url(#b14)"/>'
page("1.html",body)
# ---------- 2. Egypt: a basket on the black river
body='<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c1033"/><stop offset=".7" stop-color="#3b2a63"/><stop offset="1" stop-color="#a4503f"/></linearGradient><rect width="1920" height="720" fill="url(#sk)"/>'+star(150,430)
body+='<circle cx="1500" cy="210" r="86" fill="#f4e6c8"/><circle cx="1500" cy="210" r="180" fill="#f4e6c8" opacity=".12" filter="url(#b14)"/><path d="M60,650 L420,250 L780,650Z" fill="#241c49"/><path d="M420,250 L780,650 L520,650Z" fill="#191339"/><path d="M560,650 L800,400 L1040,650Z" fill="#2b2153"/><path d="M800,400 L1040,650 L880,650Z" fill="#1d163f"/>'
body+='<rect y="640" width="1920" height="440" fill="#0f2a44"/>'+"".join(f'<path d="M{x},{y} q60,-14 120,0 t120,0" stroke="#2f6a86" stroke-width="{4+(y-650)/90:.0f}" fill="none" opacity="{random.uniform(.25,.7):.2f}"/>' for x,y in [(random.randint(-100,1850),random.randint(665,1060)) for _ in range(75)])
body+=serpent([(2050,560),(1760,470),(1560,560),(1500,700),(1390,760),(1290,690),(1240,560)],250,150,"#070a1a",.97)+head(1215,470,1.0,150,"#070a1a").replace("scale(1.0)","scale(1.0,-1.0)")
body+='<ellipse cx="700" cy="830" rx="470" ry="250" fill="url(#glow)" opacity=".95"/>'+"".join(f'<path d="M{700+dx-w},{y} h{2*w}" stroke="#ffd27a" stroke-width="7" stroke-linecap="round" opacity="{o}"/>' for dx,y,w,o in [(0,940,150,.9),(20,966,110,.75),(-20,992,80,.6),(10,1018,48,.45)])
body+=f'<g {OUT}><path d="M520,800 C530,920 610,935 700,935 C790,935 870,920 880,800 C780,836 620,836 520,800Z" fill="#a8672c"/><path d="M534,846 C640,876 760,876 866,846 M556,888 C650,912 750,912 844,888" stroke="#5e3513" stroke-width="7" fill="none"/><path d="M520,800 C560,762 840,762 880,800 C800,838 600,838 520,800Z" fill="#fff0c9"/><circle cx="640" cy="786" r="30" fill="#ffe9cf"/><path d="M628,790 q6,6 12,0 M644,790 q6,6 12,0" stroke-width="4" fill="none"/><path d="M664,772 C730,752 800,768 836,798 C780,818 720,818 668,808Z" fill="#fffaf0" stroke-width="7"/></g>'+dust(700,760,330,34)
reed=lambda x,h,l:f'<path d="M{x},1120 C{x+l*.3},{1120-h*.5} {x+l*.6},{1120-h*.8} {x+l},{1120-h}" stroke="#04060f" stroke-width="20" fill="none" stroke-linecap="round"/><ellipse cx="{x+l}" cy="{1120-h}" rx="17" ry="62" fill="#04060f" transform="rotate({l/6} {x+l} {1120-h})"/>'
body+='<g filter="url(#b6)">'+"".join(reed(x,random.randint(420,820),random.randint(-70,90)) for x in [10,60,120,185,250,1650,1715,1780,1840,1900])+'</g>'
page("2.html",body)
# ---------- 3. the family carries the flame; the hill is the serpent
body='<linearGradient id="s3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0e2b"/><stop offset=".55" stop-color="#2a2358"/><stop offset="1" stop-color="#7a3a44"/></linearGradient><rect width="1920" height="1080" fill="url(#s3)"/>'+star(170,560)
body+='<path d="M0,760 C300,640 520,720 800,660 C1100,600 1400,720 1920,620 L1920,1080 L0,1080Z" fill="#1c1a45"/>'
fx,fy=1236,452
body+=f'<ellipse cx="{fx}" cy="{fy}" rx="760" ry="560" fill="url(#glow)" opacity=".85"/>'
body+=serpent([(-260,980),(120,900),(520,790),(960,742),(1360,790),(1640,900),(1700,1010)],330,300,"#080b1c",1)
body+='<path d="M-20,900 C300,800 620,700 960,690 C1300,690 1560,760 1760,900 C1800,960 1900,1000 1940,1080 L-20,1080Z" fill="#080b1c"/>'
body+="".join(f'<path d="M{x},{y} q26,-24 54,-4 q-26,20 -54,4Z" fill="#1a2046" opacity=".8"/>' for x,y in [(110+k*86+(r%2)*43, 815+r*48-int(120*(1-((110+k*86-960)/960)**2))+120) for r in range(4) for k in range(17)] if y>770)
body+='<g transform="translate(1690,900)"><path d="M-150,-110 C-60,-190 110,-160 210,-60 C250,-10 250,60 200,90 C90,150 -80,140 -150,90Z" fill="#080b1c"/><path d="M20,-42 C64,-74 124,-58 150,-20 C104,-6 52,-8 20,-42Z" fill="#ff5a1f"/><path d="M20,-42 C64,-74 124,-58 150,-20 C104,-6 52,-8 20,-42Z" fill="#ffb347" filter="url(#b6)" opacity=".85"/><ellipse cx="88" cy="-40" rx="6" ry="17" fill="#1a0502"/></g>'
def man(x,y,h,col,face,hold=0,staff=0,veil=0,pass_=0):
    k=h/200
    o=f'<g transform="translate({x},{y}) scale({k*face},{k})" stroke="#070914" stroke-width="{6/k:.1f}" stroke-linejoin="round" stroke-linecap="round">'
    if staff:o+='<path d="M-52,4 L-46,-168" stroke-width="14"/><path d="M-52,4 L-46,-168" stroke="#a8713a" stroke-width="6"/>'
    o+='<path d="M-34,-4 C-44,-60 -38,-120 -20,-146 L22,-146 C36,-118 42,-60 46,-2 C20,6 -12,6 -34,-4Z" fill="#fffaf0"/><path d="M-34,-4 C-44,-60 -38,-120 -20,-146 L-4,-146 C-16,-100 -14,-50 -8,2 C-18,2 -28,0 -34,-4Z" fill="#cfc2b4" stroke="none"/>'
    o+=f'<path d="M-24,-142 C-8,-120 20,-96 42,-84 L40,-58 C10,-72 -16,-92 -30,-112Z" fill="{col}"/>'
    o+='<circle cx="4" cy="-170" r="25" fill="#ffe9cf"/>'
    o+=(f'<path d="M-24,-128 C-34,-190 -8,-204 8,-200 C22,-198 28,-188 26,-180 C10,-186 0,-176 -2,-150 C-6,-138 -16,-130 -24,-128Z" fill="{col}"/>' if veil else '<path d="M-22,-176 C-22,-200 18,-206 28,-182 C10,-188 -6,-182 -10,-166Z" fill="#5b4a3f"/><path d="M8,-152 C20,-150 28,-158 29,-166 C34,-148 24,-134 10,-136Z" fill="#5b4a3f"/>')
    if hold:o+='<path d="M14,-130 C34,-122 52,-124 74,-134" stroke-width="22"/><path d="M14,-130 C34,-122 52,-124 74,-134" stroke="#fffaf0" stroke-width="12"/>'
    return o+'</g>'
body+=man(250,858,150,"#6d5a8c",1,staff=1)+man(470,800,170,"#7a5a3a",1)+man(700,752,188,"#8c5a4a",1,veil=1)+man(905,722,205,"#c98a2b",1,staff=1)
body+=man(1110,712,235,"#0d5c63",1,hold=1)+man(1376,716,235,"#5a7fb0",-1,hold=1,veil=1)
body+=f'<g transform="translate({fx},568)" {OUT}><path d="M-52,-6 C-52,-22 36,-26 58,-22 C52,6 28,18 0,18 C-30,18 -48,8 -52,-6Z" fill="#b5652b"/></g>'+flame(fx+44,556,.95)+f'<circle cx="{fx+44}" cy="500" r="190" fill="url(#glow)" opacity=".75"/>'+flame(fx+44,556,.95)+dust(fx,420,430,60)
body+=word(560,250,"KEEP IT",120,"#ffffff")+word(560,390,"BURNING",150,"#ffc13d")
page("3.html",body)
