# ebced / mod19 aday kuralları: eşitlik sayısı + fark adresleri
from ortak import *
import unicodedata
B={'ا':1,'ب':2,'ج':3,'د':4,'ه':5,'و':6,'ز':7,'ح':8,'ط':9,'ي':10,'ك':20,'ل':30,'م':40,'ن':50,'س':60,'ع':70,'ف':80,'ص':90,'ق':100,'ر':200,'ش':300,'ت':400,'ث':500,'خ':600,'ذ':700,'ض':800,'ظ':900,'غ':1000}
import itertools
for hamza,waw,ya,ta,maks,wasl in itertools.product([1,0],[6,1,0],[10,1,0],[400,5],[10,1],[1,0]):
  T=dict(B); T['ء']=hamza; T['أ']=1; T['إ']=1; T['ؤ']=waw; T['ئ']=ya; T['ة']=ta; T['ى']=maks; T['ٱ']=wasl
  f=lambda s,n,a: sum(T.get(c,0) for c in a['ar'])
  fark=[f"{s}:{n}" for s,n,a in AY if f(s,n,a)!=a['ebced']]
  if len(fark)<200: print(hamza,waw,ya,ta,maks,wasl,len(AY)-len(fark),fark[:20])
rapor('mod19 = ebced%19 (alan)', lambda s,n,a: a['ebced']%19,'mod19')
