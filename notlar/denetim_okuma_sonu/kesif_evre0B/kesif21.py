# sûre alanları 2: yalnız eşitlik sayısı (x/114) + fark adresleri; ortalama değerleri BASILMAZ
from ortak import *
import json
S=V['sureler']
def r(ad,f,alan):
  fark=[s['no'] for s in S if f(s)!=s[alan]]; print(ad,114-len(fark),'/ 114',fark[:15])
L=set(chr(c) for c in range(0x621,0x64B))|{'ٱ'}|set(chr(c) for c in range(0x6D6,0x6EE))
VS=set('أؤإئاوىيٱ')
def h(a): return sum(c in L for c in a['ar'])
def z(a): return sum(c in VS for c in a['ar'] if c in L)
r('harf_top=sum kural harf', lambda s: sum(h(a) for a in s['ayetler']),'harf_top')
d=json.load(open('/home/claude/claude_kuran_okuma/tablolar/metin_duzeltme.json'))
G=d['kurallar'][0]['besmele_bicimleri']['genel']['kod']
GENEL=''.join(chr(int(x[2:],16)) for x in G.split())
r('besmele = genel (kod noktasından), 1/9 None', lambda s: None if s['no'] in (1,9) else GENEL,'besmele')
fs=lambda a: 600*4.33**(z(a)/h(a))
for ad,f in [
 ('a oran toplam', lambda s: round(600*4.33**(sum(z(a) for a in s['ayetler'])/sum(h(a) for a in s['ayetler'])))),
 ('b mean round kural fHz', lambda s: round(sum(round(fs(a)) for a in s['ayetler'])/len(s['ayetler']))),
 ('c mean ham fHz', lambda s: round(sum(fs(a) for a in s['ayetler'])/len(s['ayetler']))),
 ('d 600*4.33^mean oran', lambda s: round(600*4.33**(sum(z(a)/h(a) for a in s['ayetler'])/len(s['ayetler'])))),
 ('e int mean round kural', lambda s: int(sum(round(fs(a)) for a in s['ayetler'])/len(s['ayetler']))),
 ('f int oran toplam', lambda s: int(600*4.33**(sum(z(a) for a in s['ayetler'])/sum(h(a) for a in s['ayetler'])))),
 ('g bits ar_saf oran toplam', lambda s: round(600*4.33**(sum(sum(c in VS for c in a['ar_saf'] if c in L) for a in s['ayetler'])/sum(sum(c in L for c in a['ar_saf']) for a in s['ayetler'])))),
]:
  r('fHz_ort '+ad, f,'fHz_ort')
