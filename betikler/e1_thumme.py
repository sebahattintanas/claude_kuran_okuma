# -*- coding: utf-8 -*-
"""e1_thumme.py — E1 (KARARLAR md. 55a, kullanıcı "C"): 'thumme' / 'thumma' → 'summe' / 'summa' (ثُمَّ) okuma metninde.
Yalnız kelime başında (önünde harf yok) 'thumm' + a/e; t+h birleşimlerine (câ'ethum, feth …) dokunulmaz. Günlük: ciktilar/e1_gunluk.json"""
import os, re, json
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(KOK, 'notlar/okuma_metni.json'); raw = open(p, encoding='utf-8').read()
PAT = re.compile(r"(?<![A-Za-zÂÎÛâîûçğışöüÇĞİŞÖÜ])([Tt])humm([ae])")
gun = []
def degis(m):
    gun.append(m.group(0)); return ('S' if m.group(1) == 'T' else 's') + 'umm' + m.group(2)
yeni = PAT.sub(degis, raw)
json.loads(yeni)
open(p, 'w', encoding='utf-8').write(yeni)
from collections import Counter
json.dump({'karar': 'KARARLAR md. 55a', 'degisen': len(gun), 'bicim': dict(Counter(gun))}, open(os.path.join(KOK, 'ciktilar/e1_gunluk.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(gun), Counter(gun))
