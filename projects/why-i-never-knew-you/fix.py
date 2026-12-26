s=open("shots.py",encoding="utf8").read(); L=s.split("\n"); miss=[]
def sub(n,a,b):
    for i,l in enumerate(L):
        if l.startswith(f"A({n},") or l.startswith(f"VV({n},"):
            if a not in l: miss.append((n,a))
            L[i]=l.replace(a,b); return
    miss.append(n)
def new(n,l,after=False):
    for i,x in enumerate(L):
        if x.startswith(f"A({n},"):
            if after: L.insert(i+1,l)
            else: L[i]=l
            return
    miss.append(n)
sub(12,'120, "k"','120, "w"'); sub(34,'960, 180, 230','960, 240, 200'); sub(61,'960, 250, 270','960, 330, 230'); sub(61,'cam=[tk(0, 960, 540, 1.0), tk(":small", 960, 620, 1.2, .8)]','cam=[tk(0, 960, 540, 1.0), tk(":small", 960, 560, 1.1, .8)]')
sub(35,'[16, 18]','[17, 19]'); sub(58,'[13, 15]','[14, 16]'); sub(139,'[9, 11]','[8, 10]'); sub(68,'50 60 5','50 50 5'); sub(68,'960, 170, 95','960, 130, 95'); sub(71,', dict(t="?", to=1, at=":him")',''); sub(71,', "pop@:him"','')
sub(88,'26 74 3','26 64 3'); sub(88,'74, 74, 3','74, 64, 3'); sub(88,'480, 190','480, 130'); sub(88,'1380, 190','1380, 130')
new(48,'A(48, "figure", "wonder", "twelve sent out with power to heal, and Judas was one of them", "sermon-hill", L=[F("three-men", x, 1060, 480, "up", d) for x, d in ((270, .1), (730, .3), (1190, .5), (1650, .7))], X=[dict(k="rank", label="SENT OUT", text="THE TWELVE", x=960, y=220, s=130, at=":twelve")], cam=[tk(0, 960, 540, 1.0), tk(":Judas", 1650, 640, 1.5, .9)], blur=1, sfx=["crowd_shout", "why_shadow@:Judas"])')
sub(109,'ST(960, 170','ST(960, 860'); sub(127,'74 44 5','87 34 4'); sub(128,'960, 170, 130, ":only", c="k"','960, 760, 150, ":only", c="w"'); sub(144,'HO("IT IS ONE", 960, 900, 170, ":because", fill=":is", c="y", c2="w")','SL(("IT IS ONE", ":because", dict(s=190, c="y")), x=960, y=860, st=1)'); sub(147,'y=170','y=850')
new(152,'B(152, ":law", "longshadow", figs=[fig("bleeding-woman", 40, 46, 4)], sfx=["whoosh_soft"])',1)
new(154,'B(154, ":touches", "figure", "narrow-street", L=[F("jesus-walk", 1230, 1070, 860), F("bleeding-woman", 640, 1070, 560)], cam=[tk(0, 960, 540, 1.0), tk(":edge", 960, 720, 1.7, .9)], blur=2, sfx=["magic@:touches"])',1)
sub(155,'fig("jesus-walk", 40, 70, 3), fig("bleeding-woman", 72, 40, 3, flip=True)','fig("jesus-walk", 62, 70, 3), fig("bleeding-woman", 30, 40, 3)')
sub(164,'96, "k", ":twelve"','96, "w", ":twelve"'); sub(164,'96, "k", ":shame"','96, "w", ":shame"')
new(169,'B(169, ":calls", "truth", "narrow-street", kind="says", x=960, y=230, s=110, L=[F("daughter", 960, 1070, 620)], blur=4, sfx=["stamp@:calls"])',1)
sub(172,'50 50 8','50 42 8'); sub(172,'fs=230, ty=200','fs=190, ty=270')
sub(174,'[dict(t="PROPHECIES", at=":They"), dict(t="THEIR BEST", at=":best"), dict(t="HIM", at=":truth+.4"), dict(t="THE TRUTH", at=":truth")]','[dict(t="THEIR BEST", at=":best"), dict(t="HIM", at=":truth+.4"), dict(t="THE TRUTH", at=":truth")]')
sub(176,'b=sc("last-door", fig("door-line", 50, 80, 0))','b=sc("last-door")'); sub(189,'50 58 5','50 46 5'); sub(189,'y=150','y=120')
sub(229,'1470, 420, 120','1330, 500, 85'); sub(245,'fs=190, ty=170','fs=170, ty=240'); sub(245,'50 60 5','50 54 5')
sub(261,'"viewer-walk 34 46 6"','""'); sub(261,'fig("viewer-walk", 40, 50, 4), fig("jesus-hug", 66, 58, 4)','fig("viewer-walk", 43, 46, 4), fig("jesus-hug", 57, 56, 4)')
new(273,'A(273, "figure", "curious", "what did you put in your suitcase and is it still there: it is empty now", "lineup", L=[F("suitcase-empty", 1300, 1000, 480, idle="none"), F("viewer", 420, 1080, 600)], X=[HA("is it still there?", 1000, 230, 130, ":still", c="k")], cam=[tk(0, 960, 540, 1.0), tk(":still", 1200, 680, 1.25, .8)], blur=3, sfx=["why_note2@:still"])')
sub(274,'t="LORD, REMEMBER ME", fs=190','t="LORD,\\nREMEMBER ME", fs=230')
open("shots.py","w",encoding="utf8",newline="\n").write("\n".join(L)); print("missed",miss)
