# ritim adayı: ayet eşitlik sayısı + uyuşmayan birim TİPLERİ (beklenen, üretilen) ve 2 örnek adres; sayı yalnız eşitlik
from ortak import *
from birim import birimler
import ritim_aday as R
def hx(m): return ' '.join('%04X'%ord(c) for c in m) or '-'
def sinif(c): return c if c in 'اوىيٱأإؤئء' else 'K'
ok=0; T={}
for s,n,a in AY:
  B=birimler(a['ar_saf']); r=R.ritim(a['ar_saf'])
  if r==a['ritim_kod']: ok+=1; continue
  for i,(x,y) in enumerate(zip(r,a['ritim_kod'])):
    if x!=y:
      h,m,t=B[i]; nx=B[i+1] if i+1<len(B) else ('SON','',0); pv=B[i-1] if i else ('BAS','',0)
      k=(hx(pv[1]),'|',sinif(h),hx(m),'|',sinif(nx[0]),hx(nx[1]),'son' if i==len(B)-1 else ('n2' if i>=len(B)-3 else ''),'bek',y,'ur',x)
      T.setdefault(k,[]).append(f"{s}:{n}#{i}")
print('ritim esit',ok,'/',len(AY))
for k in sorted(T): print(k,T[k][:2])
