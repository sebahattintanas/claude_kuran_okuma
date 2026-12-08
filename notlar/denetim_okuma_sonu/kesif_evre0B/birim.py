import unicodedata
def birimler(t, harf=lambda c: unicodedata.category(c)=='Lo', atla='۟۠'):
  """harf + ardındaki işaretler; (harf, isaretler, token_no, token_ici_sira)"""
  out=[]; tok=0
  for c in t:
    if c==' ': tok+=1; continue
    if harf(c): out.append([c,'',tok])
    elif out and out[-1][2]==tok: out[-1][1]+=c
  return [u for u in out if not any(x in u[1] for x in atla)]
