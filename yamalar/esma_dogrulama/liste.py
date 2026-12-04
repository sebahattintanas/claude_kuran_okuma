import json,collections,re,sys
sys.path.insert(0,'/home/claude/calisma')
import esma_edim as m
D=json.load(open('/home/claude/calisma/defter.json',encoding='utf-8')); E=json.load(open('/home/claude/calisma/esma_kayit.json',encoding='utf-8'))
T=json.load(open('/home/claude/calisma/esma_ton.json',encoding='utf-8'))['tablo']
SU=set(int(x) for x in sys.argv[1].split(','))
def cogul(segs): return any(pos=='N' and re.search(r'\|(MP|FP|MD|FD)(\||$)',f) and 'PRON' not in f for _,pos,f in segs)
n=0
for r in D:
    s,a=r['k']
    if s not in SU: continue
    ay=m.W[(s,a)]; key='%d:%d'%(s,a)
    es=[x[0] for x in (r.get('esma') or [])]
    for t,lem in (r.get('esma') or []):
        if key in E and '%s:%d'%(key,t) in E[key].get('esma_el',{}): continue
        n+=1
        laf_bitisik = m.lafiz(ay.get(t-1,[])) or (t-1 in es and m.lafiz(ay.get(t-2,[]))) or (t-1 in es and t-2 in es and m.lafiz(ay.get(t-3,[])))
        etk='ÇOĞUL' if cogul(ay[t]) else ('LAFZA BİTİŞİK' if laf_bitisik else '')
        if '--hepsi' not in sys.argv and etk: continue
        ctx=' '.join(('['+''.join(x[0] for x in ay[w])+']') if w==t else ''.join(x[0] for x in ay[w]) for w in range(max(1,t-7),min(max(ay),t+3)+1))
        print('%s:%d %s %s | %s'%(key,t,T.get(lem,{}).get('ad',lem),etk,ctx))
print('toplam kararsız',n)
