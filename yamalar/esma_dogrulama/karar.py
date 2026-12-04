# doğrulama kümesi (sûre 1, 9–32) esmâ el kararları — kapalı kural listesiyle; edim sınıfına BAKILMADAN.
# OTO: lemma / biçim kuralıyla mekanik karar; ELLE: /home/claude/edim/elle_*.txt dosyalarından (anahtar<TAB>değer<TAB>kural<TAB>not)
import json,collections,re,sys,glob
sys.path.insert(0,'/home/claude/calisma')
import esma_edim as m
D=json.load(open('/home/claude/calisma/defter.json',encoding='utf-8')); E=json.load(open('/home/claude/calisma/esma_kayit.json',encoding='utf-8'))
T=json.load(open('/home/claude/calisma/esma_ton.json',encoding='utf-8'))['tablo']
def ad(lem): return T.get(lem,{}).get('ad',lem)
def cogul(segs): return any(pos=='N' and re.search(r'\|(MP|FP|MD|FD)(\||$)',f) and 'PRON' not in f for _,pos,f in segs)
ELLE={}
for f in sorted(glob.glob('/home/claude/edim/elle_*.txt')):
    for l in open(f,encoding='utf-8'):
        if l.strip() and not l.startswith('#'):
            p=l.rstrip('\n').split('\t'); ELLE[p[0]]=(p[1],p[2],p[3] if len(p)>3 else '')
def oto(s,a,t,lem,ay,es):
    n=ad(lem); segs=ay[t]
    if cogul(segs) and n in ("mü'min",'velî','nasîr'): return ('degil','çoğul insan göndergeli')
    if cogul(segs): return None
    if n=='âhir': return ('degil',"'fi'l-âxira' emsali")
    if n in ("mü'min",'selâm','berr'): return ('degil','esmâ adı esmâ dışı göndergeyle')
    if n=='ehad': return ('degil','olumsuz nekre ehad' if any('NEG' in f.split('|') or 'PRO' in f.split('|') for w in range(max(1,t-6),t) for _,_,f in ay[w]) else 'esmâ adı esmâ dışı göndergeyle')
    laf1 = m.lafiz(ay.get(t-1,[])); laf2 = t-1 in es and m.lafiz(ay.get(t-2,[])); laf3 = t-1 in es and t-2 in es and m.lafiz(ay.get(t-3,[]))
    if (laf1 or laf2 or laf3) and n not in ('nûr','mübîn','kebîr','velî','nasîr','şehîd','vekîl','mevlâ','karîb'):
        w=t-1 if laf1 else (t-2 if laf2 else t-3)
        f=next(f for _,pos,f in ay[w] if m.kok(f)==m.KOK_LAFIZ)
        if 'NOM' in f.split('|'): return ('ilahi', "''ve'llâhu X' kuralı" if any(pos=='P' and re.search(r'LEM:و(\||$)',ff) for _,pos,ff in ay[w]) else 'lafzın haberi')
        if 'ACC' in f.split('|'): return ('ilahi', "'inne/enne' haberi")
        if any(pos=='P' and 'DET' in ff.split('|') for _,pos,ff in segs): return ('ilahi','lafzın sıfatı')
        return None
    if n=='rahmân': return ('ilahi','bağımsız ad, göndergesi Allah (aday 1019)')
    return None
def hepsi(SU):
    out=[]
    for r in D:
        s,a=r['k']
        if s not in SU: continue
        ay=m.W[(s,a)]; key='%d:%d'%(s,a); es=[x[0] for x in (r.get('esma') or [])]
        for t,lem in (r.get('esma') or []):
            k='%s:%d'%(key,t)
            if key in E and k in E[key].get('esma_el',{}): continue
            if k in ELLE: out.append((k,lem,ELLE[k][0],ELLE[k][1],'elle')); continue
            o=oto(s,a,t,lem,ay,es)
            out.append((k,lem,o[0],o[1],'oto') if o else (k,lem,None,None,None))
    return out
if __name__=='__main__':
    SU=set(int(x) for x in sys.argv[1].split(','))
    R=hepsi(SU); c=collections.Counter((x[4] or 'KALAN') for x in R); print(len(R),dict(c))
    if '--kalan' in sys.argv:
        for k,lem,v,ku,src in R:
            if src: continue
            s,a,t=map(int,k.split(':')); ay=m.W[(s,a)]
            ctx=' '.join(('['+''.join(x[0] for x in ay[w])+']') if w==t else ''.join(x[0] for x in ay[w]) for w in range(max(1,t-7),min(max(ay),t+2)+1))
            print('%s\t%s\t%s'%(k,ad(lem),ctx))
    if '--ozet' in sys.argv:
        print(collections.Counter((x[2],x[3]) for x in R if x[4]).most_common())
