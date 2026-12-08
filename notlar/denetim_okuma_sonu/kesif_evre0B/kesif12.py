# bağlam -> gözlenen KOD KÜMESİ (sayı yok) + belirsiz bağlamlar için en çok 3 örnek adres
from ortak import *
from birim import birimler
import sys
def sinif(c):
  return c if c in 'اوىيٱأإؤئء' else 'K'
G={}; ORN={}
for s,n,a in AY:
  B=birimler(a['ar_saf']); R=a['ritim_kod']
  for i,(h,m,tok) in enumerate(B):
    m2=''.join(x for x in m if x not in 'ۭۢ')
    f=(sinif(h),m2)
    G.setdefault(f,set()).add(R[i]); ORN.setdefault((f,R[i]),[]).append(f"{s}:{n}#{i}")
for f in sorted(G):
  kod=G[f]
  print(f[0],' '.join('%04X'%ord(c) for c in f[1]) or '-', sorted(kod), {k:ORN[(f,k)][:2] for k in kod} if len(kod)>1 else ORN[(f,list(kod)[0])][:1])
