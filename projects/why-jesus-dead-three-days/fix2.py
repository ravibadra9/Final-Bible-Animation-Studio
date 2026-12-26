import re
L=open("shots.py",encoding="utf8").read().split("\n")
def at(n,k="(A|VV)"): return next(i for i,l in enumerate(L) if re.match(rf"{k}\({n},",l))
def sub(n,*p,k="(A|VV)"):
    i=at(n,k)
    for a,b in p: assert a in L[i],(n,a); L[i]=L[i].replace(a,b)
sub(11,('c="w", v=12','c="w", v=26')); sub(14,('HA("one word!", 1500, 960, 110, ":One", c="w")','HA("one word!", 1600, 1000, 110, ":One", c="k")')); sub(18,('blur=5','cam="still", blur=5'))
sub(21,('":check"','":sent"'),k="B"); sub(26,('jesus-tomb 25 12 40','jesus-tomb 27 10 40'),('74, 36, 14','72, 28, 14')); sub(31,('go=":not"','go=":mistake"'),('"glass@:not", ','"glass@:mistake", '))
sub(54,('art("abraham-isaac")','art("abraham-mourn")'))
sub(74,('x=420, y=230','x=420, y=330')); sub(86,('x=1400, y=230','x=1400, y=340')); sub(98,('x=1400, y=230','x=1400, y=350')); sub(106,('x=960, y=200','x=960, y=290')); sub(112,('x=960, y=200','x=960, y=290'))
sub(88,('dict(t="the bad ones", to=1, at=":bad"), dict(t="the good ones", to=1, at=":good")','dict(t="punishment", to=0, at=":hell-.2"), dict(t="everybody waits", to=1, at=":mix")'),('"pop@:good", "pop@:bad"','"pop@:mix"'))
sub(90,('FIRE AND THIRST','THIRST')); sub(91,('sfx=','cam="still", sfx=')); sub(117,('tk(":holds", 1210','tk(":dead", 1210'),('"heartbeat@:holds"','"heartbeat@:dead"')); sub(121,('c="k", v=12','c="k", v=30'))
L[at(125)]='A(125, "figure", "funny", "you don\'t get those keys at the front door: we look at them closely", "sheol", L=[F("keys-two", 960, 1000, 640, idle="float")], X=[SG("NOT AT THE FRONT", 960, 150, 100, ":front", 0)], cam=[tk(0, 960, 540, 1.0), tk(":keys", 960, 640, 1.2, 1.2)], blur=2, sfx=["coin@:keys"])'
sub(119,('art("old-woman")','art("prophet")'),k="B"); sub(156,('":sunrise", c="w"','":lock", c="w"')); sub(162,("in the dark: night becomes day","in the dark: the sky turns black"))
sub(179,('sc("tomb-night", fig("soldiers-tomb", 50, 70))','sc("tomb-inside", fig("jesus-tomb", 50, 22, 36))')); sub(180,('sfx=','cam="still", sfx=')); sub(183,('560, 200, 130, ":saw", c="k"','960, 960, 130, ":saw", c="w"')); sub(186,('GI("SUNDAY", 340','GI("SUNDAY", 330'),('sfx=','cam="still", sfx='))
open("shots.py","w",encoding="utf8",newline="\n").write("\n".join(L))
