# mora / med_yuku_waqf aday formülleri: eşitlik sayısı + fark adresleri
from ortak import *
for M in [{'1':1,'2':2,'3':3,'A':2,'B':4,'C':6},{'1':1,'2':2,'3':2,'A':2,'B':4,'C':6}]:
  mora=lambda a: sum(M[c] for c in a['ritim_kod'])
  rapor('mora '+str(M['3']), lambda s,n,a: mora(a),'mora')
  rapor('med round4 '+str(M['3']), lambda s,n,a: round(sum(M[c] for c in a['ritim_kod'] if c in 'ABC')/mora(a),4),'med_yuku_waqf')
  rapor('med BC only '+str(M['3']), lambda s,n,a: round(sum(M[c] for c in a['ritim_kod'] if c in 'BC')/mora(a),4),'med_yuku_waqf')
