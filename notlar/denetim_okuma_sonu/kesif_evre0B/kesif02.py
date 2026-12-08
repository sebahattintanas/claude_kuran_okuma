# harf aday kuralları: yalnız eşitlik sayısı + fark adresleri
from ortak import *
import json
L=set(chr(c) for c in range(0x621,0x64B))
T=set(chr(int(x[2:],16)) for x in json.load(open('/home/claude/claude_kuran_okuma/tablolar/harf_sayilan_kodnoktalari.json')))
for ad,K in [('Lo0621-064A',L),('+0671',L|{'ٱ'}),('+tablo',L|T),('+tablo+0640',L|T|{'ـ'}),('+tablo+0640+06E5E6',L|T|{'ـ','ۥ','ۦ'}),('+tablo+06E5E6',L|T|{'ۥ','ۦ'})]:
  for src in ('ar','ar_saf'):
    rapor(ad+' '+src, lambda s,n,a: sum(c in K for c in a[src]), 'harf')
