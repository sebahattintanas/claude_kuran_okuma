# ى birimleri: (önceki birim işaretleri, konum, sonraki birim) -> KOD KÜMESİ, belirsizse 2 adres (sayı yok)
from ortak import *
from birim import birimler
def hx(m): return ' '.join('%04X'%ord(c) for c in m if c not in 'ۭۢ') or '-'
G={}
for s,n,a in AY:
  B=birimler(a['ar_saf']); R=a['ritim_kod']
  for i,(h,m,t) in enumerate(B):
    if h!='ى' or m.strip('ۭۢ'): continue
    son=i==len(B)-1; tson=son or B[i+1][2]!=t
    k=('onc='+hx(B[i-1][1]), 'son' if son else ('tson' if tson else 'ic'), 'snr='+('SON' if son else B[i+1][0]+' '+hx(B[i+1][1])))
    G.setdefault(k,{}).setdefault(R[i],[]).append(f"{s}:{n}#{i}")
for k in sorted(G):
  v=G[k]; print(k, sorted(v), {x:v[x][:2] for x in v} if len(v)>1 else '')
