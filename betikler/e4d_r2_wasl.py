# -*- coding: utf-8 -*-
"""e4d_r2_wasl.py — E4 / R2 (KARARLAR md. 55j, kullanıcı "A"): vasıl öncesi tek biçim 'e' — mina' → mine', inna' → inne'
(fe-inna' dahil), 'llâha → 'llâhe. Yalnız transliterasyon; kelime sınırıyla (önünde harf yok), büyük harf korunur. Günlük: ciktilar/e4d_gunluk.json"""
import os, re, json, collections
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(KOK, 'notlar/okuma_metni.json'); raw = open(p, encoding='utf-8').read()
H = r"A-Za-zÇĞİÖŞÜçğıöşüâîûÂÎÛ"
KURAL = [(r"(?<![%s])([Mm])ina'" % H, r"\1ine'"), (r"(?<![%s])([Iİi])nna'" % H, r"\1nne'"), (r"'llâha(?![%s])" % H, "'llâhe")]
gun = collections.Counter()
for a, b in KURAL:
    raw, n = re.subn(a, b, raw); gun[a] = n
json.loads(raw); open(p, 'w', encoding='utf-8').write(raw)
json.dump({'karar': 'KARARLAR md. 55j', 'degisim': dict(gun), 'toplam': sum(gun.values())}, open(os.path.join(KOK, 'ciktilar/e4d_gunluk.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(dict(gun), sum(gun.values()))
