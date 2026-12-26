import sys
R={}
exec(open("repl.txt",encoding="utf8").read())   # R[line start] = new line
s=open("shots.py",encoding="utf8").read().split("\n"); out=[]
for l in s:
    k=next((k for k in R if l.startswith(k)),None)
    if k: l=R.pop(k)
    if l is not None: out.append(l)
print("not found:",list(R)); open("shots.py","w",encoding="utf8",newline="\n").write("\n".join(out))
