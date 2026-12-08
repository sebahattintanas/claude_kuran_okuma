# ar_saf eski kural adayı: eşitlik sayısı + fark adresleri
from ortak import *
import re
ISARET=''.join(chr(c) for c in range(0x6D6,0x6EE))
def eski(s,n,a):
  if n!=1 or s in (1,9): return a['ar']
  t=' '.join(a['ar'].split(' ')[4:])
  t=re.sub('.[۟۠]','',t)
  t=t.replace('ـٔ','')
  t=re.sub('['+ISARET+']','',t)
  return ' '.join(x for x in t.split(' ') if x)
rapor('ar_saf eski', eski,'ar_saf')
