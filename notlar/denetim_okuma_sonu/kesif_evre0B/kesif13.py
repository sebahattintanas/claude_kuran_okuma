# belirsiz bağlamlarda genişletilmiş özellik -> KOD KÜMESİ (sayı yok), belirsizse 2 örnek adres
from ortak import *
from birim import birimler
import sys
def sinif(c): return c if c in 'اوىيٱأإؤئء' else 'K'
def temiz(m): return ''.join(x for x in m if x not in 'ۭۢ')
def hx(m): return ' '.join('%04X'%ord(c) for c in m) or '-'
hedef=(sys.argv[1], sys.argv[2])  # sinif, isaret kodu ('-' bos)
G={}; ORN={}
for s,n,a in AY:
  B=birimler(a['ar_saf']); R=a['ritim_kod']
  for i,(h,m,tok) in enumerate(B):
    if (sinif(h),hx(temiz(m)))!=hedef: continue
    son=i==len(B)-1; tson= son or B[i+1][2]!=tok
    onc=hx(temiz(B[i-1][1]))[-4:] if i else 'BAS'
    sonr=(sinif(B[i+1][0]),hx(temiz(B[i+1][1]))) if not son else ('SON',)
    f=(('son' if son else ('tson' if tson else 'ic')), 'onc='+onc, 'snr='+str(sonr) if len(sys.argv)>3 else '')
    G.setdefault(f,set()).add(R[i]); ORN.setdefault((f,R[i]),[]).append(f"{s}:{n}#{i}")
for f in sorted(G):
  k=G[f]; print(f, sorted(k), {x:ORN[(f,x)][:2] for x in k} if len(k)>1 else '')
