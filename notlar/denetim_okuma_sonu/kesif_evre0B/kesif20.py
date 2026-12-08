# sûre alanları aday kuralları: yalnız eşitlik sayısı (x/114) + fark adresleri; ortalama değerleri BASILMAZ
from ortak import *
import math, unicodedata
S=V['sureler']
def r(ad,f,alan):
  fark=[s['no'] for s in S if f(s)!=s[alan]]; print(ad,114-len(fark),'/ 114',fark[:15])
r('harf_top=sum harf', lambda s: sum(a['harf'] for a in s['ayetler']),'harf_top')
r('satir_tam=harf_top//43', lambda s: s['harf_top']//43,'satir_tam')
r('satir_artik=harf_top%43', lambda s: s['harf_top']%43,'satir_artik')
for ad,g in [('round(mean)',lambda xs: round(sum(xs)/len(xs))),('int(mean)',lambda xs: int(sum(xs)/len(xs))),('int(mean+.5)',lambda xs:int(sum(xs)/len(xs)+0.5))]:
  r('fHz_ort '+ad, lambda s: g([a['fHz'] for a in s['ayetler']]),'fHz_ort')
B4=lambda s: ' '.join(s['ayetler'][0]['ar'].split(' ')[:4])
GENEL='بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ'
r('besmele = GENEL (1,9 None)', lambda s: None if s['no'] in (1,9) else GENEL,'besmele')
r('besmele = ilk 4 token (1,9 None)', lambda s: None if s['no'] in (1,9) else B4(s),'besmele')
def harfler(t): return ''.join(c for c in t if unicodedata.category(c)=='Lo')
def elm(s):
  t=s['ayetler'][0]['ar_saf'].split(' ')[0]
  if any('ً'<=c<='ْ' for c in t): return None
  e=harfler(t)
  if s['no']==42: e+=harfler(s['ayetler'][1]['ar_saf'].split(' ')[0])
  return e
r('elm = harekesiz ilk token harfleri (+42:2)', elm,'elm')
m=V['meta']
print('toplam_harf=sum harf_top', sum(s['harf_top'] for s in S)==m['toplam_harf'], '| toplam_ayet', sum(len(s['ayetler']) for s in S)==m['toplam_ayet'], '| sure_say', len(S)==m['sure_say'])
