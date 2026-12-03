import re,sys
NN=sys.argv[1]
t=open('/home/claude/b%s/say2.txt'%NN,encoding='utf-8').read()
d={}
for b in re.split(r'^(?=### )',t,flags=re.M)[1:]:
    h=b.split('\n',1)[0][4:].strip(); m=re.search(r'^ayet: (\d+)',b,re.M)
    if m: d[h]=int(m.group(1))
mb=open('/home/claude/b%s/yap/metin_body.py'%NN,encoding='utf-8').read()
cit=set(re.findall(r"say\('(say 8:\d+ \d+-\d+)'",mb))
def P(k): m=re.match(r'say 8:(\d+) (\d+)-(\d+)$',k); return (int(m.group(1)),int(m.group(2)),int(m.group(3))) if m else None
out=[]
for k,c in d.items():
    p=P(k)
    if not p or p[2]-p[1]+1<3 or c<2: continue
    cov=[P(x) for x in cit if P(x)[0]==p[0] and P(x)[1]<=p[1] and P(x)[2]>=p[2]]
    if not cov: continue
    nar=min(cov,key=lambda q:q[2]-q[1]); nk='say 8:%d %d-%d'%nar
    if c>d[nk]: out.append((p,k,c))
out.sort()
print(', '.join("'%s' (%d ayet)"%(k,c) for p,k,c in out))
