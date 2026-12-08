# tek tek kayıt incelemesi: ritim_kod ve harf/işaret dizisi (kayıt başına; istatistik yok)
from ortak import *
import unicodedata,sys
for adr in sys.argv[1:]:
  s,n=map(int,adr.split(':'))
  a=[x for S,N,x in AY if (S,N)==(s,n)][0]
  print(adr,a['ritim_kod'],len(a['ritim_kod']),a['mora'],a['med_yuku_waqf'],a['fasila_tipi'])
  print(a['ar_saf'])
  for tok in a['ar_saf'].split(' '):
    print('  ',tok,' '.join(('%04X'%ord(c)) for c in tok))
