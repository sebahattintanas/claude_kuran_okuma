# medd (0653) içeren birimler: (konum, sonraki birim tipi) -> KOD KÜMESİ, belirsizse 2 adres (sayı yok)
from ortak import *
from birim import birimler
def hx(m): return ' '.join('%04X'%ord(c) for c in m if c not in 'َُِۭۢ') or '-'
def sinif(c): return 'H' if c in 'ءأإؤئ' else ('K' if c not in 'اوىيٱ' else c)
G={}
for s,n,a in AY:
  B=birimler(a['ar_saf']); R=a['ritim_kod']
  for i,(h,m,t) in enumerate(B):
    if 'ٓ' not in m: continue
    son=i==len(B)-1; tson=son or B[i+1][2]!=t
    nx=B[i+1] if not son else None
    sonr=('SON',) if son else (sinif(nx[0]), hx(nx[1]))
    sonra_hemze_ayni_birim='0640 0654' in hx(m.split('ٓ',1)[1])
    k=('carrier='+('K' if h not in 'اوىي' else h), 'son' if son else ('tson' if tson else 'ic'), sonr, 'birimde_hemze' if sonra_hemze_ayni_birim else '')
    G.setdefault(k,{}).setdefault(R[i],[]).append(f"{s}:{n}#{i}")
for k in sorted(G):
  v=G[k]; print(k, sorted(v), {x:v[x][:2] for x in v} if len(v)>1 else '')
