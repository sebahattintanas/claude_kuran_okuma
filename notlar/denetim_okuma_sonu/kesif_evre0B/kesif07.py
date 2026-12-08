# ar_saf eski kural: ilk ayetlerde (ar eksi 4 token) ile ar_saf arasındaki silinen parçaların TİP kümesi (adres + kod noktası, sayı yok)
from ortak import *
import difflib
tipler=set(); 
for s,n,a in AY:
  if n!=1 or s in (1,9): 
    if a['ar']!=a['ar_saf']: print('ILK DISI FARK',s,n)
    continue
  x=' '.join(a['ar'].split(' ')[4:]); y=a['ar_saf']
  if x==y: continue
  sm=difflib.SequenceMatcher(None,x,y,autojunk=False)
  for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op!='equal':
      ctx=x[max(0,i1-1):i2+1]
      tipler.add((op,' '.join('%04X'%ord(c) for c in x[i1:i2]),' '.join('%04X'%ord(c) for c in y[j1:j2]),'onceki=%04X'%ord(x[i1-1]) if i1 else '-', 'sonraki=%04X'%ord(x[i2]) if i2<len(x) else 'SON'))
for t in sorted(tipler): print(t)
