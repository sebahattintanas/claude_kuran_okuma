# mukattaa: alan >0 olan adresler, değer, ar_saf ilk token; sûre elm alanı (kayıt başına, istatistik yok)
from ortak import *
E={s['no']:s['elm'] for s in V['sureler']}
for s,n,a in AY:
  if a['mukattaa'] or (n<=2 and E[s]): print(s,n,a['mukattaa'],repr(E[s]),a['ar_saf'].split(' ')[0], len(a['ar_saf'].split(' ')))
