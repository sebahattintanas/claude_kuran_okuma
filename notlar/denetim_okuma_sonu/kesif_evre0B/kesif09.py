# ritim_kod uzunluğu = hangi harf kümesinin sayısı? (eşitlik sayısı + adres) ; mora/med kuralı
from ortak import *
import unicodedata
Lo=lambda c: unicodedata.category(c)=='Lo'
for ad,f in [('Lo',lambda c:Lo(c)),('Lo-tatvil',lambda c:Lo(c) and c!='ـ'),('Lo+0640',lambda c:Lo(c) or c=='ـ'),('Lo+06E5E6',lambda c:Lo(c) or c in 'ۥۦ'),('Lo+0640+06E5E6',lambda c:Lo(c) or c in 'ـۥۦ')]:
  rapor('len '+ad, lambda s,n,a: sum(f(c) for c in a['ar_saf']), None) if False else None
  fark=[f"{s}:{n}" for s,n,a in AY if sum(f(c) for c in a['ar_saf'])!=len(a['ritim_kod'])]
  print(ad,len(AY)-len(fark),fark[:10])
print('ritim kod alfabesi:',sorted({c for s,n,a in AY for c in a['ritim_kod']}))
M={'1':1,'2':2,'A':2,'B':4,'C':6}
rapor('mora', lambda s,n,a: sum(M[c] for c in a['ritim_kod']),'mora')
rapor('med', lambda s,n,a: round(sum(M[c] for c in a['ritim_kod'] if c in 'ABC')/sum(M[c] for c in a['ritim_kod']),4),'med_yuku_waqf')
