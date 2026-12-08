# fHz / sesli ilişkisi: tek tek 8 ayette ham alanlar ve ln(fHz/600)/ln(4.33) (istatistik değil, kayıt başına değer)
from ortak import *
import math
for s,n,a in AY:
  if (s,n) in [(2,1),(2,3),(2,4),(112,1),(112,2),(114,6),(3,2),(108,1)]:
    r=math.log(a['fHz']/600)/math.log(4.33)
    print(s,n,a['harf'],a['sesli'],a['fHz'],round(r,4), round(a['sesli']/a['harf'],4), round(a['sesli']/(a['harf']+a['sesli']),4), len(a['ar']), a['ar'])
