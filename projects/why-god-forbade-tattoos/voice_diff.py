"""Where the listener heard something else than the script (numbers are fine). Uses build/heard.pkl"""
import pickle,json,hashlib,re,difflib
C=pickle.load(open("build/heard.pkl","rb")); A=json.load(open("build/lines.json",encoding="utf8")); nz=lambda w:re.sub(r"[^a-z0-9]","",w.lower())
for k,a in enumerate(A):
    s=C[hashlib.md5(open(f"voice/act{k+1}.wav","rb").read()).hexdigest()]; P=[w for l in a["lines"] for w in l["text"].split() if nz(w)]; Q=[w.word for g in s for w in g.words]
    for op in difflib.SequenceMatcher(None,[nz(w) for w in P],[nz(w) for w in Q],autojunk=False).get_opcodes():
        if op[0]!="equal" and op[2]-op[1]!=op[4]-op[3]: print(k+1,op[0],"SCRIPT:"," ".join(P[max(0,op[1]-2):op[2]+2]),"| HEARD:"," ".join(x.strip() for x in Q[max(0,op[3]-2):op[4]+2]))
