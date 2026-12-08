# fasila_tipi: değer TİPLERİ ve (ritim son 1/2 kodu) -> değer kümesi (sayı yok); belirsizse 2 adres
from ortak import *
print('tipler:',sorted({a['fasila_tipi'] for s,n,a in AY}, key=str))
for k in (1,2,3):
  G={}
  for s,n,a in AY:
    G.setdefault(a['ritim_kod'][-k:],{}).setdefault(a['fasila_tipi'],[]).append(f"{s}:{n}")
  amb={x:{t:v[:2] for t,v in G[x].items()} for x in G if len(G[x])>1}
  print('son',k,'kod -> belirsiz bağlam sayısı (tip sayısı):',len(amb)); 
  if k==1: print({x:sorted(G[x]) for x in G})
  if k<=2: 
    for x in sorted(amb)[:30]: print('  ',x,amb[x])
