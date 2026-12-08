# bits / sesli / fHz / p0110 aday kuralları: eşitlik sayısı + fark adresleri
from ortak import *
import json, re
L=set(chr(c) for c in range(0x621,0x64B))|{'ٱ'}|set(chr(c) for c in range(0x6D6,0x6EE))
for Vs in ['أؤإئاوىيٱ','اوىيٱ','أؤإئاوىيٱء','اويٱ']:
  V=set(Vs)
  def bits(a): return ''.join('0' if c in V else '1' for c in a['ar'] if c in L)
  rapor('bits '+Vs, lambda s,n,a: bits(a),'bits')
  def oran(a):
    b=bits(a); return b.count('0')/len(b)
  rapor('sesli round '+Vs, lambda s,n,a: round(100*oran(a)),'sesli')
  rapor('sesli int+.5 '+Vs, lambda s,n,a: int(100*oran(a)+0.5),'sesli')
  rapor('fHz round '+Vs, lambda s,n,a: round(600*4.33**oran(a)),'fHz')
  rapor('fHz int+.5 '+Vs, lambda s,n,a: int(600*4.33**oran(a)+0.5),'fHz')
rapor('p0110 nonoverlap ', lambda s,n,a: a['bits'].count('0110'),'p0110')
rapor('p0110 overlap ', lambda s,n,a: len(re.findall('(?=0110)',a['bits'])),'p0110')
