# ritim_kod uzunluğu hizalama adayları: eşitlik sayısı + ilk adresler
from ortak import *
from birim import birimler
import unicodedata
Lo=lambda c: unicodedata.category(c)=='Lo'
for ad,h,atla in [('Lo atla DF E0',Lo,'۟۠'),('Lo atla DF',Lo,'۟'),('Lo+E5E6 atla DFE0',lambda c:Lo(c) or c in 'ۥۦ','۟۠'),('Lo-0640 atla',lambda c:Lo(c) and c!='ـ','۟۠')]:
  fark=[f"{s}:{n}" for s,n,a in AY if len(birimler(a['ar_saf'],h,atla))!=len(a['ritim_kod'])]
  print(ad,len(AY)-len(fark),fark[:12])
