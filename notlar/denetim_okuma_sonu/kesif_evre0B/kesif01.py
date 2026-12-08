# karakter tipi envanteri: ar ve ar_saf'ta geçen kod noktalarının KÜMESİ (sayı yok)
from ortak import *
import unicodedata
k=set()
for s,n,a in AY: k|=set(a['ar'])|set(a['ar_saf'])
for c in sorted(k): print('U+%04X'%ord(c), unicodedata.category(c), unicodedata.name(c,'?'))
print('std ayet adresleri:',len(STD),sorted(STD,key=lambda x:tuple(map(int,x.split(':')))))
print('alan anahtarları birleşimi:',sorted({k for s,n,a in AY for k in a}))
