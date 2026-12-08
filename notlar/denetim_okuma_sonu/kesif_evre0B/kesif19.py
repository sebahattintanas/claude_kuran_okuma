# fasila_tipi aday kuralı: eşitlik sayısı + fark adresleri
from ortak import *
from birim import birimler
def fas(a):
  r=a['ritim_kod']; B=birimler(a['ar_saf'])
  if r[-1] in 'AC':
    return 'ıvaz' if 'ً' in B[-1][1] else 'açık'
  if 'B' in r[-3:-1]: return 'ârız'
  return 'çarpık'
rapor('fasila', lambda s,n,a: fas(a),'fasila_tipi')
def fas2(a):
  r=a['ritim_kod']; B=birimler(a['ar_saf'])
  if r[-1] in 'AC':
    return 'ıvaz' if 'ً' in B[-1][1] else 'açık'
  if 'B' in r: return 'ârız'
  return 'çarpık'
rapor('fasila2 (B herhangi)', lambda s,n,a: fas2(a),'fasila_tipi')
def fas3(a):
  r=a['ritim_kod']; B=birimler(a['ar_saf'])
  if r[-1] in 'AC':
    return 'ıvaz' if 'ً' in B[-1][1] else 'açık'
  if set(r[-3:-1])&set('BC'): return 'ârız'
  return 'çarpık'
rapor('fasila3 (B/C son-3..son-2)', lambda s,n,a: fas3(a),'fasila_tipi')
