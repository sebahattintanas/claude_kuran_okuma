from birim import birimler
HEMZE='ءأإؤئ'
SHD='ّ'; MAD='ٓ'; DAG='ٰ'
FT,DM,KS,FTN,DMN,KSN,SK='ًٌٍَُِْ'
TNW=FTN+DMN+KSN; HAR=FT+DM+KS+TNW+SK
def ilk_sesli(m):
  v=[c for c in m if c in HAR]; return v[0] if v else ''
def kod(B,i,TOKHAR,ONC='ilk'):
  h,m,tok=B[i]; son=i==len(B)-1
  nx=B[i+1] if not son else None
  if not TOKHAR[tok]:
    if h=='ا': return '1'
    if MAD in m or (h=='ا' and '\u06EC' in m): return 'C'
    return 'A'
  if MAD in m or (h=='ا' and '\u06EC' in m):
    if nx is None: return 'A'
    if nx[0] in HEMZE: return 'B'
    if SHD in nx[1] or SK in nx[1]: return 'C'
    return 'A'
  if SHD in m and any(c in m for c in TNW): return '3'
  if SHD in m and DAG not in m: return '2'
  if any(c in m for c in TNW):
    if son and FTN in m: return 'A'
    return '2'
  if 'ۥ' in m or 'ۦ' in m: return '1'
  medd = DAG in m
  if not medd and set(m)<=set('ۭۢ') and i:
    pm=B[i-1][1]
    if (h in 'اى' and (FT in pm or FTN in pm)) or (h=='و' and DM in pm) or (h=='ي' and KS in pm): medd=True
  if medd:
    if nx is None: return 'A'
    if nx[0] in HEMZE: return 'B'
    if SHD in nx[1] or SK in nx[1]: return 'C'
    return 'a'   # geçici: normal medd, son geçişte A ya da B
  return '1'
def ritim(t):
  B=birimler(t)
  ntok=max([b[2] for b in B]+[0])+1
  TOKHAR=[False]*(ntok)
  for h,m,tk in B:
    if any(c in HAR for c in m): TOKHAR[tk]=True
  r=[kod(B,i,TOKHAR) for i in range(len(B))]
  # son geçiş: ayetin son normal meddi B
  L=len(r)
  if L and r[-1] not in ('A','a'):
    for j in (L-2,L-3):
      if j>=0 and r[j]=='a': r[j]='B'; break
  return ''.join(x.upper() if x=='a' else x for x in r)
